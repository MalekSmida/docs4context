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

- 0.1.0, released on 1 December 2026: the initial CLI, catalog and fakebnb examples. [Release record](https://github.com/MalekSmida/docs4context/releases/tag/v0.1.0)
- 0.2.0, released on 10 December 2026 from commit f02d2aa: catalog version 2, the migration ledger and the `upgrade` command. [Release record](https://github.com/MalekSmida/docs4context/releases/tag/v0.2.0) · [PyPI](https://pypi.org/project/docs4context/0.2.0/)
- Before publication, the 0.2.0 wheel was exercised on Linux with Python 3.14.4 in a clean environment: initialization at a repository root and in a nested directory, example export, real commits through the installed hook, and an upgrade of documentation created by 0.1.0. The verification workflow ran the suite against the installed wheel on Python 3.10.

## User-visible changes

### Definition

Which changes can consumers observe?

### Content

- Initialize documentation grouped by owner covering Executive, Product, Marketing, Operations, Design, Engineering, Platform, Data, Security, Legal and Support.
- Validate the full root inventory and the fixed definition and answer under every catalog H2. Preview and apply definition updates with `refresh-definitions`.
- Manage local commit checks with `docs4context hook enable`, `disable` and `status`.
- 0.2.0: organize a long answer with level-four or deeper headings under Content.
- 0.2.0: mark a dated record as `historical` in the inventory.
- 0.2.0: account for legacy documentation with an optional `migration.yaml` ledger. `check` requires a disposition for every legacy file and reports progress.
- 0.2.0: `docs4context upgrade` brings documentation written for an earlier catalog to the installed one. It applies each skipped catalog version’s changes in order, refreshes catalog-owned text and records the version in the inventory.
- 0.2.0: `refresh-definitions` also restores level-one titles, front-matter definitions, inventory definitions, the managed README and the agent pointers.
- 0.2.0: nine outlines follow the section list of a verified source: Request for Comments (Rust RFC template), Backup and Recovery Plan (NIST SP 800-34), Incident Response Plan (NIST SP 800-53, control IR-8), Accessibility Audit (W3C evaluation report template), Privacy Notice (UK GDPR Article 13), Terms of Service (Common Paper and consumer contract information rules), Data Dictionary (USGS), Quality Attributes and Risks (arc42) and Product Roadmap (GOV.UK Service Manual). The roadmap gains an optional user story map.
- 0.2.0: six document types join the catalog: How-to Guide (The Good Docs Project template), Funnel and Growth Model (acquisition, activation, retention, referral and revenue stages, with the results measured in each period and a trend chart), Product Breakdown Structure (PBS) with a feature matrix, Information Architecture, Consent Record (EDPB Guidelines 05/2020) and Budget. An existing project adopts each one or records why it does not apply.
- 0.2.0: the Decision Log, Standard Operating Procedure, Audit Report and Progress Report apply to any team and live under `operations/`. The Audit Report follows the report contents listed in the GAO Government Auditing Standards.
- 0.2.0: API Specification, Dashboard Specification, Customer Journey Map and Data Processing Agreement are families with one page per subject.
- 0.2.0: each metric is defined once. The Metrics Dictionary records the formula and window, the Service Level Objectives page records reliability targets, and the funnel page says why each metric matters.
- 0.2.0: a section whose answer is a flow, a structure or a schedule asks for a Mermaid diagram, followed by the text, list or table that explains it.
- 0.2.0: the research-report empathy map is an optional section.
- 0.2.0: 34 catalog references point to sources verified on 10 December 2026, replacing general links such as a handbook home page.
- 0.2.0: initialization adds a `CLAUDE.md` pointer beside `AGENTS.md`, and the User Guide includes a continuous integration job.
- Review omitted documents and sections with `check --show-omissions`. Retrieve a worked document with `example PATH` or export the collection with `example --all --output DIR`.

## Breaking changes

### Definition

Which changes require existing consumers to adapt?

### Content

- 0.2.0: after installing it, run `docs4context upgrade --write`, then `docs4context check` to list what each page must add.
- 0.2.0: the level-one title of a family page includes its subject, for example `Operator Runbook - Refund submission`. The upgrade updates existing pages.
- 0.2.0: 24 document definitions and their applicability conditions are rewritten to say what the document records and when it applies. The same command updates front matter and the inventory.
- 0.2.0: the managed README gains sentences about deeper headings and diagrams, and names both pointers. The same command restores it.
- 0.2.0: `docs4context upgrade --write` renames 23 section headings in the nine realigned outlines, with the inventory omissions and link anchors that name them. `check` then lists the sections each of those pages must add, and the tables that gain a column: data objects in the Data Dictionary and results in the Accessibility Audit. The Privacy Notice purposes become a table.
- 0.2.0: the upgrade moves eight document types to new paths and rewrites the links, inventory entries and ledger destinations that name them. A single page whose type became a family is named `Main`; rename the file to the subject it covers.
- 0.2.0: the Event Tracking Plan loses its Metrics section and the Service Catalog its Objectives section. `check` asks you to move their content to the Metrics Dictionary and the Service Level Objectives page. The Metrics Dictionary table has the columns Metric, Grain, Formula, Window and Owner.
- 0.2.0: twelve sections require a diagram that was absent or optional before: capability normal behavior, UX navigation, the domain model class diagram, event data lineage, integration dependencies, observability signal flow, the incident response lifecycle, incident response plan containment, vulnerability intake, marketing plan activities, backup activation and the roadmap timeline.
- 0.2.0: the inventory records a `catalog` version. `check` stops with the upgrade instruction when it differs from the installed kit.
- This is the initial format 1 contract. [Editing procedure](../README.md#how-to-edit-the-documentation)

## Supported versions

### Definition

Which versions receive support?

### Content

| Version | Support |
| --- | --- |
| [Current release line](../../pyproject.toml) | Install the CLI and enable its optional local hook. |
