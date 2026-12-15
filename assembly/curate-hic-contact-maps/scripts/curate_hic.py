#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Prepare and apply reviewable, bin-aligned Hi-C layout edits."""

import argparse
from collections import Counter, defaultdict
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from hashlib import sha256
from itertools import groupby
import json
from math import log1p, sqrt
from pathlib import Path
import re
import struct
import sys
import tempfile
import zlib

VERSION = "0.1.0"
LAYOUT_HEADER = "object\tsource\tstart\tend\torientation\tgap_before"
NAME = re.compile(r"[A-Za-z0-9_.:-]+")
GAP_LENGTH = 100
DNA = b"ACGTRYSWKMBDHVNacgtryswkmbdhvn"
COMPLEMENT = bytes.maketrans(DNA, b"TGCAYRSWMKVHDBNtgcayrswmkvhdbn")


@dataclass(frozen=True)
class Contig:
    first_bin: int
    boundaries: tuple

    @property
    def stop_bin(self):
        return self.first_bin + len(self.boundaries) - 1

    @property
    def size(self):
        return self.boundaries[-1]


@dataclass(frozen=True)
class Piece:
    object: str
    source: str
    start: int
    end: int
    orientation: str = "+"
    gap_before: int = 0


@dataclass(frozen=True)
class Join:
    left: str
    left_end: str
    right: str
    right_end: str
    count: int
    left_flank: int
    right_flank: int
    left_occupied_bins: int
    right_occupied_bins: int
    score: float
    left_next_score: float
    right_next_score: float


def rows(path, columns):
    with path.open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            line = line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            fields = line.split("\t")
            if len(fields) != columns:
                raise ValueError(f"{path}:{line_no}: expected {columns} tab-separated fields")
            yield fields


def read_bins(path):
    contigs = {}
    axis = []
    widths = []
    for name, group in groupby(rows(path, 3), lambda row: row[0]):
        if not NAME.fullmatch(name) or name in contigs:
            raise ValueError(f"invalid or non-contiguous contig name: {name}")
        first = len(axis)
        boundaries = [0]
        for _, start, end in group:
            start, end = int(start), int(end)
            if start != boundaries[-1] or end <= start:
                raise ValueError(f"{name}: bins must tile the contig from zero")
            boundaries.append(end)
            axis.append(name)
        widths.extend(b - a for a, b in zip(boundaries, boundaries[1:]))
        contigs[name] = Contig(first, tuple(boundaries))
    if not axis:
        raise ValueError("bin table is empty")
    resolution = max(widths)
    for name, contig in contigs.items():
        widths = (b - a for a, b in zip(contig.boundaries, contig.boundaries[1:-1]))
        if any(width != resolution for width in widths):
            raise ValueError(f"{name}: expected common fixed-width bins with optional short final bin")
    return contigs, axis, resolution


def pixels(path, size):
    previous = (-1, -1)
    for fields in rows(path, 3):
        first, second, count = map(int, fields)
        if not 0 <= first <= second < size or (first, second) <= previous or count <= 0:
            raise ValueError("pixels must be sorted unique upper-triangle entries with positive raw counts")
        previous = first, second
        yield first, second, count


def split_candidates(contigs, crossing, window, min_support, max_ratio, resolution):
    result = defaultdict(list)
    for name, ctg in contigs.items():
        last_width = ctg.boundaries[-1] - ctg.boundaries[-2]
        stop = ctg.stop_bin - (last_width != resolution)
        candidates = []
        for cut in range(ctg.first_bin + 2 * window, stop - 2 * window + 1):
            left, middle, right = (crossing[i] for i in (cut - window, cut, cut + window))
            if min(left, right) >= min_support and middle <= max_ratio * min(left, right):
                candidates.append((cut - ctg.first_bin, left, middle, right, middle / min(left, right)))
        cluster = []
        for candidate in candidates:
            if cluster and candidate[0] - cluster[-1][0] > window:
                result[name].append(cluster)
                cluster = []
            cluster.append(candidate)
        if cluster:
            result[name].append(cluster)
    return result


def score_suggestions(contigs, axis, matrix, options, resolution):
    window = options.window
    ends = {}
    for name, ctg in contigs.items():
        last_width = ctg.boundaries[-1] - ctg.boundaries[-2]
        stop = ctg.stop_bin - (last_width != resolution)
        if stop - ctg.first_bin < 2 * window:
            continue
        ends.update((i, (name, "L")) for i in range(ctg.first_bin, ctg.first_bin + window))
        ends.update((i, (name, "R")) for i in range(stop - window, stop))

    crossing = [0] * (len(axis) + 1)
    flank = Counter()
    end_pairs = defaultdict(Counter)
    trans_bins = defaultdict(lambda: (set(), set()))
    total = 0
    for i, j, count in matrix:
        total += count
        if i == j:
            continue
        a, b = ends.get(i), ends.get(j)
        if axis[i] == axis[j]:
            if j - i <= window:
                crossing[i + 1] += count
                crossing[j + 1] -= count
            if a is not None and a == b:
                flank[a] += count
        elif a is not None and b is not None:
            end_pairs[a][b] += count
            end_pairs[b][a] += count
            bins_a, bins_b = trans_bins[tuple(sorted((a, b)))]
            if a < b:
                bins_a.add(i)
                bins_b.add(j)
            else:
                bins_a.add(j)
                bins_b.add(i)
    if not total:
        raise ValueError("no nonzero contacts to score")
    running = 0
    for index, change in enumerate(crossing):
        running += change
        crossing[index] = running
    splits = split_candidates(
        contigs, crossing, window, options.min_support, options.split_ratio, resolution
    )

    rankings = {}
    for end, neighbors in end_pairs.items():
        ranking = [
            (count / sqrt(flank[end] * flank[neighbor]), neighbor, count)
            for neighbor, count in neighbors.items()
            if min(flank[end], flank[neighbor]) >= options.min_support
        ]
        if ranking:
            rankings[end] = sorted(ranking, key=lambda item: (-item[0], item[1]))

    reciprocal = []
    for end, ranking in sorted(rankings.items()):
        score, other, count = ranking[0]
        if end >= other or end[0] in splits or other[0] in splits or count < options.min_support:
            continue
        reverse = rankings[other]
        next_score = ranking[1][0] if len(ranking) > 1 else 0.0
        reverse_next = reverse[1][0] if len(reverse) > 1 else 0.0
        if reverse[0][1] != end or score < options.join_margin * max(next_score, reverse_next):
            continue
        # Strong raw alternatives with inadequate local evidence make a join ambiguous.
        if any(
            neighbor != match and flank[neighbor] < options.min_support
            and raw * options.join_margin >= count
            for endpoint, match in ((end, other), (other, end))
            for neighbor, raw in end_pairs[endpoint].items()
        ):
            continue
        hits_a, hits_b = trans_bins[end, other]
        if min(len(hits_a), len(hits_b)) < 2:
            continue
        reciprocal.append(Join(
            *end, *other, count, flank[end], flank[other], len(hits_a), len(hits_b),
            score, next_score, reverse_next
        ))
    degree = Counter(name for join in reciprocal for name in (join.left, join.right))
    joins = [join for join in reciprocal if degree[join.left] == degree[join.right] == 1]
    return splits, joins, len(reciprocal) - len(joins)


def write_tsv(path, header, records):
    with path.open("w", encoding="utf-8") as stream:
        if header:
            stream.write(header + "\n")
        for record in records:
            stream.write("\t".join(map(str, record)) + "\n")


def layouts(contigs, splits, joins):
    used = {name for join in joins for name in (join.left, join.right)}
    groups = [(contigs[j.left].size + contigs[j.right].size, j.left, j) for j in joins]
    groups += [(ctg.size, name, None) for name, ctg in contigs.items() if name not in used]
    taken = set(contigs)
    display, proposal = [], []

    def fresh(stem):
        name, number = stem, 1
        while name in taken:
            name = f"{stem}_{number}"
            number += 1
        taken.add(name)
        return name

    for _, name, join in sorted(groups, key=lambda group: (-group[0], group[1])):
        if join is not None:
            left = Piece(join.left, join.left, 0, contigs[join.left].size,
                         "+" if join.left_end == "R" else "-")
            right = Piece(join.right, join.right, 0, contigs[join.right].size,
                          "+" if join.right_end == "L" else "-")
            display.extend((left, right))
            scaffold = fresh(f"{join.left}.scaffold")
            proposal.extend((
                Piece(scaffold, left.source, left.start, left.end, left.orientation),
                Piece(scaffold, right.source, right.start, right.end, right.orientation, GAP_LENGTH),
            ))
        else:
            ctg = contigs[name]
            display.append(Piece(name, name, 0, ctg.size))
            cuts = [min(cluster, key=lambda row: (row[-1], row[0])) for cluster in splits.get(name, [])]
            stops = [0, *(ctg.boundaries[row[0]] for row in cuts), ctg.size]
            proposal.extend(
                Piece(fresh(f"{name}.part{index}") if cuts else name, name, start, end)
                for index, (start, end) in enumerate(zip(stops, stops[1:]), 1)
            )
    return display, proposal


def write_suggestions(out, contigs, splits, joins):
    display, proposal = layouts(contigs, splits, joins)
    write_tsv(out / "preview.layout.tsv", LAYOUT_HEADER, (asdict(piece).values() for piece in display))
    write_tsv(out / "proposed.layout.tsv", LAYOUT_HEADER, (asdict(piece).values() for piece in proposal))
    split_rows = []
    for name, clusters in splits.items():
        for cluster in clusters:
            chosen = min(cluster, key=lambda row: (row[-1], row[0]))
            cut, left, middle, right, ratio = chosen
            bounds = contigs[name].boundaries
            split_rows.append((name, bounds[cut], bounds[cluster[0][0]], bounds[cluster[-1][0]],
                               left, middle, right, f"{ratio:.6g}"))
    write_tsv(out / "split-candidates.tsv",
              "contig\tcut_bp\tmin_candidate_bp\tmax_candidate_bp\tleft\tacross\tright\tratio",
              split_rows)
    write_tsv(out / "join-candidates.tsv", "\t".join(Join.__dataclass_fields__),
              (asdict(join).values() for join in joins))


def read_layout(path, contigs):
    parsed = iter(rows(path, 6))
    if next(parsed, []) != LAYOUT_HEADER.split("\t"):
        raise ValueError("layout must start with the expected header")
    validation = {name: set(contig.boundaries) for name, contig in contigs.items()}
    groups = {}
    intervals = defaultdict(list)
    for obj, items in groupby(parsed, lambda row: row[0]):
        if not NAME.fullmatch(obj) or obj in groups:
            raise ValueError(f"invalid or non-contiguous layout object: {obj}")
        pieces = []
        for _, name, start, end, direction, gap in items:
            start, end, gap = int(start), int(end), int(gap)
            if name not in validation or start not in validation[name] or end not in validation[name]:
                raise ValueError(f"{name}: split and component ends must be existing bin boundaries")
            if start >= end or direction not in {"+", "-"} or gap != (GAP_LENGTH if pieces else 0):
                raise ValueError(f"{obj}: invalid range or orientation, or join lacks an explicit 100-bp gap")
            pieces.append(Piece(obj, name, start, end, direction, gap))
            intervals[name].append((start, end))
        groups[obj] = pieces
    for name, contig in contigs.items():
        position = 0
        for start, end in sorted(intervals[name]):
            if start != position:
                raise ValueError(f"{name}: source intervals overlap or omit bases")
            position = end
        if position != contig.size:
            raise ValueError(f"{name}: layout does not preserve all source bases")
    return groups


def write_axes(out, groups, contigs, size):
    indices = {name: {position: i for i, position in enumerate(ctg.boundaries)}
               for name, ctg in contigs.items()}
    old_to_new = [None] * size
    new_index = 0
    with (out / "bins.bed").open("w") as bins_out, (out / "bin-map.tsv").open("w") as mapping, \
            (out / "assembly.agp").open("w") as agp:
        agp.write("##agp-version 2.1\n")
        mapping.write("old_bin\tnew_bin\tsource\tstart\tend\torientation\n")
        for obj, pieces in groups.items():
            position, part = 0, 1
            for piece in pieces:
                if piece.gap_before:
                    end = position + piece.gap_before
                    bins_out.write(f"{obj}\t{position}\t{end}\n")
                    agp.write(f"{obj}\t{position + 1}\t{end}\t{part}\tU\t100\tscaffold\tyes\tproximity_ligation\n")
                    position, part, new_index = end, part + 1, new_index + 1
                ctg = contigs[piece.source]
                left = indices[piece.source][piece.start]
                right = indices[piece.source][piece.end]
                range_ = range(left, right) if piece.orientation == "+" else range(right - 1, left - 1, -1)
                end = position + piece.end - piece.start
                agp.write(f"{obj}\t{position + 1}\t{end}\t{part}\tW\t{piece.source}\t"
                          f"{piece.start + 1}\t{piece.end}\t{piece.orientation}\n")
                part += 1
                for i in range_:
                    start, stop = ctg.boundaries[i:i + 2]
                    end = position + stop - start
                    bins_out.write(f"{obj}\t{position}\t{end}\n")
                    mapping.write(f"{ctg.first_bin + i}\t{new_index}\t{piece.source}\t"
                                  f"{start}\t{stop}\t{piece.orientation}\n")
                    old_to_new[ctg.first_bin + i] = new_index
                    position, new_index = end, new_index + 1
    return old_to_new, new_index


def write_fasta(path, fasta, groups, contigs):
    """Use a temporary on-disk sequence index so a whole contig needn't fit in RAM."""
    with tempfile.TemporaryFile() as seqs, fasta.open("rb") as source, path.open("wb") as dest:
        offsets = {}
        name = None
        for line in source:
            line = line.strip()
            if line.startswith(b">"):
                header = line[1:].split()
                name = header[0].decode("ascii") if header else ""
                if name not in contigs or name in offsets:
                    raise ValueError(f"FASTA has unexpected or duplicate ID: {name!r}")
                offsets[name] = [seqs.tell(), 0]
            elif line:
                if name is None or line.translate(None, DNA):
                    raise ValueError("FASTA must contain contig IDs and IUPAC DNA sequences")
                seqs.write(line)
                offsets[name][1] += len(line)
        if {name: size for name, (_, size) in offsets.items()} != {
            name: ctg.size for name, ctg in contigs.items()
        }:
            raise ValueError("FASTA IDs and lengths must exactly match the bin table")

        for obj, pieces in groups.items():
            dest.write(f">{obj}\n".encode("ascii"))
            remaining = b""

            def write_sequence(sequence):
                nonlocal remaining
                sequence = remaining + sequence
                complete = len(sequence) // 80 * 80
                dest.write(b"".join(sequence[i:i + 80] + b"\n" for i in range(0, complete, 80)))
                remaining = sequence[complete:]

            for piece in pieces:
                write_sequence(b"N" * piece.gap_before)
                offset = offsets[piece.source][0]
                if piece.orientation == "+":
                    for start in range(piece.start, piece.end, 65536):
                        seqs.seek(offset + start)
                        write_sequence(seqs.read(min(65536, piece.end - start)))
                else:
                    for end in range(piece.end, piece.start, -65536):
                        start = max(piece.start, end - 65536)
                        seqs.seek(offset + start)
                        write_sequence(seqs.read(end - start).translate(COMPLEMENT)[::-1])
            if remaining:
                dest.write(remaining + b"\n")


def save_heatmap(path, grid, high):
    size = len(grid)

    def chunk(label, data):
        return struct.pack(">I", len(data)) + label + data + struct.pack(">I", zlib.crc32(label + data))

    raw = b"".join(b"\0" + bytes(255 - round(255 * log1p(n) / high) for n in row) for row in grid)
    header = struct.pack(">IIBBBBB", size, size, 8, 0, 0, 0, 0)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                     + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def write_contact_preview(out, matrix, old_to_new, new_size, dimension):
    before = [[0] * dimension for _ in range(dimension)]
    after = [[0] * dimension for _ in range(dimension)]
    total, entries = 0, 0
    with (out / "pixels.tsv").open("w") as stream:
        for first, second, count in matrix:
            a, b = sorted((old_to_new[first], old_to_new[second]))
            stream.write(f"{a}\t{b}\t{count}\n")
            total += count
            entries += 1
            for grid, first_bin, second_bin, bins in (
                (before, first, second, len(old_to_new)), (after, a, b, new_size)
            ):
                i, j = first_bin * dimension // bins, second_bin * dimension // bins
                grid[i][j] += count
                if i != j:
                    grid[j][i] += count
    high = log1p(max(max(map(max, before)), max(map(max, after)), 1))
    save_heatmap(out / "before.png", before, high)
    save_heatmap(out / "after.png", after, high)
    return total, entries


def file_id(path):
    with path.open("rb") as stream:
        return {"file": path.name, "sha256": sha256_stream(stream)}


def sha256_stream(stream):
    digest = sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        digest.update(chunk)
    return digest.hexdigest()


@contextmanager
def staged_output(destination):
    with tempfile.TemporaryDirectory(prefix=".hic-", dir=destination.parent) as temp:
        staging = Path(temp)
        yield staging
        destination.mkdir()
        # The receipt is the last file published, including after partial I/O failures.
        for path in sorted(staging.iterdir(), key=lambda item: item.name == "receipt.json"):
            path.rename(destination / path.name)


def run(args):
    if args.out.exists():
        raise ValueError(f"output location already exists: {args.out}")
    contigs, axis, resolution = read_bins(args.bins)
    inputs = {name: file_id(getattr(args, name)) for name in ("bins", "pixels", "layout", "fasta")
              if getattr(args, name, None) is not None}
    settings = {name: value for name, value in vars(args).items() if not isinstance(value, Path)}
    receipt = {"version": VERSION, "script": file_id(Path(__file__)), "inputs": inputs,
               "settings": settings, "source_bin_size": resolution, "source_bins": len(axis)}
    matrix = pixels(args.pixels, len(axis))
    with staged_output(args.out) as out:
        if args.command == "suggest":
            splits, joins, withheld = score_suggestions(contigs, axis, matrix, args, resolution)
            write_suggestions(out, contigs, splits, joins)
            receipt.update(splits=sum(map(len, splits.values())), joins=len(joins),
                           reciprocal_joins_withheld_in_chains=withheld)
        else:
            groups = read_layout(args.layout, contigs)
            mapping, new_size = write_axes(out, groups, contigs, len(axis))
            total, entries = write_contact_preview(out, matrix, mapping, new_size, min(args.image_size, len(axis)))
            if args.fasta is not None:
                write_fasta(out / "assembly.fasta", args.fasta, groups, contigs)
            (out / "applied.layout.tsv").write_bytes(args.layout.read_bytes())
            receipt.update(contact_count=total, pixel_rows=entries, output_bins=new_size,
                           output_objects=len(groups), source_bases=sum(c.size for c in contigs.values()))
        for name, recorded in inputs.items():
            if file_id(getattr(args, name)) != recorded:
                raise ValueError(f"{name} input changed during the run")
        receipt["outputs"] = {p.name: file_id(p) for p in sorted(out.iterdir())}
        (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=VERSION)
    commands = parser.add_subparsers(dest="command", required=True)
    suggest = commands.add_parser("suggest", help="rank obvious candidate edits for review")
    apply = commands.add_parser("apply", help="apply a supplied layout to map and optional FASTA")
    for command in (suggest, apply):
        command.add_argument("--bins", type=Path, required=True)
        command.add_argument("--pixels", type=Path, required=True)
        command.add_argument("--out", type=Path, required=True)
        command.add_argument("--source-revision", help="Observatory commit SHA or version for the receipt")
    suggest.add_argument("--window", type=int, default=3, help="size of the end and split windows in bins")
    suggest.add_argument("--min-support", type=int, default=30, help="minimum raw support per flank or join")
    suggest.add_argument("--split-ratio", type=float, default=0.15, help="maximum across-to-weaker-flank ratio")
    suggest.add_argument("--join-margin", type=float, default=3.0, help="minimum normalized lead over the runner-up")
    apply.add_argument("--layout", type=Path, required=True)
    apply.add_argument("--fasta", type=Path)
    apply.add_argument("--review-note", help="brief description of approval or preview purpose")
    apply.add_argument("--image-size", type=int, default=384, help="maximum pixels along a preview axis")
    args = parser.parse_args()
    if args.command == "suggest":
        if (args.window < 2 or args.min_support < 1 or not 0 <= args.split_ratio < 1
                or not 1 < args.join_margin < float("inf")):
            parser.error("use window >= 2, min-support >= 1, 0 <= split-ratio < 1 and finite join-margin > 1")
    elif not 16 <= args.image_size <= 1024:
        parser.error("image-size must be between 16 and 1024")
    try:
        run(args)
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
