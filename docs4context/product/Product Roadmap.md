---
definition: Documents product roadmap for product sequencing investments across horizons.
created: 2026-12-01
updated: 2026-12-01
---

# Product Roadmap

## Themes

### Definition

Which outcomes drive the current roadmap?

### Content

Make the initial documentation worth reading, then make its structure reviewable as the code changes. The first two outcomes below describe successive changes available on main. The holiday booking case extends the example to cover stale search, contested inventory and dedicated tenant recovery. Docs4Context is the selected public name.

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
| Trace a peak booking race and the recovery of a dedicated tenant | Kit maintainer | Implemented in the packaged example | Start with the [guest outcome](<../../src/docs4context/example/product/capabilities/Capability Specification - Guest booking.md#examples>), then check the [operator’s evidence](<../../src/docs4context/example/platform/runbooks/Operator Runbook - Peak booking contention.md#success>) and [restore gates](<../../src/docs4context/example/platform/Backup and Recovery Plan.md#restore-and-failover>). |

## Dependencies

### Definition

Which cross-team decisions could change the sequence of work?

### Content

The package and CLI use `docs4context`. A consumer runs `docs4context init` to create `docs4context/`. Changes to the booking example need corresponding updates to the contract, transaction sequence and runbook so all three describe the same guest outcomes. [Conditional release gates](<release-plans/Release Plan - First public distribution.md>)
