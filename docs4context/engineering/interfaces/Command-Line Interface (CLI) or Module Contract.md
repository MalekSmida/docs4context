---
definition: Specifies public commands or module entry points, inputs, outputs, and errors.
created: 2026-11-30
updated: 2026-12-10
---

# Command-Line Interface (CLI) or Module Contract

## Entry points

### Definition

Which entry points can callers use, and what does each do?

### Content

The installed `docs4context` command operates in the caller’s working directory.

| Entry point | Purpose |
| --- | --- |
| `docs4context init` | Create a worked documentation set in the consumer repository. |
| `docs4context hook enable/disable/status` | Install, remove or inspect the local pre-commit hook in a Git working tree. Status prints the path and ownership. |
| `docs4context upgrade [--write]` | Preview the changes that bring documentation written for an earlier catalog to the installed one: files each skipped catalog version adds, pages it moves together with the links, inventory entries and ledger destinations that name them, section headings it renames together with the inventory omissions and link anchors that name them, the refresh below, and the catalog version recorded in the inventory. Pass `--write` to apply them in the working tree. |
| `docs4context refresh-definitions [--write]` | Print a unified diff of catalog-owned text: level-one titles, front-matter definitions, the questions under existing catalog headings, inventory definitions, and the managed README and agent pointers. Pass `--write` to apply it in the working tree. Each section needs its Definition and Content headings before refreshing. |
| `docs4context check [--show-omissions]` | Validate the documentation and its references. On success, the optional report lists omitted documents and sections of existing pages with their reasons. |
| `docs4context example PATH` | Print the packaged Markdown page at the given collection-relative path. |
| `docs4context example --all --output DIR` | Export the complete worked documentation and its supporting files to a new or empty directory relative to the caller, or to an absolute path. |

## Inputs

### Definition

What inputs are accepted, with which types, defaults and constraints?

### Content

| Input | Type | Default | Constraint |
| --- | --- | --- | --- |
| Current working directory | Directory | Caller’s location | Parent of the documentation folder for initialization, checks and definition refreshes. |

The checker also reads `inventory.yaml` inside `docs4context/`. Both modes check the inventory against the same snapshot as the documentation. [Configuration and applicability](<../Configuration Reference.md>)

Example commands read the installed collection. Run `init`, `check` and `refresh-definitions` from the parent of `docs4context/`, including when that parent is a Git subdirectory.

## Outputs and effects

### Definition

What values are returned, and what side effects can callers observe?

### Content

| Output | Effect |
| --- | --- |
| Initialization summary on stdout | Prints the path to the new documentation index. The index includes editing instructions. The optional `AGENTS.md` and `CLAUDE.md` pointers beside it link to those instructions. |
| Already-initialized message on stdout | Returns success with existing edits and deletions preserved. Run `check` to detect a missing file. |
| Validation summary on stdout | Reports the root and document counts by state or applicability. When a migration ledger exists, a further line counts its entries by disposition and the recorded sources that can now be deleted. Checking reads files without modifying them. |
| Diagnostics on stderr | Identify an inventory error, a conflicting destination, or a documentation error. |

## Usage

### Definition

What does a representative invocation look like, and what result should it produce?

### Content

From a fresh consumer Git repository, select a documentation directory and validate both views of it.

```sh
docs4context init
docs4context check
git add docs4context/
docs4context hook enable
```

Commit the staged documentation to exercise the local hook. It checks the Git index before every commit. [Hook setup](<../../customer-success/User Guide.md#administration>)

After installing a newer kit, review `docs4context upgrade`, apply with `--write`, then validate and stage the diff. The refresh preserves dates, answers, states and omission reasons, and rewrites only the definition scalars in the inventory.

## Errors and compatibility

### Definition

Which errors and exit behaviors can callers observe, and what compatibility can they expect?

### Content

| Condition | Result |
| --- | --- |
| Command succeeds | Exit 0. A successful check means the snapshot satisfies the structural rules. |
| First initialization finds conflicting destinations | Exit 1. The command lists conflicts before writing. Choose another parent directory or resolve the listed paths. |
| The inventory is missing or malformed | Exit 1. Verify the working directory and restore the document inventory. For first adoption, run `init`. |
| A page is missing or a section fails a rule | Exit 1. Repair the listed file or section. For a staged check, stage the correction and rerun. |
| Hook installation or removal encounters a custom hooks path, symlink or foreign hook | Exit 1. Inspect the existing hook with its owner. |
| Example path is unknown or export destination is occupied | Exit 1. Supply a packaged Markdown path or choose an empty output directory. |
| Command or flag is unknown | Exit 2 with usage information. Run `docs4context --help` or the subcommand's `--help`. |
