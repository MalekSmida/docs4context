---
definition: Records a consequential design decision and its rationale.
created: 2026-11-30
updated: 2026-12-01
---

# Architecture Decision Record (ADR) - 001 - Refund outbox

## Status

### Definition

What is the current status of this decision?

### Content

accepted

## Context

### Definition

What circumstances require a decision?

### Content

Previously the cancellation command depended on a synchronous processor response. A timeout could leave the host unsure whether the stay was cancelled while Support had no durable request to inspect.

## Decision

### Definition

Which approach was chosen?

### Content

Commit the cancellation, released nights, blocked payout, refund amount and outbox entry together. Submit externally using the immutable refund ID. Deduplicate settlement receipts by provider event ID.

## Consequences

### Definition

What benefits, costs and obligations follow from the decision?

### Content

- Guests see a definite cancellation immediately.
- Operators must monitor pending age and reconcile receipt gaps.
- Worker retries reuse the same financial instruction.
