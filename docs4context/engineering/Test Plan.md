---
definition: Documents critical behaviors, risk coverage and how to run checks.
created: 2026-11-30
updated: 2026-12-10
---

# Test Plan

## Critical behaviors

### Definition

Which behaviors create material risk if they fail?

### Content

| Behavior | Risk |
| --- | --- |
| First initialization checks all destinations before writing. Reinitialization preserves edits. | Adoption could overwrite a team's documents or leave a partial scaffold. |
| Each section satisfies its own rule. Local links resolve in the selected snapshot. | An unrelated diagram or a broken contract could give a reviewer false confidence. |
| Staged validation reads the full index, including referenced files outside the documentation. | An unstaged repair or a file deleted from the index could hide a broken commit. |

## Coverage

### Definition

Which reproducible check covers each material risk, what result is expected, where is the evidence, and who owns it?

### Content

| Risk | Test | Owner | Evidence |
| --- | --- | --- | --- |
| Local hook management disrupts team tooling | Repeat enable and disable, edit the hook, and try a custom hook directory and a symlink. | CLI maintainer | [Repository command tests](../../tests/test_repository_commands.py) |
| Published template attributions drift from the catalog | Render the source guide offline, compare it with the committed page, and resolve its local file and heading links. | Catalog maintainer | [Source guide regression test](../../tests/test_template_sources.py) |
| Edited managed instructions pass a commit check | Change the README or agent pointer without breaking its links. Stage the change and repair the working copy. Only the staged check should report the edit. | CLI maintainer | [Snapshot regressions](../../tests/test_validation.py) |
| Deleting the agent pointer breaks the documentation | Remove only the pointer from a fresh scaffold. Both checks pass. Add a dangling link to it or stage a pointer with a broken link and verify the appropriate snapshot fails. | CLI maintainer | [Regression suite](../../tests/test_validation.py) |
| An agent runs a different validator from the generator | Initialize from a GitHub distribution and an indexed package. Verify the generated check command selects the resolved commit or package version. | CLI maintainer | [Regression suite](../../tests/test_validation.py) |
| Damage to existing files | Initialize against two conflicting destinations, retry after resolving them, edit a page, and initialize again. On POSIX, also try a symlinked destination. | Repository initializer | [Regression suite](../../tests/test_validation.py) |
| Worked booking schema permits contradictory outcomes | Execute the SQL from a freshly initialized Database Design page in SQLite. Overlapping nights, a duplicate checkout key, a held result without a booking, a conflicting calendar revision and a wrong refund amount must all fail. | Example maintainer | [Database constraints](<../../src/docs4context/example/data/Database Design.md#integrity>) · [Regression suite](../../tests/test_validation.py) |
| A migration retires a legacy file whose detail was never carried over | Record four sources with each disposition. Omit an entry, link an archive to a branch, delete a source a page still links to, and add an unstaged source. The check names each problem and the staged snapshot ignores the unstaged file. | Migration validator | [Migration regressions](../../tests/test_migration.py) |
| An upgrade across catalog versions repeats or skips a change | Remove the recorded version, the pointer and a family title from a fresh scaffold. Restore three old section headings, a link to an old anchor, an omission recorded under an old heading, two pages at their old paths and a section that left the catalog. Check reports only the upgrade instruction, from the library and from the command. Upgrade restores every file byte for byte, apart from the placeholder subject of a page whose type became a family, and renames the omission, keeping its reason. Check names the page that now owns the removed section. Delete the pointer and upgrade again. The pointer stays deleted and nothing changes. | CLI maintainer | [Regression suite](../../tests/test_validation.py) |
| A catalog upgrade leaves titles, definitions or the inventory stale | Change a family title, a folded front-matter definition and an inventory definition that carries a comment. Refresh and expect the page restored and only the inventory scalar changed. | CLI maintainer | [Regression suite](../../tests/test_validation.py) |
| A refresh could overwrite authored content | Preview and apply a catalog question update, compare the answer bytes and line endings, then refresh again and expect zero changes. | CLI maintainer | [Regression suite](../../tests/test_validation.py) |
| A section passes with the wrong evidence | Leave only the definition in a prose section, move a diagram to another heading, substitute isolated nodes for a package dependency, omit the actor boundary or positioning axes, change a required column, or point an API contract at a README. | Document validator | [Regression suite](../../tests/test_validation.py) |
| An omission goes unnoticed | Check controlled definitions, duplicate entries, restored subjects, and scope within a family. | Catalog and inventory validator | [Regression suite](../../tests/test_validation.py) |
| The commit and working copy disagree | Stage an invalid external contract, repair it only on disk, and compare both checks. Also stage a deletion and compare both snapshots. | Repository snapshot reader | [Regression suite](../../tests/test_validation.py) |

## Data and environments

### Definition

Which environments and data are used for verification?

### Content

The suite creates a temporary directory per test, initializes it from the packaged fakebnb example, and changes individual files to exercise each rule. The staged cases create a real Git index in that directory. The symlink case runs on POSIX. [Test suite](../../tests/test_validation.py) · [Packaged example](../../src/docs4context/example/README.md)

## Running checks

### Definition

How are checks run, and how should their results be interpreted?

### Content

The editable installation runs the validator against the [project documentation](../README.md). With the [development dependencies](<Development Guide.md#setup>) installed, run these checks from the checkout root.

```sh
docs4context check
python -m unittest discover -s tests -v
python scripts/check-diagrams.py
```

Run these checks locally before opening a pull request. The [Verify package check](../../.github/workflows/ci.yml) runs on pull requests and pushes to main. It validates the checkout, renders diagrams and runs the suite against the installed wheel on Python 3.10. For a release candidate, build and verify both distributions, then run the suite with the installed wheel. [Release and Rollback](<../platform/Release and Rollback.md#release-and-verification>)

For a change to CLI behavior, also run the [consumer smoke check](<Development Guide.md#run-and-verify>). Test from a repository root and a nested directory. Run `docs4context init` in each parent and verify that each contains only its own `docs4context/` scaffold. Exercise the [installed hook](<../customer-success/User Guide.md#administration>) in a disposable Git repository.

For a release, run the installed CLI in a clean environment on each Python version and operating system claimed for that release. Record the versions and outcomes. The export regression compares installed examples against the source checkout, including the exact file inventory and bytes. Before initialization, read one packaged page and export the collection, including its supporting artifacts. Retry against an occupied destination and confirm its contents are preserved. After editing a page in an initialized documentation, the same example path must still return the packaged page.

The fresh example has only section omissions. Verify that `docs4context check --show-omissions` prints the parent page, heading and current reason. In the project documentation, also verify document and empty-family entries.

Enable the local hook with `docs4context hook enable` from the documentation parent. Verify `status` and `disable` from the same directory after the commit checks.

1. Stage a broken product specification, then repair it only in the working tree. A real commit must fail and name the staged page. Stage the repaired page with a valid edit and confirm the commit succeeds.
2. Run `git rm --cached -- "<root>/product/Current Product Specification.md"`, substituting the initialized root. The working-tree check must pass with the file still on disk. A real commit must fail and name the missing document. Stage the page again and verify a real commit succeeds.

## Coverage gaps

### Definition

Which important behaviors still lack coverage?

### Content

- The suite exercises the installed CLI and a real Git commit. Release verification repeats these checks against the wheel built from the unpacked source archive.
- The suite checks recognized diagram structures. The termaid check verifies that each example produces terminal output. Its renderer accepts some malformed syntax and supports a subset of Mermaid diagram types. Before claiming preview compatibility with GitHub or Zed, inspect the example in each viewer named in the claim.

## Operational Acceptance Testing (OAT)

### Definition

What triggers operational acceptance testing, where does it run, what counts as a pass, who verifies it, and what evidence is retained?

### Content

| Trigger | Environment | Pass condition | Verifier | Evidence |
| --- | --- | --- | --- | --- |
| Release candidate package | Disposable Git checkout with an installed wheel | The [installed-hook checks](#running-checks) pass with top-level and nested documentation. | Release maintainer | Record the package revision and terminal outcomes from the [consumer smoke check](<Development Guide.md#run-and-verify>). |
