---
definition: Records user-visible changes and compatibility across versions.
created: 2026-11-30
updated: 2026-12-01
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
- Review omitted documents and sections with `check --show-omissions`. Retrieve a worked document with `example PATH` or export the collection with `example --all --output DIR`.

## Breaking changes

### Definition

Which changes require existing consumers to adapt?

### Content

- This is the initial format 1 contract. [Editing procedure](../README.md#how-to-edit-the-documentation)

## Supported versions

### Definition

Which versions receive support?

### Content

| Version | Support |
| --- | --- |
| [Current release line](../../pyproject.toml) | Install the CLI and enable its optional local hook. |
