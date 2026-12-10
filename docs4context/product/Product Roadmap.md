---
definition: Sequences intended product outcomes across time horizons with their owners, delivery status and dependencies.
created: 2026-12-01
updated: 2026-12-10
---

# Product Roadmap

## Objectives and exclusions

### Definition

What is the product trying to achieve in this period, and what is it not doing?

### Content

Make the initial documentation worth reading, then make its structure reviewable as the code changes. The first two outcomes below describe successive changes available on main. The holiday booking case extends the example to cover stale search, contested inventory and dedicated tenant recovery. Docs4Context is the selected public name.

## Timeline

### Definition

Which outcomes fall in each fixed period, in priority order?

### Content

```mermaid
timeline
    title Docs4Context outcomes in priority order
    Shipped on main : Seed one fictional marketplace across functions : Fixed section guidance, explicit omissions and research reports
    First public distribution : Publish Docs4Context on PyPI : Host research and peak booking cases in the packaged example
    Next release : Migration ledger, sub-headings and historical records : One-command upgrade across catalog versions : Outlines aligned with verified sources and diagrams in flow sections
    Under investigation : Document types for growth, product structure and information architecture
```

Periods are releases. The project sets no calendar dates, and work inside a period is listed in priority order.

## Outcomes and delivery status

### Definition

Who owns each outcome, is it shipped, committed or under investigation, and what dependency or evidence could change its status?

### Content

| Outcome | Owner | Delivery status | Dependency |
| --- | --- | --- | --- |
| Seed one fictional marketplace that readers can trace across functions | Kit maintainer | Shipped on main | The [fakebnb inventory](../../src/docs4context/example/inventory.yaml) lists the booking, cancellation and support examples. |
| Review company-wide documentation with fixed section guidance, explicit omissions and research reports | Kit maintainer | Shipped on main | The [catalog](../../src/docs4context/catalog.json) defines the same section and diagram requirements for sample and adopted pages. |
| Publish Docs4Context | Kit maintainer | Release candidate | Verify a clean consumer installation against the [release gates](<release-plans/Release Plan - First public distribution.md>). |
| Show how host research informs a product decision | Kit maintainer | Implemented in the packaged example | The [host-calendar PRD](<../../src/docs4context/example/product/prds/Product Requirements Document (PRD) - Host calendar pilot.md>) traces functional rules and measurable quality requirements to the [worked evaluation](<../../src/docs4context/example/data/experiments/Experiment Report - Host calendar pilot.md>). The marketplace pilot itself is proposed. |
| Trace a peak booking race and the recovery of a dedicated tenant | Kit maintainer | Implemented in the packaged example | Start with the [guest outcome](<../../src/docs4context/example/product/capabilities/Capability Specification - Guest booking.md#examples>), then check the [operator’s evidence](<../../src/docs4context/example/platform/runbooks/Operator Runbook - Peak booking contention.md#success>) and [restore gates](<../../src/docs4context/example/platform/Backup and Recovery Plan.md#recovery>). |

## Dependencies

### Definition

Which cross-team decisions could change the sequence of work?

### Content

The package and CLI use `docs4context`. A consumer runs `docs4context init` to create `docs4context/`. Changes to the booking example need corresponding updates to the contract, transaction sequence and runbook so all three describe the same guest outcomes. [Conditional release gates](<release-plans/Release Plan - First public distribution.md>)

## Ownership and updates

### Definition

Who maintains the roadmap, how often is it updated, and how should it be read?

### Content

The kit maintainer owns this roadmap and updates it in the pull request that changes an outcome’s status, so the page and the code move together. Read “shipped” as available on `main`, “release candidate” as waiting for the release gates, and “under investigation” as work without a commitment.

## User story map

### Definition

Which user activities and tasks make up the product, and which release delivers each?

### Content

| Activity | User task | Release |
| --- | --- | --- |
| Adopt the kit | Initialize documentation from the fakebnb example | 0.1.0 |
| Adopt the kit | Record the documents and sections that do not apply, with a reason | 0.1.0 |
| Write pages | Answer each section’s question under the fixed headings | 0.1.0 |
| Write pages | Organize a long answer with sub-headings and continue after a diagram | Next release |
| Validate | Check the working tree, and the staged snapshot from a pre-commit hook | 0.1.0 |
| Migrate existing documentation | Account for every legacy file until the old tree can be deleted | Next release |
| Upgrade the kit | Bring pages to a newer catalog with one command | Next release |
