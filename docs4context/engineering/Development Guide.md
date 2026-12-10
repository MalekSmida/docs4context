---
definition: Explains how to prepare, run and verify the local development environment.
created: 2026-11-30
updated: 2026-12-10
---

# Development Guide

## Prerequisites

### Definition

Which tools and versions are required for local development?

### Content

| Tool | Version |
| --- | --- |
| Python | 3.10 or later, with `venv` and `pip`. |
| Git | A version providing `rev-parse`, `ls-files --stage`, and `cat-file` for staged checks. |

## Layout

### Definition

Where are the main components of the repository?

### Content

```text
docs4context/             documentation for the kit itself
src/docs4context/
  catalog.json                Document roles and section rules
  example/                    Active fakebnb documentation copied by init
  cli.py                      Commands, flags, and exit codes
  examples.py                 Initialization and example exports
  repository.py               Working-tree and staged reads
  hooks.py                    Optional local Git hook
  validation.py               Markdown parsing and structural checks
tests/test_validation.py        Regression tests using temporary repositories
```

## Setup

### Definition

Which steps prepare a working development environment?

### Content

1. From the checkout root, create a virtual environment with `python3 -m venv .venv`.
2. Activate it with `. .venv/bin/activate` and install the checkout with `python -m pip install -e '.[dev]'`.
3. Run `docs4context --help` with the environment active. Use that same command in the checkout and in consumer repositories. An editable installation picks up changes under `src/docs4context/`.

## Run and verify

### Definition

Which command runs the project locally, and what result confirms it works? For a web application, which local URL should a contributor open and what should appear there?

### Content

For example, to require a new column in the CLI reference's **Inputs** table, edit the named columns in the CLI role and populate the column in the fakebnb example. Update this project's CLI reference too. The validator already reads column names from the catalog. [Catalog](../../src/docs4context/catalog.json) · [fakebnb CLI reference](<../../src/docs4context/example/engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md>) · [Kit CLI reference](<interfaces/Command-Line Interface (CLI) or Module Contract.md>)

Run the suite from the checkout root, then exercise the installed command in a fresh consumer repository.

```sh
docs4context check
python -m unittest discover -s tests -v
consumer=$(mktemp -d)
git init -q "$consumer"
(
  cd "$consumer" || exit 1
  docs4context init && docs4context check
)
```

After initialization, `docs4context check` prints `structurally valid` and exits with status 0.

When adding a source, verify permission for commercial redistribution before incorporating third-party text, adapted outlines or assets. Record the terms and carry any required notice into the shipped documentation. See the [source reuse notes](../../TEMPLATE-SOURCES.md#source-reuse). When changing a template outline, edit its `structure_source` in the catalog. Give the source a descriptive `title` and explain in `note` what it contributed and what Docs4Context chose. The document’s existing `reference` supplies the link. Set `url` when the outline comes from a different source. For kit-authored outlines, use a repository-root-relative path to the worked page or the documentation decision that explains the structure. For a section-specific source, link to its heading. These links must resolve from a checkout without Git history. When a section draws on a distinct source, put its own `structure_source` with a title, URL and note under that heading in the catalog. Regenerate [Where the templates come from](../../TEMPLATE-SOURCES.md) from the repository root.

```sh
python3 scripts/render-template-sources.py > TEMPLATE-SOURCES.md
```

Keep the general license link in the [generated documentation index](../../src/docs4context/example/README.md).

For the column change, remove the new column from the generated CLI table and run `docs4context check` in the consumer again. The diagnostic should name `docs4context/engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md`, the **Inputs** section, and the expected columns.

## Troubleshooting

### Definition

What causes each common symptom, and how can a contributor resolve it?

### Content

| Symptom | Cause | Remedy |
| --- | --- | --- |
| `docs4context` is unavailable after setup | The shell cannot find the environment's console script. | Activate the environment and confirm `python -m pip show docs4context` points to the checkout. |
| A fresh check still accepts the old table | The section permits another content type that the page also satisfies. | Inspect its `any` rule. For the column test, use a table with plain text and no link in the Inputs section. |
| A local wheel contains retired example files | Setuptools reused a stale `build/` directory. | Build releases from a clean checkout. Local builds and installs can regenerate the ignored `build/` staging tree and `src/docs4context.egg-info/` package metadata. |
| Repeating `init` leaves the previous example in place | Reinitialization preserves the consumer's files. | Use a fresh temporary directory when testing changes to the packaged example. |

## Change and review workflow

### Definition

Who proposes, reviews, authorizes and integrates changes, and how do contributors verify completion?

### Content

```mermaid
flowchart LR
    main[Update main] --> worktree[Create a task branch in a linked worktree]
    worktree --> change[Change code, catalog, example and project pages together]
    change --> verify[Run the tests, docs4context check and the diagram check]
    verify --> stage[Stage the task files and read the staged diff]
    stage --> pr[Push and open a pull request against main]
    pr --> review{Maintainer authorizes the merge?}
    review -->|Changes requested| change
    review -->|Yes| merge[Merge, verify main and remove the worktree]
```

External contributors push a task branch to their fork and open a pull request against this project’s `main`. The [contributor guide](../../CONTRIBUTING.md) walks through a first change. Maintainers working in the shared checkout use a linked worktree from an updated `main`. Review and stage the intended files, validate the staged documentation, then open a pull request. The maintainer authorizes merge. Verify the resulting main revision and clean up the worktree after integration. [Repository Git workflow](../../.agents/references/git-workflow.md)
