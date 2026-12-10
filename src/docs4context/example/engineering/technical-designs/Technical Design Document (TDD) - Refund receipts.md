---
definition: Describes how a change will be implemented, covering affected components, interactions, data and interfaces, verification and rollout.
created: 2026-11-30
updated: 2026-12-01
---

# Technical Design Document (TDD) - Refund receipts

## Context and scope

### Definition

Which requirements and components does the design affect?

### Content

Project booking and refund facts into guest and case views while keeping financial writes on the existing payments path. Keep a refundable amount and stable reference visible even during processor downtime.

## Interactions

### Definition

What happens during the critical request or asynchronous exchange?

### Content

```mermaid
sequenceDiagram
  Guest->>API: Open BKG-1042
  API->>DB: Check guest and read booking plus refund
  DB-->>API: Cancelled, RF-1042 pending, 59400 EUR cents
  API-->>Guest: Show receipt and rebooking action
```

## Data and interfaces

### Definition

Which contracts are authoritative, and how will persisted data change?

### Content

[Booking contract](<../interfaces/api-specifications/Application Programming Interface (API) Specification - Booking.md>) · [Refund lifecycle and fields](<../../data/Data Dictionary.md>)

## Verification and rollout

### Definition

Which checks verify the rollout, and what condition calls for reversing it?

### Content

1. Compare both projections to the ledger for pending and settled fixtures.
2. Deliver a duplicate settlement event and verify one transition in both views.
3. Roll out the read path to a pilot cohort. Roll back the projection if the two views disagree.
