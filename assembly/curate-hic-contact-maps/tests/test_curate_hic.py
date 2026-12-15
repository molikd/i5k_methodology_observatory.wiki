# SPDX-License-Identifier: MPL-2.0
import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SKILL = Path(__file__).resolve().parents[1]


class CurateHiCTests(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)
        self.demo = self.work / "demo"
        subprocess.run(
            [sys.executable, str(SKILL / "examples/make_demo.py"), str(self.demo)],
            check=True,
        )

    def call_tool(self, command, out, *extra, check=True):
        return subprocess.run(
            [sys.executable, str(SKILL / "scripts/curate_hic.py"), command,
             "--bins", str(self.demo / "bins.bed"), "--pixels", str(self.demo / "pixels.tsv"),
             "--out", str(out), *map(str, extra)],
            check=check, capture_output=True, text=True,
        )

    def suggest(self):
        scan = self.work / "scan"
        self.call_tool("suggest", scan, "--window", 2)
        return scan

    @staticmethod
    def rows(path):
        with path.open() as stream:
            return list(csv.DictReader(stream, delimiter="\t"))

    def test_demo_preview_and_approved_edits(self):
        scan = self.suggest()
        splits = self.rows(scan / "split-candidates.tsv")
        self.assertEqual([(r["contig"], r["cut_bp"]) for r in splits], [("mix", "600")])
        joins = self.rows(scan / "join-candidates.tsv")
        self.assertEqual([(r["left"], r["left_end"], r["right"], r["right_end"]) for r in joins],
                         [("alpha", "R", "beta", "R")])
        preview = self.rows(scan / "preview.layout.tsv")
        self.assertCountEqual([r["object"] for r in preview], ["mix", "alpha", "beta", "orphan"])
        self.assertTrue(all(r["gap_before"] == "0" for r in preview))

        out = self.work / "edited"
        self.call_tool("apply", out, "--layout", scan / "proposed.layout.tsv",
                       "--fasta", self.demo / "contigs.fasta")
        original = self.contact_rows(self.demo / "pixels.tsv")
        reordered = self.contact_rows(out / "pixels.tsv")
        old_to_new = {int(row["old_bin"]): int(row["new_bin"])
                      for row in self.rows(out / "bin-map.tsv")}
        self.assertCountEqual(reordered, [
            (*sorted((old_to_new[a], old_to_new[b])), count) for a, b, count in original
        ])
        pieces = self.fasta_records(out / "assembly.fasta")
        self.assertEqual(pieces["alpha.scaffold"], "ACGA" * 200 + "N" * 100 + "CC" + "GGGT" * 200)
        self.assertEqual(pieces["mix.part1"] + pieces["mix.part2"], "ACGT" * 300)
        self.assertEqual(pieces["orphan"], "TGCA" * 100)
        self.assertIn("\t801\t900\t2\tU\t100\tscaffold\tyes\tproximity_ligation\n",
                      (out / "assembly.agp").read_text())
        self.assertEqual((out / "after.png").read_bytes()[:8], b"\x89PNG\r\n\x1a\n")
        receipt = json.loads((out / "receipt.json").read_text())
        self.assertEqual(receipt["contact_count"], sum(count for _, _, count in original))
        self.assertEqual(receipt["output_bins"], receipt["source_bins"] + 1)
        self.assertEqual(receipt["outputs"]["assembly.fasta"]["sha256"],
                         sha256((out / "assembly.fasta").read_bytes()).hexdigest())
        fail = self.call_tool("apply", out, "--layout", scan / "preview.layout.tsv", check=False)
        self.assertNotEqual(fail.returncode, 0)
        self.assertIn("already exists", fail.stderr)

    def test_ambiguous_reciprocal_joins_are_withheld(self):
        path = self.demo / "pixels.tsv"
        extra = [(i, j, 26) for i in (18, 19) for j in (29, 30)]
        contacts = sorted(self.contact_rows(path) + extra)
        path.write_text("".join("\t".join(map(str, row)) + "\n" for row in contacts))
        scan = self.suggest()
        self.assertEqual(self.rows(scan / "join-candidates.tsv"), [])

    def test_invalid_layouts_do_not_publish_output(self):
        scan = self.suggest()
        proposal = (scan / "proposed.layout.tsv").read_text()
        cases = [
            (proposal.replace("mix\t0\t600", "mix\t0\t599"), "bin boundaries"),
            (proposal.replace("mix.part2\tmix\t600", "mix.part2\tmix\t500"), "overlap or omit"),
            (proposal.replace("beta\t0\t802\t-\t100", "beta\t0\t802\t-\t0"), "explicit 100-bp gap"),
        ]
        for index, (body, message) in enumerate(cases):
            with self.subTest(message=message):
                edited = self.work / f"layout{index}.tsv"
                edited.write_text(body)
                out = self.work / f"bad{index}"
                result = self.call_tool("apply", out, "--layout", edited, check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertFalse(out.exists())

    def test_invalid_contact_rows_and_fasta_do_not_publish(self):
        contacts = self.demo / "pixels.tsv"
        original = contacts.read_text()
        for row in ("8\t1\t2\n", original.splitlines(keepends=True)[0], "0\t1\t2.4\n"):
            contacts.write_text(row + original)
            failed = self.call_tool("suggest", self.work / "bad-pixels", check=False)
            self.assertNotEqual(failed.returncode, 0)
            self.assertFalse((self.work / "bad-pixels").exists())
        contacts.write_text(original)
        scan = self.suggest()
        wrong = self.work / "wrong.fasta"
        wrong.write_text(">mix\nACTG\n")
        failed = self.call_tool("apply", self.work / "bad-fasta", "--layout",
                                scan / "proposed.layout.tsv", "--fasta", wrong, check=False)
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("FASTA IDs and lengths", failed.stderr)
        self.assertFalse((self.work / "bad-fasta").exists())

    @staticmethod
    def contact_rows(path):
        return [tuple(map(int, line.split())) for line in path.read_text().splitlines()]

    @staticmethod
    def fasta_records(path):
        return {lines[0]: "".join(lines[1:]) for record in path.read_text().split(">")[1:]
                if (lines := record.splitlines())}


if __name__ == "__main__":
    unittest.main()
