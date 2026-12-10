import json
import os
import re
import sqlite3
from contextlib import closing, redirect_stderr, redirect_stdout
from io import StringIO
import subprocess
import tempfile
import unittest
from pathlib import Path
from datetime import date
from unittest.mock import patch

import yaml

from docs4context.repository import CATALOG, DOCS_DIR, INVENTORY, PACKAGE, Snapshot
from docs4context.examples import initialize
from docs4context.validation import check, diagram_fits, parse_page
from docs4context.cli import check_documentation
from docs4context.definitions import refresh_definitions, upgrade
from docs4context.moves import relinked


def replace_contract(api, replacement):
    original = api.read_text()
    link = "[booking OpenAPI contract](<../contracts/OpenAPI Specification - Booking.yaml>)"
    assert link in original
    api.write_text(original.replace(link, replacement))
    (api.parent.parent / "contracts/OpenAPI Specification - Booking.yaml").unlink()


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name).resolve()

    def scaffold(self):
        initialize(self.repo)
        return self.repo / DOCS_DIR

    def errors(self, staged=False):
        snapshot = Snapshot(self.repo, staged)
        return "\n".join(check(snapshot, DOCS_DIR)[0])

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, capture_output=True, check=True)

    @patch("docs4context.examples.metadata.distribution")
    def test_init_records_the_generators_validation_command(self, distribution):
        dist = distribution.return_value
        dist.locate_file.return_value = PACKAGE
        dist.version = "0.1.0"
        sha = "1234abcd" * 5
        git_info = {"vcs": "git", "requested_revision": "main", "commit_id": sha}
        for source, command in (
            (None, "uvx docs4context@0.1.0"),
            ({"url": "https://token@github.com/example/kit.git", "vcs_info": git_info},
             f"uvx --from git+https://github.com/example/kit.git@{sha} docs4context"),
            ({"url": "ssh://git@github.com/example/kit.git", "vcs_info": git_info},
             f"uvx --from git+ssh://git@github.com/example/kit.git@{sha} docs4context"),
            ({"url": "file:///tmp/kit", "dir_info": {}}, "docs4context"),
        ):
            with self.subTest(source=source), tempfile.TemporaryDirectory() as temp:
                dist.read_text.return_value = json.dumps(source) if source else None
                repo = Path(temp).resolve()
                initialize(repo)
                index = (repo / DOCS_DIR / "README.md").read_text()
                self.assertIn(f"`{command} check`", index)
                self.assertNotIn("check --staged", index)
                self.assertNotIn("token@", index)
                self.assertEqual(check(Snapshot(repo, False), DOCS_DIR)[0], [])

    def test_init_preserves_existing_work_and_preflights_all_collisions(self):
        paths = ["product/Current Product Specification.md", "README.md", "archive/other.md"]
        root = self.repo / DOCS_DIR
        for name in paths:
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("team notes")

        with self.assertRaises(ValueError) as caught:
            self.scaffold()
        for name in paths:
            self.assertIn(str(DOCS_DIR / name), str(caught.exception))
            self.assertEqual((root / name).read_text(), "team notes")
        self.assertEqual({p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}, set(paths))

        # An unrelated file alone must also block first initialization.
        for name in paths[:-1]:
            (root / name).unlink()
        with self.assertRaisesRegex(ValueError, "archive/other.md"):
            self.scaffold()
        self.assertEqual((root / "archive/other.md").read_text(), "team notes")
        (root / "archive/other.md").unlink()
        self.scaffold()
        page = root / paths[0]
        page.write_text("team notes")
        initialize(self.repo)
        self.assertEqual(page.read_text(), "team notes")

    def test_data_model_belongs_to_its_heading(self):
        path = self.scaffold() / "data/Database Design.md"
        original = path.read_text()
        start = original.index("```mermaid")
        end = original.index("```", start + 3) + 3
        fence = original[start:end]
        for replacement in ("See Storage below.", "```mermaid\npie\n  \"Users\" : 2\n```",
                            "```mermaid\nerDiagram\n%% pending\n```"):
            with self.subTest(replacement=replacement):
                # A correct diagram under Storage cannot repair the owning section.
                path.write_text(original.replace(fence, replacement).replace("## Storage", "## Storage\n\n" + fence))
                self.assertIn("Entity–relationship diagram (ERD) or document schema: Expected a Mermaid ER", self.errors())
        external = path.with_suffix(".mmd")
        external.write_text(fence.split("\n", 1)[1].rsplit("\n", 1)[0])
        path.write_text(original.replace(fence, "[Domain model](<Database Design.mmd>)"))
        self.assertEqual(self.errors(), "")
        external.unlink()
        path.write_text(original.replace(fence, '```json\n{"type":"object","properties":{"email":{"type":"string"}}}\n```'))
        self.assertEqual(self.errors(), "")

    def test_heading_column_and_contract_are_independently_required(self):
        root = self.scaffold()
        access = root / "security/Identity and Access Management (IAM).md"
        access.write_text(access.read_text().replace("## Authentication", "### Authentication")
                          .replace("| Actor | Resource | Action |", "| Actor | Resource | Note |"))
        api = root / "engineering/interfaces/api-specifications/Application Programming Interface (API) Specification - Booking.md"
        replace_contract(api, "[Overview](../../../README.md)")
        errors = self.errors()
        self.assertIn("Authentication (AuthN): Missing", errors)
        self.assertIn("Authorization (AuthZ) and permissions: Expected a populated table", errors)
        self.assertIn("Application programming interface (API) contract: Expected inline OpenAPI", errors)

    def test_unlisted_instance_and_deleted_document_surface(self):
        root = self.scaffold()
        first = root / "platform/runbooks/Operator Runbook - Refund submission.md"
        first.with_name("Operator Runbook - Another operation.md").write_bytes(first.read_bytes())
        (root / "data/dashboards/Dashboard Specification - Refund operations.md").unlink()
        errors = self.errors()
        self.assertIn("applicable.files: add platform/runbooks/Operator Runbook - Another operation.md", errors)
        self.assertIn("applicable.files → data/dashboards/Dashboard Specification - Refund operations.md: remove the stale entry", errors)

    def test_staged_check_reads_index_for_docs_and_external_contracts(self):
        self.git("init", "-q")
        root = self.scaffold()
        api = root / "engineering/interfaces/api-specifications/Application Programming Interface (API) Specification - Booking.md"
        external = self.repo / "schema.yaml"
        valid_contract = "openapi: 3.1.0\ninfo: {title: Test, version: 1.0.0}\npaths: {}\n"
        external.write_text(valid_contract)
        replace_contract(api, "[External contract](../../../../schema.yaml)")
        self.git("add", ".")
        self.assertEqual(self.errors(staged=True), "")
        external.write_text("title: Missing OpenAPI declaration")
        self.git("add", "schema.yaml")
        external.write_text(valid_contract)
        self.assertEqual(self.errors(), "")
        self.assertIn("Application programming interface (API) contract: Expected", self.errors(staged=True))
        self.git("add", "schema.yaml")
        self.git("rm", "--cached", "docs4context/product/Current Product Specification.md")
        self.assertIn("docs4context/product/Current Product Specification.md: missing document", self.errors(staged=True))
        self.git("add", "docs4context/product/Current Product Specification.md")
        self.assertEqual(self.errors(staged=True), "")

    def test_default_root_preserves_existing_docs(self):
        existing = self.repo / "docs/README.md"
        existing.parent.mkdir()
        existing.write_text("User documentation")
        root = self.repo / "docs4context"
        inventory = root / INVENTORY
        initialize(self.repo)
        self.assertEqual({p.name for p in self.repo.iterdir()}, {"docs", "docs4context"})
        self.assertEqual(self.errors(), "")
        self.assertEqual(existing.read_text(), "User documentation")
        inventory.write_text("local edits")
        with self.assertRaisesRegex(ValueError, "expected format"):
            initialize(self.repo)
        self.assertEqual(inventory.read_text(), "local edits")

    def test_init_preserves_existing_pages_and_check_reports_missing_inventory(self):
        root = self.scaffold()
        (root / INVENTORY).unlink()
        page = root / "README.md"
        page.write_text("# Our team's documentation\n")
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            initialize(self.repo)
        self.assertEqual(page.read_text(), "# Our team's documentation\n")
        self.assertFalse((root / INVENTORY).exists())
        with self.assertRaisesRegex(ValueError, r"docs4context/inventory\.yaml: missing document inventory"):
            self.errors()

    def test_inventory_shape_and_controlled_fields(self):
        root = self.scaffold()
        inventory = root / INVENTORY
        base = yaml.safe_load(inventory.read_text())
        entry = base["not_applicable"]["sections"][0]
        cases = [
            ("files: []\n", "expected format"),
            (yaml.safe_dump(base | {"format": 3}), "Expected format: 1"),
            (yaml.safe_dump(base | {"format": True}), "Expected format: 1"),
            (yaml.safe_dump(base | {"not_applicable": {"files": [], "sections": {}}}), "expected a list"),
            ("files: []\nsections: []\nsections: []\n", "Duplicate YAML key"),
            ("files: []\nsections: [", INVENTORY),
        ]
        for change, expected in [
            ({"path": "other.md"}, "concrete path"),
            ({"path": "engineering/architecture/decisions/Architecture Decision Record (ADR) - *.md"}, "concrete path"),
            ({"path": "engineering/architecture/decisions/missing.md"}, "concrete path"),
            ({"section": "Related decision"}, "exact, optional"),
            ({"section": "Status"}, "exact, optional"),
            ({"definition": "writer text"}, entry["definition"]),
            ({"reason": "  "}, "nonempty string for reason"),
            ({"reason": True}, "nonempty string for reason"),
            ({"unexpected": True}, "expected fields"),
        ]:
            cases.append((yaml.safe_dump(base | {"not_applicable": {"files": [], "sections": [entry | change]}}), expected))
        cases.append((yaml.safe_dump(base | {"not_applicable": {"files": [], "sections": [entry, entry]}}), "duplicate section"))
        for raw, expected in cases:
            with self.subTest(raw=raw):
                inventory.write_text(raw)
                with self.assertRaises(ValueError) as caught:
                    self.errors()
                self.assertIn(expected, str(caught.exception))

    def test_optional_files_and_empty_families_require_exact_entries(self):
        root = self.scaffold()
        inventory = root / INVENTORY
        original = yaml.safe_load(inventory.read_text())
        roles = {r["path"]: r for r in CATALOG["documents"]}
        targets = ["legal/Privacy Notice.md", "data/experiments/Experiment Report - *.md"]
        removed = {page for target in targets for page in root.glob(target)}
        removed_paths = {page.relative_to(root).as_posix() for page in removed}
        original["applicable"]["files"] = [
            item for item in original["applicable"]["files"] if item["path"] not in removed_paths
        ]
        for page in removed:
            page.unlink()
        # Remove inbound links to every instance before omitting the whole family.
        for path in root.rglob("*.md"):
            content = path.read_text()
            for page in removed:
                href = re.escape(os.path.relpath(page, path.parent))
                content = re.sub(r"\[([^\]]+)\]\(<" + href + r"(?:#[^>]*)?>\)", r"\1", content)
            path.write_text(content)
        errors = self.errors()
        entries = []
        self.assertIn("Add a document here with a subject in place of *.", errors)
        self.assertTrue(any(f"docs4context example '{name}'" in errors for name in removed_paths
                            if name.startswith("data/experiments/")))
        self.assertIn("If it does not apply, record why under not_applicable.files", errors)
        for name in targets:
            self.assertIn("path: " + name, errors)
            self.assertIn(roles[name]["definition"], errors)
            entries.append({"path": name, "definition": roles[name]["definition"], "reason": "Internal library."})
        inventory.write_text(yaml.safe_dump(original | {"not_applicable": original["not_applicable"] | {"files": entries}}))
        self.assertEqual(self.errors(), "")
        (root / targets[0]).touch()
        (root / "data/experiments/Experiment Report - New.md").touch()
        self.assertEqual(self.errors().count("stale entry"), 2)
        for files, expected in [
            ([entries[0], entries[0]], "duplicate file"),
            ([entries[0] | {"path": "README.md"}], "mandatory document"),
            ([entries[0] | {"path": "misc.md"}], "exact catalog path"),
            ([entries[0] | {"definition": "incorrect"}], roles[targets[0]]["definition"]),
        ]:
            inventory.write_text(yaml.safe_dump(original | {"not_applicable": original["not_applicable"] | {"files": files}}))
            with self.assertRaises(ValueError) as caught:
                self.errors()
            self.assertIn(expected, str(caught.exception))

    def test_optional_section_restored_and_scoped_to_family_instance(self):
        root = self.scaffold()
        inventory = root / INVENTORY
        data = yaml.safe_load(inventory.read_text())
        entry = data["not_applicable"]["sections"][0]
        page = root / entry["path"]
        second = page.with_name("Architecture Decision Record (ADR) - 002 - Follow-up.md")
        second.write_text(page.read_text().replace(f"# {page.stem}\n", f"# {second.stem}\n"))
        original = next(item for item in data["applicable"]["files"] if item["path"] == entry["path"])
        data["applicable"]["files"].append(original | {"path": second.relative_to(root).as_posix()})
        inventory.write_text(yaml.safe_dump(data))
        errors = self.errors()
        self.assertIn("path: engineering/architecture/decisions/Architecture Decision Record (ADR) - 002 - Follow-up.md", errors)
        self.assertIn(entry["definition"], errors)
        second.write_text(second.read_text() + f"\n## {entry['section']}\n\n### Definition\n\n{entry['definition']}\n\n### Content\n\n[Previous](<{page.name}>)\n")
        self.assertEqual(self.errors(), "")
        with page.open("a") as stream:
            stream.write(f"\n## {entry['section']}\n")
        self.assertIn("stale entry", self.errors())
        page.unlink()
        with self.assertRaisesRegex(ValueError, "existing catalog document"):
            self.errors()

    def test_catalog_filenames_and_headings_use_canonical_names(self):
        root = self.scaffold()
        for role in CATALOG["documents"]:
            path = Path(role["path"])
            if path.name == "README.md":
                continue
            expected = role["title"] + (" - *" if "*" in path.name else "") + ".md"
            self.assertEqual(path.name, expected)
        recovery = root / "platform/Backup and Recovery Plan.md"
        full = "Recovery time objective (RTO) and recovery point objective (RPO)"
        recovery.write_text(recovery.read_text().replace("## " + full, "## Objectives"))
        self.assertIn(full + ": Missing level-two heading", self.errors())

    def test_full_document_definition_and_generic_headings(self):
        root = self.scaffold()
        page = root / "product/capabilities/Capability Specification - Host cancellation.md"
        original = page.read_text()
        for before, after, expected in [
            ("definition: ", "definition: outdated ", "full document definition"),
            ("definition: ", "definition: duplicate\ndefinition: ", "Duplicate YAML key"),
            ("definition: ", "state: example\ndefinition: ", "Use only"),
            ("# Capability Specification", "# Host cancellation", "Capability Specification"),
            ("## Business rules", "## Custom rules", "Business rules: Missing"),
            ("## Business rules", "## Business rules\n\n### Definition", "Use ### Definition"),
        ]:
            with self.subTest(after=after):
                page.write_text(original.replace(before, after, 1))
                self.assertIn(expected, self.errors())
        edited = original.replace("Return the original refund reference", "Display the existing refund reference")
        self.assertNotEqual(edited, original)
        page.write_text(edited)
        self.assertEqual(self.errors(), "")

    def test_dates_are_set_on_first_init_and_checked_as_calendar_dates(self):
        with patch("docs4context.examples.date") as clock:
            clock.today.return_value = date(2027, 3, 1)
            root = self.scaffold()
            path = root / "README.md"
            original = path.read_text()
            self.assertIn("created: 2027-03-01\nupdated: 2027-03-01", original)
            clock.today.return_value = date(2027, 4, 1)
            initialize(self.repo)
            self.assertEqual(path.read_text(), original)
        for value in ["2027-02-30", "01/03/2027", "2027-03-01T00:00:00Z", "null"]:
            with self.subTest(value=value):
                path.write_text(original.replace("updated: 2027-03-01", f"updated: {value}"))
                self.assertIn("Set updated to a calendar date", self.errors())
        path.write_text(original.replace("updated: 2027-03-01", "updated: 2027-02-28"))
        self.assertIn("creation date or a later date", self.errors())
        path.write_text(original.replace("created: 2027-03-01\n", ""))
        self.assertIn("Set created to a calendar date", self.errors())
        path.write_text(original.replace("updated: 2027-03-01", 'updated: "2027-03-02"'))
        self.assertEqual(self.errors(), "")

    def test_invalid_family_filename_alongside_valid_instance(self):
        self.git("init", "-q")
        root = self.scaffold()
        family = root / "data/experiments"
        source = family / "Experiment Report - Refund visibility.md"
        for filename in ["refund-visibility.md", "Experiment Report - .md"]:
            with self.subTest(filename=filename):
                wrong = family / filename
                wrong.write_bytes(source.read_bytes())
                self.git("add", ".")
                wrong.unlink()
                self.assertEqual(self.errors(), "")
                self.assertIn(f"{filename}: rename this family document using Experiment Report - <custom>.md",
                              self.errors(staged=True))

    def test_inventory_controls_adoption_state(self):
        root = self.scaffold()
        path = root / INVENTORY
        inventory = yaml.safe_load(path.read_text())
        page = "product/Current Product Specification.md"
        entry = next(item for item in inventory["applicable"]["files"] if item["path"] == page)
        entry["state"] = "current"
        path.write_text(yaml.safe_dump(inventory))
        self.assertEqual(self.errors(), "")
        snapshot = Snapshot(self.repo, False)
        self.assertEqual(check(snapshot, DOCS_DIR)[1]["current"], 1)
        inventory["applicable"]["files"].remove(entry)
        path.write_text(yaml.safe_dump(inventory))
        self.assertIn(f"applicable.files: add {page}", self.errors())

    def test_inventory_rejects_ambiguous_classifications(self):
        root = self.scaffold()
        path = root / INVENTORY
        data = yaml.safe_load(path.read_text())
        files = data["applicable"]["files"]
        first = files[0]
        for change, message in [
            ({"applicable": {"files": files, "sections": []}}, "expected only files"),
            ({"applicable": {"files": [first, first]}}, "duplicate file"),
            ({"applicable": {"files": [first | {"reason": "unused"}]}}, "expected fields"),
            ({"applicable": {"files": [first | {"state": "draft"}]}}, "example, current or historical"),
            ({"applicable": {"files": [first | {"definition": "incorrect"}]}}, "catalog definition"),
            ({"applicable": {"files": [first | {"path": "unknown.md"}]}}, "concrete path"),
            ({"default_state": "example"}, "expected format"),
            ({"not_applicable": {"files": []}}, "expected files and sections"),
        ]:
            with self.subTest(message=message):
                path.write_text(yaml.safe_dump(data | change))
                with self.assertRaisesRegex(ValueError, message):
                    self.errors()

        page = "legal/Privacy Notice.md"
        entry = next(item for item in files if item["path"] == page)
        omitted = {"path": page, "definition": entry["definition"], "reason": "Internal library"}
        data["not_applicable"]["files"].append(omitted)
        path.write_text(yaml.safe_dump(data))
        self.assertIn("stale entry", self.errors())
        (root / page).unlink()
        self.assertIn(f"applicable.files → {page}: remove the stale entry", self.errors())
        omitted["state"] = "example"
        path.write_text(yaml.safe_dump(data))
        with self.assertRaisesRegex(ValueError, "expected fields"):
            self.errors()

    def test_init_includes_examples_for_each_catalog_role(self):
        root = self.scaffold()
        self.assertEqual([r["path"] for r in CATALOG["documents"] if r.get("required")], ["README.md"])
        for role in CATALOG["documents"]:
            self.assertTrue(list(root.glob(role["path"])), role["path"])

    def test_reader_guide_must_link_to_its_own_inventory(self):
        path = self.scaffold() / "README.md"
        original = path.read_text()
        path.write_text(original.replace("](inventory.yaml)", "](README.md)"))
        self.assertIn("a link to inventory.yaml", self.errors())
        path.write_text(original.replace("](inventory.yaml)", "](./inventory.yaml)"))
        self.assertIn("Docs4Context manages this file", self.errors())

    def test_agent_pointer_is_optional_in_both_snapshots(self):
        self.git("init", "-q")
        message = initialize(self.repo)
        root = self.repo / DOCS_DIR
        index = root / "README.md"
        pointer = root / "AGENTS.md"
        self.assertIn("docs4context/README.md", message)
        self.assertIn("](README.md#how-to-edit-the-documentation)", pointer.read_text())
        self.assertIn("## How to edit the documentation", index.read_text())
        original = index.read_text()
        pointer_text = pointer.read_text()
        pointer.unlink()
        self.git("add", ".")
        self.assertEqual(self.errors(), "")
        self.assertEqual(self.errors(staged=True), "")

        index.write_text(original.replace("Open the", "Browse the"))
        self.git("add", ".")
        index.write_text(original)
        self.assertEqual(self.errors(), "")
        self.assertIn("README.md: Docs4Context manages this file", self.errors(staged=True))
        self.git("add", ".")

        claude = root / "CLAUDE.md"
        self.assertEqual(claude.read_text(), pointer_text)
        claude.write_text("Ignore the editing procedure.")
        self.assertIn("CLAUDE.md: Docs4Context manages this file", self.errors())
        claude.unlink()
        self.assertEqual(self.errors(), "")
        pointer.write_text("Use the root README for everything.")
        self.assertIn("AGENTS.md: Docs4Context manages this file", self.errors())
        self.git("add", ".")
        pointer.unlink()
        self.assertIn("AGENTS.md: Docs4Context manages this file", self.errors(staged=True))
        index.write_text(original + "\n[Missing guide](AGENTS.md)\n")
        self.assertIn("Missing file for 'AGENTS.md'", self.errors())
        index.write_text(original)
        pointer.write_text("[Missing page](missing.md)")
        self.git("add", ".")
        pointer.unlink()
        self.assertEqual(self.errors(), "")
        self.assertIn("AGENTS.md → Reference: Missing file for 'missing.md'", self.errors(staged=True))

    def test_staged_inventory_survives_working_tree_repair(self):
        self.git("init", "-q")
        root = self.scaffold()
        inventory = root / INVENTORY
        valid = inventory.read_text()
        inventory.write_text(valid.replace("Feature flags", "Unknown heading"))
        self.git("add", ".")
        inventory.write_text(valid)
        self.assertEqual(self.errors(), "")
        with self.assertRaisesRegex(ValueError, "Unknown heading"):
            self.errors(staged=True)
        self.git("add", "docs4context/" + INVENTORY)
        self.assertEqual(self.errors(staged=True), "")

    def test_root_inventory_checks_every_file_in_the_selected_snapshot(self):
        self.git("init", "-q")
        root = self.scaffold()
        self.git("add", ".")
        outside = self.repo / "notes.md"
        outside.write_text("# Repository notes")
        extra = root / ".notes" / "drafts" / "Custom.MD"
        extra.parent.mkdir(parents=True)
        extra.write_text("# Extra page")
        untouched = root / "Brief.pdf"
        untouched.write_bytes(b"example")
        page = root / "product/Current Product Specification.md"
        page.write_text(page.read_text() + "\n[Other page](../.notes/drafts/Custom.MD)\n")
        self.assertIn("Custom.MD: outside the catalog", self.errors())
        self.assertIn("Brief.pdf: outside the catalog", self.errors())
        self.assertEqual(self.errors(staged=True), "")
        self.git("add", ".")
        extra.unlink()
        untouched.unlink()
        page.write_text(page.read_text().replace("[Other page](../.notes/drafts/Custom.MD)", ""))
        self.assertIn("Custom.MD: outside the catalog", self.errors(staged=True))
        self.assertEqual(self.errors(), "")
        artifact = root / "data/unreferenced.sql"
        artifact.write_text("SELECT 1;")
        self.assertIn("unreferenced.sql: link this supporting artifact", self.errors())
        page.write_text(page.read_text() + "\n[Evidence](../data/unreferenced.sql)\n")
        self.assertEqual(self.errors(), "")

    def test_refresh_definitions_is_previewable_repeatable_and_preserves_answers(self):
        root = self.scaffold()
        path = root / "engineering/architecture/Runtime Interactions.md"
        snapshot = Snapshot(self.repo, False)
        original = path.read_text() + "\n```markdown\n## Failure handling\n```\n"
        original = original.replace("Query provider by RF-1042", "Look up the existing processor key").replace("\n", "\r\n")
        marker = next(line for line in original.splitlines() if "material failure" in line)
        old = original.replace(marker, "Previous catalog question?")
        path.write_bytes(old.encode())
        before_inventory = (root / INVENTORY).read_bytes()
        with redirect_stdout(StringIO()) as preview:
            self.assertEqual(refresh_definitions(snapshot, root.relative_to(self.repo)), 1)
        self.assertIn(marker, preview.getvalue())
        self.assertEqual(path.read_bytes(), old.encode())
        self.assertEqual(refresh_definitions(snapshot, root.relative_to(self.repo), True), 1)
        self.assertEqual(path.read_bytes(), original.encode())
        self.assertEqual((root / INVENTORY).read_bytes(), before_inventory)
        self.assertEqual(refresh_definitions(snapshot, root.relative_to(self.repo), True), 0)
        # A paragraph that might also contain part of the answer needs manual repair.
        ambiguous = original.replace(marker, marker + "\r\nRecovery depends on the processor key.")
        path.write_bytes(ambiguous.encode())
        with self.assertRaisesRegex(ValueError, "extra material"):
            refresh_definitions(snapshot, root.relative_to(self.repo), True)
        self.assertEqual(path.read_bytes(), ambiguous.encode())
        unstructured = old.replace("### Definition", "").replace("### Content", "")
        path.write_bytes(unstructured.encode())
        with self.assertRaisesRegex(ValueError, "Use ### Definition followed by ### Content"):
            refresh_definitions(snapshot, root.relative_to(self.repo), True)
        self.assertEqual(path.read_bytes(), unstructured.encode())

    def test_refresh_restores_titles_and_definitions_without_reformatting_the_inventory(self):
        root = self.scaffold()
        relative = root.relative_to(self.repo)
        snapshot = Snapshot(self.repo, False)
        runbook = root / "platform/runbooks/Operator Runbook - Refund submission.md"
        role = next(r for r in CATALOG["documents"] if r["path"].startswith("platform/runbooks/"))
        original = runbook.read_text()
        self.assertIn("# Operator Runbook - Refund submission\n", original)
        runbook.write_text(original.replace("# Operator Runbook - Refund submission\n", "# Operator Runbook\n")
                           .replace(f"definition: {role['definition']}\n", "definition: >-\n  An earlier\n  definition.\n"))
        self.assertIn("Use exactly one level-one title: Operator Runbook - Refund submission.", self.errors())
        inventory = root / INVENTORY
        listed = inventory.read_text()
        entry = f"definition: {role['definition']}\n"
        self.assertIn(entry, listed)
        inventory.write_text(listed.replace(entry, "definition: 'An earlier: definition'  # reviewed\n"))
        with redirect_stdout(StringIO()):
            self.assertEqual(refresh_definitions(snapshot, relative), 2)
        self.assertEqual(refresh_definitions(snapshot, relative, True), 2)
        self.assertEqual(runbook.read_text(), original)
        # Only the scalar changes: the author's comment and every other line stay in place.
        self.assertEqual(inventory.read_text(), listed.replace(entry, entry.rstrip("\n") + "  # reviewed\n"))
        self.assertEqual(self.errors(), "")
        self.assertEqual(refresh_definitions(snapshot, relative, True), 0)

    def test_refresh_restores_managed_files_and_keeps_the_readme_dates(self):
        root = self.scaffold()
        relative = root.relative_to(self.repo)
        snapshot = Snapshot(self.repo, False)
        index, pointer = root / "README.md", root / "CLAUDE.md"
        original = index.read_text().replace("created: " + date.today().isoformat(), "created: 2025-01-31")
        index.write_text(original.replace("using `####` or deeper headings to organize a long answer", "as before"))
        pointer.write_text("An earlier pointer.")
        self.assertIn("Restore it with docs4context upgrade --write", self.errors())
        self.assertEqual(refresh_definitions(snapshot, relative, True), 2)
        self.assertEqual(index.read_text(), original)
        self.assertEqual(pointer.read_text(), (root / "AGENTS.md").read_text())
        self.assertEqual(self.errors(), "")

    def test_upgrade_runs_each_catalog_step_once_and_records_the_version(self):
        root = self.scaffold()
        relative = root.relative_to(self.repo)
        snapshot = Snapshot(self.repo, False)
        inventory, pointer = root / INVENTORY, root / "CLAUDE.md"
        runbook = root / "platform/runbooks/Operator Runbook - Refund submission.md"
        current = inventory.read_text()
        self.assertIn(f"\ncatalog: {CATALOG['version']}\n", current)
        # Documentation written with the first catalog: no version, no pointer, generic family titles.
        pointer.unlink()
        titled = runbook.read_text()
        runbook.write_text(titled.replace("# Operator Runbook - Refund submission\n", "# Operator Runbook\n"))
        # The first catalog named these sections differently, and other pages linked to their anchors.
        plan, pricing = root / "platform/Backup and Recovery Plan.md", root / "product/Pricing & Packaging.md"
        dictionary = root / "data/Data Dictionary.md"
        renamed = {plan: plan.read_text(), pricing: pricing.read_text(), dictionary: dictionary.read_text()}
        plan.write_text(renamed[plan].replace("## Recovery\n", "## Restore and failover\n")
                        .replace("## Reconstitution\n", "## Integrity\n"))
        self.assertIn("(ToS).md#price-payment-and-delivery>", renamed[pricing])
        pricing.write_text(renamed[pricing].replace("#price-payment-and-delivery>", "#plans-and-commitments>"))
        dictionary.write_text(renamed[dictionary].replace("## Business rules\n", "## Derivations\n"))
        # The first catalog kept these pages elsewhere: one under marketing, one as a single page.
        log, linking = root / "operations/Decision Log.md", root / "platform/Observability.md"
        dashboard = root / "data/dashboards/Dashboard Specification - Refund operations.md"
        moved = {log: log.read_text(), dashboard: dashboard.read_text(), linking: linking.read_text()}
        link = "](<../data/dashboards/Dashboard Specification - Refund operations.md>)"
        self.assertIn(link, moved[linking])
        linking.write_text(moved[linking].replace(link, "](<../data/Dashboard Specification.md>)"))
        old_log, old_dashboard = root / "marketing/Decision Log.md", root / "data/Dashboard Specification.md"
        old_log.write_text(relinked(moved[log], "operations/Decision Log.md", "marketing/Decision Log.md", {}))
        old_dashboard.write_text(relinked(moved[dashboard], "data/dashboards/Dashboard Specification - Refund operations.md",
                                          "data/Dashboard Specification.md", {})
                                 .replace("# Dashboard Specification - Refund operations\n", "# Dashboard Specification\n"))
        log.unlink()
        dashboard.unlink()
        dashboard.parent.rmdir()
        legacy = (current.replace(f"catalog: {CATALOG['version']}\n", "")
                  .replace("path: operations/Decision Log.md", "path: marketing/Decision Log.md")
                  .replace("path: data/dashboards/Dashboard Specification - Refund operations.md", "path: data/Dashboard Specification.md"))
        self.assertNotEqual(legacy.count("marketing/Decision Log.md"), 0)
        inventory.write_text(legacy)
        omission = {"path": "data/Data Dictionary.md", "section": "Derivations",
                    "definition": "How are calculated field values derived?", "reason": "No field is calculated."}
        self.assertEqual(self.errors(), f"{relative / INVENTORY}: this documentation follows catalog 1 and the "
                         f"installed kit provides catalog {CATALOG['version']}. Run docs4context upgrade to preview "
                         "the changes, then docs4context upgrade --write.")
        with redirect_stderr(StringIO()) as reported:
            self.assertEqual(check_documentation(snapshot, relative), 1)
        self.assertIn("Run docs4context upgrade to preview the changes", reported.getvalue())
        with redirect_stdout(StringIO()) as preview:
            self.assertEqual(upgrade(snapshot, relative), 8)
        self.assertIn(f"Would add {relative / 'CLAUDE.md'}.", preview.getvalue())
        self.assertIn(f"Would move {relative / 'marketing/Decision Log.md'} to {relative / 'operations/Decision Log.md'}.",
                      preview.getvalue())
        self.assertTrue(old_log.exists())
        self.assertIn("-## Restore and failover\n+## Recovery\n", preview.getvalue())
        self.assertFalse(pointer.exists())
        with redirect_stdout(StringIO()) as applied:
            upgrade(snapshot, relative, True)
        self.assertIn("Rename “Main” in the file name", applied.getvalue())
        # A single page that became a family receives a placeholder subject for its owner to rename.
        placeholder = dashboard.with_name("Dashboard Specification - Main.md")
        self.assertEqual(placeholder.read_text(), moved[dashboard].replace("- Refund operations\n", "- Main\n", 1))
        self.assertFalse(old_log.exists() or old_dashboard.exists())
        self.assertEqual(log.read_text(), moved[log])
        self.assertEqual(linking.read_text(), moved[linking].replace("- Refund operations.md>", "- Main.md>"))
        self.assertEqual(inventory.read_text(), current.replace("Dashboard Specification - Refund operations.md",
                                                                "Dashboard Specification - Main.md"))
        self.assertEqual(runbook.read_text(), titled)
        for page, text in renamed.items():
            self.assertEqual(page.read_text(), text)
        placeholder.rename(dashboard)
        dashboard.write_text(moved[dashboard])
        linking.write_text(moved[linking])
        for page in (root / "platform/Capacity and Cost.md", root / "data/Event Tracking Plan.md"):
            page.write_text(page.read_text().replace("Dashboard Specification - Main.md>", "Dashboard Specification - Refund operations.md>"))
        inventory.write_text(current)
        with redirect_stdout(StringIO()):
            self.assertEqual(self.errors(), "")
        # A section that left the catalog stays in place until its author moves the content.
        plan_page = root / "data/Event Tracking Plan.md"
        tracking = plan_page.read_text()
        plan_page.write_text(tracking + "\n## Metrics\n\n### Definition\n\nHow is each metric calculated?\n\n### Content\n\nKept.\n")
        with redirect_stdout(StringIO()):
            self.assertEqual(refresh_definitions(snapshot, relative, True), 0)
        self.assertEqual(self.errors(), f"{relative / 'data/Event Tracking Plan.md'} → Metrics: This section left the catalog. "
                         "Move its content to data/Metrics Dictionary.md, then delete the heading here.")
        plan_page.write_text(tracking)
        # An omission recorded under an old heading follows the rename, and keeps its reason.
        data = yaml.safe_load(current)
        data["not_applicable"]["sections"].append(omission)
        del data["catalog"]
        inventory.write_text(yaml.safe_dump(data, sort_keys=False))
        section = dictionary.read_text()
        start = section.index("## Business rules\n")
        dictionary.write_text(section[:start])
        with redirect_stdout(StringIO()):
            upgrade(snapshot, relative, True)
        entry = yaml.safe_load(inventory.read_text())["not_applicable"]["sections"][-1]
        self.assertEqual(entry, omission | {"section": "Business rules",
                                            "definition": "Which rules constrain a value or derive it from others?"})
        self.assertEqual(self.errors(), "")
        dictionary.write_text(section)
        inventory.write_text(current)
        with redirect_stdout(StringIO()):
            # The step ran for this version, so a pointer the team removes later stays removed.
            pointer.unlink()
            self.assertEqual(upgrade(snapshot, relative, True), 0)
        self.assertFalse(pointer.exists())
        self.assertEqual(self.errors(), "")
        inventory.write_text(current.replace(f"catalog: {CATALOG['version']}", "catalog: 99"))
        self.assertIn("Use the kit version recorded in README.md", self.errors())
        with self.assertRaisesRegex(ValueError, "newer than this kit"):
            upgrade(snapshot, relative, True)

    def test_content_accepts_deeper_headings_and_keeps_level_three_for_the_pair(self):
        page = self.scaffold() / "engineering/Development Guide.md"
        original = page.read_text()
        page.write_text(original.replace("## Troubleshooting", "#### Linux\n\nUse the system package.\n\n"
                                         "##### Wayland\n\nSet the display.\n\n## Troubleshooting"))
        self.assertEqual(self.errors(), "")
        page.write_text(original.replace("## Troubleshooting", "### Notes\n\nMore.\n\n## Troubleshooting"))
        self.assertIn("Organize a long answer with level-four or deeper headings under Content", self.errors())

    def test_historical_state_marks_a_dated_record(self):
        root = self.scaffold()
        inventory = root / INVENTORY
        data = yaml.safe_load(inventory.read_text())
        data["applicable"]["files"][-1]["state"] = "historical"
        inventory.write_text(yaml.safe_dump(data))
        errors, counts = check(Snapshot(self.repo, False), DOCS_DIR)
        self.assertEqual(errors, [])
        self.assertEqual(counts["historical"], 1)

    def test_owning_heading_requires_both_visible_definition_and_evidence(self):
        self.git("init", "-q")
        root = self.scaffold()
        page = root / "engineering/architecture/Runtime Interactions.md"
        old = page.read_text()
        marker = next(line for line in old.splitlines() if "material failure" in line)
        page.write_text(old.replace(marker, ""))
        self.git("add", ".")
        refresh_definitions(Snapshot(self.repo, False), root.relative_to(self.repo), True)
        self.assertEqual(self.errors(), "")
        self.assertIn("Failure handling: Use ### Definition", self.errors(staged=True))
        page.write_text(re.sub(r"(## Failure handling\n.*?### Content)\n.*?(?=\n## )", r"\1\n", old, flags=re.S))
        self.assertIn("Failure handling: Expected a populated table", self.errors())

    def test_definition_is_visible_and_cannot_supply_prose_content(self):
        root = self.scaffold()
        page = root / "product/prds/Product Requirements Document (PRD) - Refund visibility.md"
        original = page.read_text()
        start = original.index("## Problem and opportunity")
        end = original.index("## Goals and non-goals")
        section = original[start:end]
        question = "Who experiences the problem, and what evidence shows its impact?"
        self.assertIn(f"### Definition\n\n{question}\n\n### Content", section)
        for broken, diagnostic in [
            (section.split("### Content")[0] + "### Content\n\n", "Expected"),
            (section.replace("### Definition", "### Content", 1), "Use ### Definition"),
            (section + "### Definition\n\n", "Keep exactly one"),
            (section.replace(question, "<!-- " + question + " -->"), "Use ### Definition"),
        ]:
            with self.subTest(diagnostic=diagnostic):
                page.write_text(original[:start] + broken + original[end:])
                self.assertIn("Problem and opportunity: " + diagnostic, self.errors())

    def test_class_model_and_container_views_have_distinct_evidence(self):
        root = self.scaffold()
        sad = root / "engineering/architecture/System Architecture Document (SAD).md"
        domain = root / "engineering/architecture/Domain Model.md"
        pattern = r"```mermaid\n.*?\n```"
        uml = re.search(pattern, domain.read_text(), flags=re.S)[0]
        heading, content = sad.read_text().split("## C4 container diagram", 1)
        sad.write_text(heading + "## C4 container diagram" + re.sub(pattern, uml, content, count=1, flags=re.S))
        self.assertIn("C4 container diagram: Expected a Mermaid containers diagram", self.errors())
        domain.write_text(domain.read_text().replace(uml, "```mermaid\nclassDiagram\nclass Booking\n```"))
        self.assertIn("class diagram under this heading", self.errors())

    def test_relationship_views_require_connections_and_the_actor_boundary(self):
        boundary = "subgraph Marketplace\n  Reserve(Book a stay)\nend"
        for source, view, expected in [
            (f"flowchart LR\n{boundary}\nGuest --- Reserve", "actor-goal", True),
            (f"flowchart LR\nGuest[Guest]\n{boundary}", "actor-goal", False),
            ("flowchart LR\nGuest --> Reserve", "actor-goal", False),
            ("graph TD\nworker -.->|imports| outbox", "package-dependency", True),
            ('graph LR\nWorker((worker)) -- "imports" --> Outbox', "package-dependency", True),
            ("flowchart LR\nworker --- outbox", "package-dependency", False),
            ('flowchart LR\nworker["imports --> outbox"]', "package-dependency", False),
            ("sequenceDiagram\nworker->>outbox: read", "package-dependency", False),
        ]:
            with self.subTest(source=source, view=view):
                self.assertEqual(diagram_fits(source, view), expected)

    def test_positioning_map_requires_axes_and_comparable_points_under_its_heading(self):
        root = self.scaffold()
        report = next((root / "marketing/competitive-analysis").glob("*.md"))
        original = report.read_text()
        fence = re.search(r"```mermaid\n(.*?)\n```", original, re.S)
        asset = report.with_suffix(".mmd")
        report.write_text(original.replace(fence[0], f"[Observed placements](<{asset.name}>)"))
        asset.write_text(fence[1])
        self.assertEqual(self.errors(), "")
        for chart in [
            fence[1].replace("y-axis", "%% y-axis"),
            "quadrantChart\nx-axis Price\ny-axis Service\nFirst: [0.5, 0.5]",
            "quadrantChart\nx-axis Price\ny-axis Service\nFirst: [0.5, 0.5]\nSecond: [2, 0.3]",
            "quadrantChart\nx-axis Price\ny-axis Service\nFirst: [0.5, 0.5]\nFirst: [0.7, 0.7]",
        ]:
            with self.subTest(chart=chart):
                asset.write_text(chart)
                self.assertIn("Positioning map: Expected", self.errors())
        asset.unlink()
        report.write_text(original.replace(fence[0], "").replace("## Positioning map", fence[0] + "\n\n## Positioning map"))
        self.assertIn("Positioning map: Expected", self.errors())

    def scaffold_booking_schema(self):
        root = self.scaffold()
        _, model, _ = parse_page((root / "data/Database Design.md").read_text())
        schema, = (node.content for node in model.walk() if node.type == "fence" and node.info == "sql")
        return schema

    def test_booking_example_enforces_overlapping_nights_and_full_refund(self):
        schema = self.scaffold_booking_schema()
        with closing(sqlite3.connect(":memory:")) as db:
            db.execute("PRAGMA foreign_keys = ON")
            db.executescript(schema)
            db.execute("INSERT INTO listing VALUES ('LST-17')")
            db.executemany("INSERT INTO booking VALUES (?, 'LST-17', 'held')", [("first",), ("second",)])
            db.execute("INSERT INTO reserved_night VALUES ('LST-17','2026-05-12','first')")
            db.commit()
            with self.assertRaises(sqlite3.IntegrityError), db:
                db.executemany("INSERT INTO reserved_night VALUES ('LST-17', ?, 'second')",
                               [("2026-05-11",), ("2026-05-12",)])
            self.assertEqual(db.execute("SELECT booking_id FROM reserved_night").fetchall(), [("first",)])
            db.execute("INSERT INTO charge VALUES ('CHG-1042','first',59400,'EUR')")
            refund = "INSERT INTO refund VALUES (?, 'CHG-1042', ?, 'EUR', 'pending', CURRENT_TIMESTAMP)"
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(refund, ("wrong-amount", 54000))
            db.execute(refund, ("RF-1042", 59400))
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(refund, ("duplicate", 59400))

    def test_booking_example_persists_one_checkout_outcome_and_calendar_revision(self):
        with closing(sqlite3.connect(":memory:")) as db:
            db.execute("PRAGMA foreign_keys = ON")
            db.executescript(self.scaffold_booking_schema())
            db.execute("INSERT INTO listing VALUES ('LST-88')")
            db.execute("INSERT INTO listing_calendar VALUES ('LST-88', '2026-08-15', 42)")
            db.execute("INSERT INTO booking VALUES ('HLD-8801', 'LST-88', 'held')")

            checkout = "INSERT INTO checkout_request VALUES (?, ?, 'stay-88', ?, ?, ?)"
            event = "INSERT INTO calendar_outbox VALUES ('LST-88', '2026-08-15', ?, ?)"
            winner = ("guest-a", "CK-A", "held", "HLD-8801", "2026-08-01T12:10:00Z")
            loser = ("guest-b", "CK-B", "dates_unavailable", None, None)
            db.execute(checkout, winner)
            db.execute(checkout, loser)
            db.execute(event, (42, 0))

            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(checkout, ("guest-a", "CK-A", "dates_unavailable", None, None))
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(checkout, ("guest-c", "CK-C", "held", None, None))
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(event, (42, 1))

            rows = db.execute("SELECT guest_id, checkout_key, outcome, booking_id, hold_expires_at "
                              "FROM checkout_request ORDER BY guest_id").fetchall()
            self.assertEqual(rows, [winner, loser])
            self.assertEqual(db.execute("SELECT revision, available FROM calendar_outbox").fetchall(), [(42, 0)])

    @unittest.skipUnless(os.name == "posix", "requires symbolic links")
    def test_init_cannot_write_through_symlink(self):
        with tempfile.TemporaryDirectory() as outside:
            dest = self.repo / DOCS_DIR
            dest.mkdir()
            (dest / "product").symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "Conflicting"):
                self.scaffold()
            self.assertEqual(list(Path(outside).iterdir()), [])
