---
definition: Guides users and administrators through common tasks and troubleshooting.
created: 2026-11-30
updated: 2026-12-10
---

# User Guide

## Getting started

### Definition

How can a new user reach their first observable result?

### Content

1. From the project directory, initialize using the released package on [PyPI](https://pypi.org/project/docs4context/). For development, use the [editable setup](<../engineering/Development Guide.md#setup>).

   ```sh
   uvx docs4context init
   ```

2. Open `docs4context/README.md` and run its version-pinned check from the same directory.
3. Use the inventory to pick the first page to adopt. For repeated CLI use or a commit hook, install that version persistently with `uv tool install "docs4context==<version>"`.

Point your coding agent to **How to edit the documentation** in the generated README and have it run the validation command there. For GitHub sources it records the full commit and uses the transport you selected. For an installation from a package index it records the installed version. Local source and wheel-file installations keep the ordinary CLI command.

While editing, run `docs4context check` to check saved files. Enable the optional local Git hook to validate what you stage on each commit. Catalog pages belong at their prescribed locations. They may link to regular files anywhere in the same repository. Web URLs and heading anchors are outside the local file-existence check.

After installing the matching version persistently, enable automatic checking in one clone with `docs4context hook enable` from the directory containing `docs4context/`. If your team already manages its hooks, use the [hook setup](#administration).

Initialization writes only inside `docs4context/`. A repeat run preserves existing documentation. If a populated destination lacks a valid inventory, initialization reports the problem and preserves its contents. Commit the `docs4context/` folder.

If the repository already has documentation, inventory the legacy material and match each section to a documentation page and accountable owner. Preserve original dates, evidence and open decisions. Check inbound links, scripts and agent instructions before retiring any source. Keep the original instructions available until their owners have verified the new pages and updated the tools that read them.

To prove that nothing is lost, record the legacy directories in an optional `docs4context/migration.yaml`. Once the ledger exists, `docs4context check` requires an entry for every file under each listed directory and reports progress after the document counts. Paths are relative to the directory containing `docs4context/`.

```yaml
format: 1
sources:
  - docs
entries:
  - source: docs/operations/restore.md
    disposition: pending
  - source: docs/setup.md
    disposition: moved
    destinations:
      - engineering/Development Guide.md
  - source: docs/audits/2025-pricing.md
    disposition: archived
    location: https://github.com/example/archive/blob/0123456789abcdef0123456789abcdef01234567/2025-pricing.md
    reason: Dated exhibit kept with the audit archive.
  - source: docs/notes.md
    disposition: dropped
    reason: Empty file.
```

| Disposition | Meaning | Required fields |
| --- | --- | --- |
| `pending` | Not yet migrated. | None |
| `moved` | Every detail a reader needs now lives in the listed pages. | `destinations`, each an existing catalog page |
| `archived` | The file is kept unchanged outside the documentation. | `location` as a web URL, and `reason`. A GitHub or GitLab file link names a full commit. |
| `dropped` | The content is intentionally discarded. | `reason` |

Delete a source once its entry is no longer pending, and keep the entry as the record. A deleted file can still be named in a sentence. A link to it fails the check like any other missing file, so carry the content a page needs into the page before deleting its source. The migration is complete when no entry is pending and the source directories are empty.

For documentation at the repository root, add the following pointers to the existing root files as appropriate.

- In the repository README: `[Project docs](docs4context/README.md)`
- In the repository AGENTS.md: `Follow the [documentation editing procedure](docs4context/README.md#how-to-edit-the-documentation) when editing documentation.`

For a nested `docs4context/` folder, prefix both links with its parent path.

The [example docs](../../src/docs4context/example/README.md) group documents by the team responsible for them. Follow one initiative through its [research report](<../../src/docs4context/example/design/research-reports/User Experience (UX) Research Report - Refund visibility.md>), [PRD](<../../src/docs4context/example/product/prds/Product Requirements Document (PRD) - Refund visibility.md>), [architecture](<../../src/docs4context/example/engineering/architecture/System Architecture Document (SAD).md>) and [refund runbook](<../../src/docs4context/example/platform/runbooks/Operator Runbook - Refund submission.md>).

For a second example, follow two guests who see the same available night through the [booking race](<../../src/docs4context/example/engineering/architecture/Runtime Interactions.md#sequence-diagram>), the [operator’s recovery checks](<../../src/docs4context/example/platform/runbooks/Operator Runbook - Peak booking contention.md>), and the [dedicated tenant’s deletion record](<../../src/docs4context/example/data/Data Lifecycle.md#copies-and-exceptions>).

## Common tasks

### Definition

How do users complete recurring tasks?

### Content

1. Adapt a worked page to your project and update its state in the inventory.
2. Run `docs4context check`, then stage the edited files together.

[Where the templates come from](../../TEMPLATE-SOURCES.md) explains which outlines Docs4Context designed, which it adapted, and where individual sections draw on a different source.

The [catalog](../../src/docs4context/catalog.json) supplies each document’s full definition, generic title, section headings and expected content types. Front matter contains one full-document definition plus `created` and `updated` calendar dates in `YYYY-MM-DD` form. Fresh initialization sets both dates to the day the consumer pages are created. Preserve `created` and revise `updated` when editing a page. Each catalog H2 has two visible subsections. `### Definition` gives the catalog question. Under `### Content`, answer it with project evidence in the required format. The checker verifies the definition and the answer independently. Level-three headings are reserved for that pair. Organize a long answer with `####` or deeper headings under Content. This excerpt from a capability specification shows the format.

```markdown
---
definition: Defines the actors, rules, and observable outcomes of a product capability.
created: 2026-11-28
updated: 2026-11-30
---

# Capability Specification - Host cancellation

## Business rules

### Definition

What outcome follows from each business condition?

### Content

| Condition | Outcome |
| --- | --- |
| The host cancels a paid stay before check-in | Block the host payout and refund the original guest charge. |
```

Use the full professional name and its established abbreviation in both the H1 and filename, for example `System Architecture Document (SAD).md`. A repeatable filename adds a subject after a spaced hyphen, as in `Product Requirements Document (PRD) - Refund visibility.md`. Its H1 repeats that subject, `Product Requirements Document (PRD) - Refund visibility`, so a reader or search result can tell one instance from another. Titles without an established abbreviation use the full name. The documentation index uses `README.md`. Optional `AGENTS.md` and `CLAUDE.md` files beside it point coding agents to the editing procedure. You can delete either pointer on its own.

Use the section’s own terminology in H2s, for example `Recovery time objective (RTO) and recovery point objective (RPO)`. Short headings like `Scope` are complete on their own. Quote paths in shell commands and wrap Markdown link destinations containing spaces in angle brackets.

```markdown
[System Architecture Document (SAD)](<engineering/architecture/System Architecture Document (SAD).md>)
```

Every catalog page, including the index and each concrete family instance, gets one record in `applicable.files`. Copy the catalog definition and choose `example`, `current` or `historical`. Use `historical` for a dated record, such as a past audit or postmortem, that is kept as written and no longer describes current behavior. Sections on an applicable page share its state. This excerpt shows a configuration page with one omitted optional heading.

```yaml
format: 1
catalog: 2
applicable:
  files:
    - path: engineering/Configuration Reference.md
      definition: Documents settings and how to apply and verify them.
      state: current
not_applicable:
  files: []
  sections:
    - path: engineering/Configuration Reference.md
      section: Feature flags
      definition: Which flags enable or disable behavior at runtime?
      reason: The CLI has configuration settings but exposes no runtime flags.
```

Docs4Context maintains the README and the optional AGENTS.md and CLAUDE.md pointers inside the documentation directory. The README links to the document inventory. The repository-root README and AGENTS.md remain team-owned. When adopting a page, change its state to `current` in the inventory.

Use `not_applicable.files` for an omitted eligible document or an entire empty family, using its exact catalog path or pattern. A file omission covers its headings. Use `not_applicable.sections` for each omitted optional heading of a present page. Each omission carries its catalog definition and a project-specific reason. When restoring a page, remove the omission, add the concrete file to `applicable.files`. The root index is mandatory. [Complete kit inventory](../inventory.yaml)

When the project’s scope changes, run `docs4context check --show-omissions` to review omitted documents, document families and sections of existing pages with their recorded reasons.

To see a worked answer, run `docs4context example "engineering/Test Plan.md"`. To copy the full example collection and its supporting files, run `docs4context example --all --output ./example-reference` with a new or empty directory outside your documentation. Both commands read the examples shipped with the installed package and work offline, including before initialization.

The [Market Research Report](<../../src/docs4context/example/marketing/market-research/Market Research Report - Independent host demand.md>) shows how to qualify a demand estimate. The [Competitive Analysis Report](<../../src/docs4context/example/marketing/competitive-analysis/Competitive Analysis Report - Short-stay booking alternatives.md>) links each comparison and positioning-map coordinate to a dated offer.

Use Mermaid or linked local `.mmd` files for diagrams. The catalog asks for a diagram wherever an answer is a flow, a state change, a structure or a schedule. Put the detail in the diagram: name the actors, label the arrows and show each decision condition. Then continue below it with the text, lists or tables that explain it. Under **Entity–relationship diagram (ERD) or document schema**, a relational model uses an ER diagram with a relationship. A document or key store can use a fenced JSON object schema with named properties. An API contract can be inline OpenAPI or a link to a supported contract. Local references must resolve within the selected repository snapshot.

A passing check verifies document definitions, titles, section structure, content types, visible states and local file references. Reviewers assess the accuracy of claims and whether the same case agrees across pages. Try explaining [the guest’s €594 refund](<../../src/docs4context/example/customer-success/User Guide.md>) and tracing it through [settlement and reconciliation](<../../src/docs4context/example/platform/runbooks/Operator Runbook - Booking reconciliation.md>).

The inventory records the catalog version the documentation follows in its `catalog` field. After installing a newer kit, `docs4context check` reports the difference. Run `docs4context upgrade` to preview the changes and `docs4context upgrade --write` to apply them. Each catalog version carries its own ordered changes, such as a new managed file, a page that moves to another path or a renamed section heading, so an upgrade across several releases is still one command. A move also rewrites the links to and from the page, its inventory entries and its destinations in the migration ledger. A rename also updates the section omissions in the inventory and the links that point at the old heading’s anchor. When a single page becomes one page per subject, the upgrade names it `Main` and asks you to rename the file to the subject it covers. A section that left the catalog stays in the page, and `docs4context check` names the page that now owns its content. The upgrade then refreshes the catalog-owned titles and definitions and records the new version. It leaves answers, dates, states and reasons as written. When the new catalog adds a section or asks an existing one for a diagram, `docs4context check` names each page and section for an author to complete.

After upgrading to a larger catalog, run `docs4context check` against the existing documentation. For each newly reported role, adapt its worked example and add it to the inventory, or record the reason it is inapplicable. Add each new section under its owning page or record an allowed section omission. Re-running `init` preserves the existing documentation.

`docs4context upgrade` includes this refresh. To run it alone, use `docs4context refresh-definitions` to preview updates to the text the catalog owns: each page’s level-one title, its front-matter definition, the question under every Definition heading, the definitions repeated in `inventory.yaml`, and the managed README and agent pointers. Apply the diff with `docs4context refresh-definitions --write`. The refresh leaves answers, dates, states and omission reasons as written. Once the check passes, stage your changes together.

Both checks inspect every directory under the documentation root, including hidden paths. The root also permits the optional agent pointers, a standalone `LICENSE` and the optional `migration.yaml` ledger. Every other file must be a catalog page, the inventory, or a directly linked artifact in a [supported evidence format](../../src/docs4context/catalog.json). Keep independently authored documents elsewhere in the repository and link them from the owning page.

## Administration

### Definition

How do authorized users perform administrative tasks?

### Content

1. Run `docs4context init` in the directory that should contain the documentation.
2. Commit `docs4context/` so every clone receives the documentation.

For an individual clone, enable the optional hook from the directory containing `docs4context/`. For example, if the folder is `services/api/docs4context/`, run these commands in `services/api/`.

```sh
docs4context hook enable
docs4context hook status
```

Git checks the staged documentation before each commit, including code-only commits. The hook remembers this parent directory and uses the Python installation that enabled it. A fix saved only on disk cannot hide a broken staged page. To check files on disk or in CI, run `docs4context check`.

A local hook protects one clone. To protect the shared branch, run the same check in continuous integration with the version recorded in your generated README. This GitHub Actions job fails a pull request whose documentation does not validate.

```yaml
name: Documentation
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  docs4context:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: astral-sh/setup-uv@v5
      - run: uvx docs4context@<version> check
```

One local hook covers one documentation set per Git hooks directory. Run `docs4context hook disable` from the same parent and environment to remove it before switching documentation directories or moving the installation. Linked worktrees share Git's default hooks directory. The kit respects existing hooks and a custom `core.hooksPath`.

Release maintainers set the Python package version in the `[project]` table of [pyproject.toml](../../pyproject.toml). The integer `format` in `inventory.yaml` identifies the inventory schema and can span multiple package releases. After publication, use the package version recorded in your generated README to select the matching CLI.

## Troubleshooting

### Definition

What can a user do about each symptom they see?

### Content

| Symptom | Remedy |
| --- | --- |
| Diagnostic names a stale omission | Remove the entry if the restored subject applies. |
| A valid local edit still fails before commit | Stage the repaired file and its references. |
| Diagnostic says the documentation follows an earlier catalog | Run `docs4context upgrade`, review the preview, then run `docs4context upgrade --write`. |
| Diagnostic says the kit manages the README or a pointer | Run `docs4context upgrade --write` with the installed version. |

## Support

### Definition

Where can users get support, and which service commitments apply?

### Content

Report a reproducible bug through [GitHub Issues](https://github.com/MalekSmida/docs4context/issues) with a redacted diagnostic. Compare the working tree with the staged files if a commit fails. For suspected vulnerabilities follow [security reporting](../../SECURITY.md).

[CLI error reference](<../engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md#errors-and-compatibility>) · [Getting started](#getting-started)
