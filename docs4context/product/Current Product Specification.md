---
definition: Describes the shipped product, its users, boundaries and measurable capabilities.
created: 2026-11-30
updated: 2026-12-01
---

# Current Product Specification

## Purpose

### Definition

What problem does the shipped product solve?

### Content

A maintainer can give a team a worked example of how to document its product and software, then check that contributions follow the same structure. Readers can trace a feature across strategy, research, product behavior, delivery and operations. The team replaces the fictional fakebnb content with facts about its own system.

For example, a support agent in the fictional fakebnb marketplace can trace a refund from its cancellation policy to the payment records in the [booking reconciliation runbook](<../../src/docs4context/example/platform/runbooks/Operator Runbook - Booking reconciliation.md>).

## Users and needs

### Definition

Who uses the product, and what do they need?

### Content

| Actor | Need |
| --- | --- |
| Repository maintainer | Add a documentation set to an existing project while preserving files the team already owns. |
| Documentation author | Know what each section needs and where to correct a failed check. |
| Reviewer | Check the exact documentation and referenced files included in a proposed commit. |
| Company documentation reader | Find an answer through the README and check the page’s adoption state in the linked inventory. |

## Scope

### Definition

Which outcomes are in scope, and which are excluded?

### Content

| Included | Excluded |
| --- | --- |
| Seed Markdown pages, diagrams, and local contract examples. | Inferring a product description from the consumer's source code. |
| Reject unrecognized files anywhere under the documentation root and check catalog roles, section contents, references, and applicability reasons offline. | Verifying claims against production or fetching external references. |

## Current capabilities

### Definition

Which capabilities are available, and where is each one specified?

### Content

| Capability | Outcome | Specification |
| --- | --- | --- |
| Initialize a documentation set | The maintainer gets a populated documentation folder, or a list of conflicting destinations. | [CLI outputs](<../engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md#outputs-and-effects>) |
| Check edited documentation | The author sees the offending file and, for section errors, the owning heading and expected content. | [CLI errors](<../engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md#errors-and-compatibility>) |
| Refresh section guidance | Preview or apply updated catalog questions on existing pages while preserving authored answers. | [CLI contract](<../engineering/interfaces/Command-Line Interface (CLI) or Module Contract.md#usage>) |
| Record an omission | A reviewer can see the reason for each absent file, empty family, or eligible section in one place. | [Inventory contract](<../engineering/Configuration Reference.md>) |
| Check a proposed commit | The reviewer can check the entire staged snapshot, including contracts outside the documentation. | [Architecture overview](<../engineering/architecture/System Architecture Document (SAD).md#c4-container-diagram>) |

## Success measures

### Definition

How are product outcomes measured, and where do the measurements come from?

### Content

| Metric | Definition | Source |
| --- | --- | --- |
| Example validity | Freshly initialized documentation passes the same check a team runs after editing it. | [Development smoke check](<../engineering/Development Guide.md#run-and-verify>) |
| Preservation of edits | Initializing again leaves the author's edited file intact. | [Initialization regression test](../../tests/test_validation.py) |
| Staged error detection | A staged invalid contract fails validation even after the working copy has been repaired. | [Staged snapshot regression test](../../tests/test_validation.py) |

## Limitations

### Definition

What limitations can users encounter today?

### Content

- A structurally valid page can still be fictional, incomplete, or out of date. Authors label its state and reviewers assess its claims.
- A recognized diagram structure can satisfy a section. A reader still needs to verify the entities, relationships, or system boundaries it depicts.
- Repeating initialization preserves deletions. Restore an accidentally deleted page from version control or recreate it using the catalog.
