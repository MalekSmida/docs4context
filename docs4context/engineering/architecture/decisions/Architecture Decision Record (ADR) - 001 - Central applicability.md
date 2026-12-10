---
definition: Records a consequential design decision and its rationale.
created: 2026-11-30
updated: 2026-12-01
---

# Architecture Decision Record (ADR) - 001 - Central applicability

## Status

### Definition

What is the current status of this decision?

### Content

accepted

## Context

### Definition

What circumstances require a decision?

### Content

Teams prune documents and sections after adoption. Reviewers need to find the reasons for absent subjects without opening placeholder pages.

## Decision

### Definition

Which approach was chosen?

### Content

The documentation stores file and optional section omissions in a single inventory in the documentation folder. The catalog defines eligible names and wording. Authors own the reasons.

## Consequences

### Definition

What benefits, costs and obligations follow from the decision?

### Content

- A reader can review all omissions in one diff.
- Restoring a subject requires removing its stale entry.
- Consumers can choose their documentation directory.
