---
definition: Records user-visible changes and compatibility across versions.
created: 2026-11-30
updated: 2026-12-10
---

# Release Notes

## Releases

### Definition

Which revisions have been released, and where is the release record?

### Content

- The initial CLI, catalog and fakebnb examples are awaiting release. The candidate version is declared in [pyproject.toml](../../pyproject.toml).

## User-visible changes

### Definition

Which changes can consumers observe?

### Content

- Initialize documentation grouped by owner covering Executive, Product, Marketing, Design, Engineering, Platform, Data, Security, Legal and Support.
- Validate the full root inventory and the fixed definition and answer under every catalog H2. Preview and apply definition updates with `refresh-definitions`.
- Manage local commit checks with `docs4context hook enable`, `disable` and `status`.
- Unreleased: organize a long answer with level-four or deeper headings under Content.
- Unreleased: mark a dated record as `historical` in the inventory.
- Unreleased: account for legacy documentation with an optional `migration.yaml` ledger. `check` requires a disposition for every legacy file, rejects page links to sources that are no longer pending, and reports progress.
- Unreleased: `refresh-definitions` also restores level-one titles, front-matter definitions, inventory definitions, the managed README and the agent pointers.
- Unreleased: initialization adds a `CLAUDE.md` pointer beside `AGENTS.md`, and the User Guide includes a continuous integration job.
- Review omitted documents and sections with `check --show-omissions`. Retrieve a worked document with `example PATH` or export the collection with `example --all --output DIR`.

## Breaking changes

### Definition

Which changes require existing consumers to adapt?

### Content

- Unreleased: the level-one title of a family page includes its subject, for example `Operator Runbook - Refund submission`. Run `docs4context refresh-definitions --write` to update existing pages.
- Unreleased: the managed README gains a sentence about deeper headings and names both pointers. The same command restores it.
- This is the initial format 1 contract. [Editing procedure](../README.md#how-to-edit-the-documentation)

## Supported versions

### Definition

Which versions receive support?

### Content

| Version | Support |
| --- | --- |
| [Current release line](../../pyproject.toml) | Install the CLI and enable its optional local hook. |
