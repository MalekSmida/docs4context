---
definition: Describes the order of interactions and their failure behavior.
created: 2026-11-28
updated: 2026-12-01
---

# Runtime Interactions

## Critical scenarios

### Definition

In which scenarios does the order of events matter?

### Content

[Host cancellation](<../../product/capabilities/Capability Specification - Host cancellation.md>) owns eligibility and guest promises. Follow BKG-1042 below from the host action through settlement.

In the holiday drill two guests request LST-88 for the night of 15 August 2026. The search projector has applied calendar revision 41. PM-07’s primary decides which guest receives a hold. [Guest outcome](<../../product/capabilities/Capability Specification - Guest booking.md#examples>)

## Sequence diagram

### Definition

In what order do participants exchange messages, and when do a durable write, acknowledgment or asynchronous handoff affect what the caller sees?

### Content

The API commits the cancellation before returning. A submission acknowledgment establishes receipt of the instruction. The separate settlement message establishes movement of money.

```mermaid
sequenceDiagram
  Host->>API: Cancel BKG-1042 before check-in
  API->>DB: Lock booking and evaluate payout eligibility
  API->>DB: Commit cancellation, release nights, block payout, create RF-1042 and outbox
  API-->>Host: Cancelled, RF-1042 pending
  Worker->>Processor: Submit 59400 EUR cents using RF-1042
  alt Submission acknowledged
    Processor-->>Worker: Submission receipt
  else Accepted but reply lost
    Worker->>Processor: Look up RF-1042 before retry
    Processor-->>Worker: Original instruction exists
    Worker->>DB: Record recovered receipt and await settlement
  end
  Processor->>API: SET-1042 settled RF-1042
  API->>DB: Deduplicate event and post one settlement
```

```mermaid
sequenceDiagram
  participant A as Guest A
  participant B as Guest B
  participant Search as Search
  participant API as Booking API
  participant DB as PM-07 primary
  participant Relay as Outbox relay
  A->>Search: Find LST-88 for Aug 15
  B->>Search: Same dates
  Search-->>A: Available at revision 41
  Search-->>B: Available at revision 41
  A->>API: Request hold CK-A
  B->>API: Request hold CK-B
  API->>DB: CK-A claims night and commits hold plus outbox revision 42
  DB-->>API: HLD-8801 committed
  API-->>A: 201 hold for ten minutes
  API->>DB: CK-B attempts same unique listing-night
  DB-->>API: Conflict after CK-A commits
  API-->>B: 409 dates_unavailable and no payment
  Relay->>Search: Deliver revision 42 after delay
  Search->>Search: Mark night unavailable and invalidate affected queries
```

The diagram shows the commit order in this example. If the first transaction rolls back, the waiting transaction can claim the night. Only the guest holding the committed claim can proceed to payment. A retry of CK-A by its original guest returns HLD-8801 and the original deadline. [HTTP contract](<../interfaces/api-specifications/Application Programming Interface (API) Specification - Booking.md>)

## Failure handling

### Definition

How is each material failure detected, what has already taken effect, and how does recovery work? How can an operator tell whether the first attempt succeeded before retrying?

### Content

| Failure | Detection | Outcome |
| --- | --- | --- |
| Submission times out | Pending job with missing receipt | Query provider by RF-1042 before retry. |
| Settlement callback repeats | Provider event ID already recorded | Acknowledge it and keep one ledger posting. |
| Cancellation races check-in | Booking row lock | First eligible transition determines which path proceeds. |
| Directory or PM-07 primary unavailable | Route lookup or write fails | Stop new holds for that placement. After an ambiguous commit, retry with the same guest and checkout key to discover the outcome. |
| Delayed or repeated calendar update | Projector watermark behind the booking outbox | Reapply newer listing-night revisions, invalidate the query cache and ignore older revisions. [Operator procedure](<../../platform/runbooks/Operator Runbook - Peak booking contention.md>) |

## Consistency and timing

### Definition

What timing and consistency guarantees apply, and where do they hold?

### Content

| Guarantee | Scope |
| --- | --- |
| Atomic cancellation | Booking, inventory, payout block, refund and outbox in one transaction. |
| External settlement | Asynchronous. Guest can rebook immediately and Support sees pending until confirmation. |
| Reconciliation | Match charge, refund and provider statement daily. [Worked trace](<../../platform/runbooks/Operator Runbook - Booking reconciliation.md>) |
