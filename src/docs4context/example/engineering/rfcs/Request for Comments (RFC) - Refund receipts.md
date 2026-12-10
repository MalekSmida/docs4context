---
definition: Documents request for comments (rfc) for engineers seeking feedback on a proposed change.
created: 2026-11-30
updated: 2026-12-01
---

# Request for Comments (RFC) - Refund receipts

## Context and proposal

### Definition

What problem does the proposed change address, and when does review close?

### Content

Support and guests previously inferred financial progress from booking status. Expose the refund reference, amount, destination and last verified state in both read views.

## Alternatives and trade-offs

### Definition

Which alternatives are credible, and what consequences follow from each?

### Content

| Option | Benefit | Cost |
| --- | --- | --- |
| Infer from booking | Simple user interface | Cannot distinguish cancellation from settlement. |
| Read refund ledger | Both views describe the same evidence | Requires a join and handling of missing receipts. |

## Before and after

### Definition

How would the proposed change alter the current component or data flow?

### Content

```mermaid
flowchart LR
  Before[Cancelled booking] --> Guess[Contact Support]
  After[Cancelled booking with refund ID] --> Status[Inspect pending or settled] --> Decide[Rebook or follow up]
```

## Open questions and decision

### Definition

What feedback is requested, who owns the decision, and what was decided?

### Content

Adopt the ledger-backed read model. Measure whether guests understand pending and monitor response latency during rollout. [Design](<../technical-designs/Technical Design Document (TDD) - Refund receipts.md>)
