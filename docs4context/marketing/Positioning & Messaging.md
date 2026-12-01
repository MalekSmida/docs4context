---
definition: Defines the audience, alternatives and evidence behind customer-facing claims.
created: 2026-12-01
updated: 2026-12-01
---

# Positioning & Messaging

## Audience and alternatives

### Definition

Who is the buyer, what is their use case, and which alternative do they use today?

### Content

The first reader is a maintainer who can review a code diff but struggles to explain the resulting product to a colleague. Some teams already keep feature specifications, service docs, or Markdown templates alongside code. Ask which question their current documents leave unanswered and who will maintain another page. [Research evidence](<market-research/Market Research Report - Repository documentation.md>) · [Comparison matrix](<competitive-analysis/Competitive Analysis Report - Repository documentation tools.md#comparison-matrix>)

## Value proposition

### Definition

What benefit does the product offer, and why can it deliver it?

### Content

Docs4Context takes an opinionated approach to company documentation in Git. Its catalog gives each document a place and defines the questions and evidence readers can expect to find there. Use the same local check on the example and on the team’s account of its own product. A reviewer can open the owning page, see its evidence and ask why a subject was omitted. An author must still verify the description against the system.

## Claims and proof

### Definition

What evidence can customer-facing teams use for each approved claim?

### Content

| Claim | Evidence |
| --- | --- |
| See how one incident touches Product, Engineering and Support before writing your first page. | Follow the cancellation paths from the [fakebnb cancellation specification](<../../src/docs4context/example/product/capabilities/Capability Specification - Host cancellation.md>). |
| Review the documentation as it will be committed, including linked local contracts. | Stage a broken reference and repair only the working copy. The [staged check](<../engineering/Test Plan.md#coverage>) still rejects the commit. |
| Preserve existing documents during initialization. | First initialization reports destination conflicts and repeat initialization preserves edits. [Initialize capability](<../product/capabilities/Capability Specification - Initialize.md>) |
