"""Command line interface for Docs4Context."""

import argparse
import subprocess
import sys
from pathlib import Path, PurePosixPath

from .definitions import refresh_definitions, upgrade
from .examples import example_page, export_examples, initialize
from .hooks import local_hook
from .migration import migration_summary
from .omissions import load_inventory
from .repository import DOCS_DIR, INVENTORY, Snapshot, repository_root
from .validation import check


def check_documentation(snapshot, root, show_omissions=False):
    # check reads the inventory itself, so documentation written for another catalog gets the upgrade instruction.
    errors, counts = check(snapshot, root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    inventory = load_inventory(snapshot, root)
    files = counts.pop("omitted files/families")
    sections = counts.pop("omitted sections")
    summary = ", ".join(f"{n} {label}" for label, n in sorted(counts.items()))
    print(f"{root}: structurally valid ({summary}).")
    if files or sections:
        file_label = "document or document family" if files == 1 else "documents or document families"
        section_label = "section" if sections == 1 else "sections"
        print(f"Marked not applicable: {files} {file_label}, {sections} {section_label} of existing documents.")
        if show_omissions:
            for path, reason in sorted(inventory.omitted_files.items()):
                print(f"  {path} — {reason}")
            for path, headings in sorted(inventory.omitted_sections.items()):
                for heading, reason in sorted(headings.items()):
                    print(f"  {path} → {heading} — {reason}")
        else:
            print("If the project's scope has changed, run docs4context check --show-omissions "
                  "to review these items and their reasons.")
    elif show_omissions:
        print("No documents or sections are marked not applicable.")
    documents = {root / name for name in inventory.states}
    progress = migration_summary(snapshot, root, documents)
    if progress:
        print(progress)
    return 0


def documentation_snapshot(staged=False):
    repo = repository_root(staged)
    root = PurePosixPath(Path.cwd().relative_to(repo)) / DOCS_DIR
    return Snapshot(repo, staged), root


def staged_check():
    try:
        snapshot, root = documentation_snapshot(staged=True)
        return check_documentation(snapshot, root)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(f"docs4context: {exc}", file=sys.stderr)
        return 1


def main(argv=None):
    parser = argparse.ArgumentParser(prog="docs4context")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init", help="Create the docs4context/ folder in the current directory")
    check_cmd = commands.add_parser("check", help="Validate the documentation in docs4context/")
    check_cmd.add_argument("--show-omissions", action="store_true", help="List omitted documents and sections with their reasons")
    refresh = commands.add_parser("refresh-definitions", help="Preview updates to catalog-owned titles and definitions")
    refresh.add_argument("--write", action="store_true", help="Write refreshed titles and definitions to the working tree")
    upgrade_cmd = commands.add_parser("upgrade", help="Preview the changes that bring the documentation to the installed catalog")
    upgrade_cmd.add_argument("--write", action="store_true", help="Apply the upgrade to the working tree")
    example = commands.add_parser("example", help="Read or export packaged examples offline")
    selection = example.add_mutually_exclusive_group(required=True)
    selection.add_argument("path", nargs="?", help="Markdown document path relative to the example docs")
    selection.add_argument("--all", action="store_true", help="Export all example docs")
    example.add_argument("--output", metavar="DIR", help="Empty or new output directory for --all")
    hook = commands.add_parser("hook", help="Manage the local Git pre-commit hook")
    hook.add_argument("action", choices=("enable", "disable", "status"))
    args = parser.parse_args(argv)
    try:
        if args.command == "example":
            if args.all != (args.output is not None):
                example.error("use --all and --output DIR together")
            if args.all:
                print(export_examples(args.output))
            else:
                sys.stdout.write(example_page(args.path))
            return 0
        if args.command == "hook":
            print(local_hook(Path.cwd(), args.action))
            return 0
        if args.command == "init":
            print(initialize(Path.cwd()))
            return 0
        snapshot, root = documentation_snapshot()
        if args.command == "upgrade":
            count = upgrade(snapshot, root, args.write)
            print(f"{count} change(s) {'applied' if args.write else 'pending'}."
                  + ("" if args.write or not count else " Apply them with docs4context upgrade --write."))
            return 0
        if args.command == "refresh-definitions":
            if not snapshot.exists(root / INVENTORY):
                raise ValueError(f"{root / INVENTORY}: missing document inventory.")
            count = refresh_definitions(snapshot, root, args.write)
            print(f"{count} file(s) {'updated' if args.write else 'would change'}.")
            return 0
        return check_documentation(snapshot, root, args.show_omissions)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        print(f"docs4context: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
