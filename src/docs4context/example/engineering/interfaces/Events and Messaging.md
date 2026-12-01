---
definition: Specifies events, queues, or webhooks and their delivery guarantees.
created: 2026-11-28
updated: 2026-12-01
---

# Events and Messaging

## Producers and consumers

### Definition

Who produces and consumes each message, and in what order are messages delivered?

### Content

```mermaid
sequenceDiagram
  Booking->>Outbox: Refund requested RF-1042
  Worker->>Processor: Submit with stable refund key
  Processor->>Handler: Settlement event SET-1042
  Handler->>Ledger: Post once and update status
  Ledger-->>Support: Settled
```

## Channels and messages

### Definition

Where are the authoritative channel and message definitions?

### Content

The refund.requested.v1 message carries booking ID, refund ID, currency and amount in minor units. refund.settled.v1 adds the immutable provider event ID. [Settlement event schema](<contracts/JSON Schema - Refund settlement.json>) · [Field semantics](<../../data/Data Dictionary.md>) · [Runtime](<../architecture/Runtime Interactions.md>)

Booking publishes `calendar.night.v1` from each placement through the outbox relay. One event carries a public listing ID, night, monotonically increasing revision and absolute availability. Discovery applies the event to the public search index, then invalidates cached results that include that listing and night. The topic excludes booking, tenant, guest and payment identifiers.

## Delivery guarantees

### Definition

What guarantees apply to ordering, duplication and delivery?

### Content

| Property | Guarantee |
| --- | --- |
| Delivery | At least once from the outbox. Consumers persist the processed event key. |
| Ordering | A late submission acknowledgement must never move a settled refund back to pending. |
| Retention | Keep pending instructions until resolved and reconcile against the daily statement. |
| Calendar delivery | At least once. Apply a revision only if it is newer than the stored revision for that listing-night. On retry, finish cache invalidation before acknowledging the event. |
| Calendar retention | Relay and topic retain seven days for replay. Recover older gaps from a consistent snapshot plus changes after its watermark. |

## Payloads

### Definition

What does a representative message payload look like?

### Content

```json
{"type":"refund.settled.v1","event_id":"SET-1042","booking_id":"BKG-1042","charge_id":"CHG-1042","refund_id":"RF-1042","amount_minor":59400,"currency":"EUR"}
```

```json
{"type":"calendar.night.v1","listing_id":"LST-88","stay_date":"2026-08-15","revision":42,"available":false}
```

Revision 41 advertised availability. A duplicate 42 or a late 41 leaves the night unavailable. If HLD-8801 expires unpaid, Booking releases it and commits revision 43 with `available: true`. Confirmation keeps it unavailable.

## Replay and failures

### Definition

How can a failed delivery be recovered or replayed?

### Content

1. Inspect RF-1042 and confirm that cancellation and payout block are committed.
2. Query the processor using that reference. Apply verified settlement evidence if present.
3. Replay only the existing instruction when the processor confirms absence. On disagreement, freeze replay and escalate to Finance.

For search, resume from the last acknowledged offset. The public projection stores the highest applied revision per listing-night. Replaying the same event can safely repeat an invalidation after a crash. Before serving or rebuilding a listing, check the withdrawal register so delayed events cannot republish a withdrawn home. [Peak operations](<../../platform/runbooks/Operator Runbook - Peak booking contention.md>) · [Deletion lifecycle](<../../data/Data Lifecycle.md#copies-and-exceptions>)
