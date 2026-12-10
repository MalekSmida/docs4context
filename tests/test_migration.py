import subprocess
import sysconfig
import tempfile
import unittest
from pathlib import Path

import yaml

from docs4context.examples import initialize
from docs4context.migration import MIGRATION
from docs4context.repository import DOCS_DIR, Snapshot
from docs4context.validation import check

PAGE = "engineering/Development Guide.md"
SHA = "0123456789abcdef" * 2 + "01234567"


class MigrationLedgerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name).resolve()
        initialize(self.repo)
        self.root = self.repo / DOCS_DIR
        self.legacy = self.repo / "docs"
        (self.legacy / "ops").mkdir(parents=True)
        for name in ("setup.md", "ops/restore.md", "ops/audit-2025.md", "empty.md"):
            (self.legacy / name).write_text("legacy notes")

    def ledger(self, entries, sources=("docs",)):
        data = {"format": 1, "sources": list(sources), "entries": entries}
        (self.root / MIGRATION).write_text(yaml.safe_dump(data, sort_keys=False))

    def errors(self, staged=False):
        return "\n".join(check(Snapshot(self.repo, staged), DOCS_DIR)[0])

    def complete(self):
        return [
            {"source": "docs/setup.md", "disposition": "moved", "destinations": [PAGE]},
            {"source": "docs/ops/restore.md", "disposition": "pending"},
            {"source": "docs/ops/audit-2025.md", "disposition": "archived",
             "location": f"https://github.com/example/archive/blob/{SHA}/audit-2025.md",
             "reason": "Dated exhibit kept with the audit archive."},
            {"source": "docs/empty.md", "disposition": "dropped", "reason": "Empty file."},
        ]

    def test_every_source_file_needs_a_disposition(self):
        self.assertEqual(self.errors(), "")  # A repository without a ledger is unaffected.
        self.ledger(self.complete()[:2])
        errors = self.errors()
        self.assertIn("entries: add docs/ops/audit-2025.md with a disposition", errors)
        self.assertIn("entries: add docs/empty.md with a disposition", errors)
        self.assertNotIn("docs/setup.md", errors)
        self.ledger(self.complete())
        self.assertEqual(self.errors(), "")
        # The record outlives the files it accounts for.
        for name in ("setup.md", "ops/audit-2025.md", "empty.md"):
            (self.legacy / name).unlink()
        self.assertEqual(self.errors(), "")

    def test_pages_may_link_only_to_pending_sources(self):
        self.ledger(self.complete())
        page = self.root / PAGE
        original = page.read_text()
        page.write_text(original + "\n[Restore](../../docs/ops/restore.md)\n")
        self.assertEqual(self.errors(), "")
        for name, disposition in (("setup.md", "moved"), ("ops/audit-2025.md", "archived"), ("empty.md", "dropped")):
            with self.subTest(disposition=disposition):
                page.write_text(original + f"\n[Legacy](../../docs/{name})\n")
                self.assertIn(f"{PAGE} → Reference: docs/{name} is recorded as {disposition}", self.errors())

    def test_entries_are_exact_and_archives_are_pinned(self):
        moved, pending, archived, dropped = self.complete()
        cases = (
            ([moved | {"destinations": ["engineering/Missing.md"]}], "is not an existing catalog page"),
            ([moved | {"reason": "extra"}], "a moved entry uses exactly"),
            ([pending | {"disposition": "later"}], "disposition must be one of"),
            ([archived | {"location": "https://github.com/example/archive/blob/main/audit-2025.md"}],
             "pin location to a full commit"),
            ([archived | {"location": "../archive/audit-2025.md"}], "http or https URL"),
            ([dropped | {"reason": " "}], "nonempty string for reason"),
            ([dropped, dropped], "duplicate source entry"),
            ([dropped | {"source": "notes/empty.md"}], "list the directory of this file under sources"),
            ([dropped | {"source": "../outside.md"}], "inside the repository"),
        )
        for entries, message in cases:
            with self.subTest(message=message):
                self.ledger(entries)
                self.assertIn(message, self.errors())
        self.ledger([], sources=["docs4context/engineering"])
        self.assertIn("name a legacy directory outside docs4context", self.errors())
        self.ledger([], sources=[])
        self.assertIn("list at least one legacy directory", self.errors())

    def test_check_reports_progress_and_the_staged_snapshot_is_independent(self):
        cli = Path(sysconfig.get_path("scripts")) / "docs4context"
        git = lambda *args: subprocess.run(["git", *args], cwd=self.repo, check=True, capture_output=True)
        git("init", "-q")
        self.ledger(self.complete())
        git("add", ".")
        result = subprocess.run([cli, "check"], cwd=self.repo, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Migration: 1 pending, 1 moved, 1 archived, 1 dropped. "
                      "3 recorded sources are still present and can be deleted.", result.stdout)
        # A file added only to the working tree is not part of the staged snapshot.
        (self.legacy / "new.md").write_text("later notes")
        self.assertIn("entries: add docs/new.md", self.errors())
        self.assertEqual(self.errors(staged=True), "")
