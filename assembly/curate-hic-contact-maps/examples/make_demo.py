# SPDX-License-Identifier: MPL-2.0
"""Create small, invented contigs with one split signal, one join and an orphan."""

import argparse
from pathlib import Path


def make_demo(out):
    out.mkdir()
    contigs = {"mix": b"ACGT" * 300, "alpha": b"ACGA" * 200,
               "beta": b"ACCC" * 200 + b"GG", "orphan": b"TGCA" * 100}
    contacts = {}
    offset = 0
    ends = {}
    with (out / "bins.bed").open("w") as bins, (out / "contigs.fasta").open("wb") as fasta:
        for name, sequence in contigs.items():
            fasta.write(f">{name}\n".encode() + sequence + b"\n")
            full_bins, tail = divmod(len(sequence), 100)
            ends[name] = offset + full_bins
            for i in range(full_bins + bool(tail)):
                bins.write(f"{name}\t{i * 100}\t{min(len(sequence), (i + 1) * 100)}\n")
                contacts[offset + i, offset + i] = 5
                for j in range(i + 1, min(full_bins, i + 3)):
                    if name != "mix" or not i < 6 <= j:
                        contacts[offset + i, offset + j] = 40 if j - i == 1 else 12
            offset += full_bins + bool(tail)
    for a in range(ends["alpha"] - 2, ends["alpha"]):
        for b in range(ends["beta"] - 2, ends["beta"]):
            contacts[a, b] = 26
    with (out / "pixels.tsv").open("w") as stream:
        for (i, j), count in sorted(contacts.items()):
            stream.write(f"{i}\t{j}\t{count}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    make_demo(parser.parse_args().output)
