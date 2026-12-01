import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import yaml

from docs4context.repository import EXAMPLES


class ExampleAndOmissionCliTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.env = dict(os.environ, PYTHONPATH=str(EXAMPLES.parent.parent))

    def cli(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, "-m", "docs4context.cli", *args], cwd=self.repo,
            env=self.env, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, status, (result.stdout, result.stderr))
        return result.stdout if status == 0 else result.stderr

    def test_generated_docs_link_to_the_project_license(self):
        self.cli("example", "--all", "--output", "reference")
        self.cli("init")
        for root in ("reference", "docs4context"):
            with self.subTest(root=root):
                index = (self.repo / root / "README.md").read_text(encoding="utf-8")
                self.assertIn("Docs4Context is available under the [MIT License](https://github.com/MalekSmida/docs4context/blob/main/LICENSE).", index)
                self.assertFalse((self.repo / root / "LICENSE").exists())
        self.cli("check")

    def test_legacy_inventory_never_overwrites_authored_files(self):
        for name in ("README.md", "AGENTS.md"):
            (self.repo / name).write_text("Team instructions")
        self.cli("init")
        for name in ("README.md", "AGENTS.md"):
            self.assertEqual((self.repo / name).read_text(), "Team instructions")
        root = self.repo / "docs4context"
        inventory = root / "inventory.yaml"
        legacy = root / "handbook.yaml"
        page = root / "product/Current Product Specification.md"
        page.write_text(page.read_text() + "\nLocal project evidence.\n")
        authored = page.read_bytes()
        entries = inventory.read_bytes()
        inventory.rename(legacy)
        for command in (["init"], ["check"], ["refresh-definitions", "--write"]):
            result = self.cli(*command, status=1)
            self.assertIn("Rename docs4context/handbook.yaml to docs4context/inventory.yaml", result)
            self.assertFalse(inventory.exists())
            self.assertEqual(legacy.read_bytes(), entries)
            self.assertEqual(page.read_bytes(), authored)
        inventory.write_bytes(entries)
        self.assertIn("Reconcile their entries", self.cli("check", status=1))
        self.assertEqual(legacy.read_bytes(), entries)
        legacy.unlink()
        self.cli("check")

    def test_packaged_example_survives_documentation_edits(self):
        name = "engineering/Test Plan.md"
        original = (EXAMPLES / name).read_text(encoding="utf-8")
        self.assertEqual(self.cli("example", name), original)
        self.cli("init")
        page = self.repo / "docs4context" / name
        page.write_text("Team procedures", encoding="utf-8")
        self.assertEqual(self.cli("example", name), original)
        self.assertEqual(page.read_text(encoding="utf-8"), "Team procedures")
        self.cli("example", "../private.md", status=1)
        self.cli("example", "missing.md", status=1)

    def test_export_preserves_packaged_bytes_and_refuses_occupied_directory(self):
        target = self.repo / "reference"
        target.mkdir()
        self.cli("example", "--all", "--output", str(target))
        source = Path(__file__).resolve().parents[1] / "src/docs4context/example"
        expected = {path.relative_to(source) for path in source.rglob("*") if path.is_file()}
        self.assertEqual({p.relative_to(target) for p in target.rglob("*") if p.is_file()}, expected)
        for name in expected:
            self.assertEqual((target / name).read_bytes(), (source / name).read_bytes())
        occupied = self.repo / "occupied"
        occupied.mkdir()
        (occupied / ".keep").touch()
        self.assertIn("empty output directory", self.cli("example", "--all", "--output", "occupied", status=1))
        self.assertEqual(list(occupied.iterdir()), [occupied / ".keep"])
        for args in [("--all",), ("README.md", "--output", "ref"), ("--all", "README.md")]:
            self.cli("example", *args, status=2)

    def test_omission_report_shows_working_tree_reasons(self):
        subprocess.run(["git", "init", "-q"], cwd=self.repo, check=True)
        self.cli("init")
        path = self.repo / "docs4context/inventory.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        entry = data["not_applicable"]["sections"][0]
        entry["reason"] = "Reason in the proposed commit."
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=self.repo, check=True)
        entry["reason"] = "Reason under review."
        path.write_text(yaml.safe_dump(data), encoding="utf-8")
        location = f"{entry['path']} → {entry['section']}"
        summary = self.cli("check")
        self.assertIn("0 documents or document families", summary)
        self.assertIn("sections of existing documents", summary)
        self.assertIn("docs4context check --show-omissions", summary)
        self.assertNotIn(entry["reason"], summary)
        detail = self.cli("check", "--show-omissions")
        self.assertIn(f"{location} — {entry['reason']}", detail)
        self.assertNotIn("Reason in the proposed commit.", detail)
