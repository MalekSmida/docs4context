---
definition: Defines tracked events, derived metrics, and their lineage.
created: 2026-11-28
updated: 2026-12-01
---

# Event Tracking Plan

## Events

### Definition

What triggers each event, and which properties are recorded?

### Content

| Event | Trigger | Properties |
| --- | --- | --- |
| checkout_started | Guest opens a priced hold | session_id, listing_id, quoted_minor, currency |
| booking_confirmed | Charge captured and reservation committed | booking_id, session_id, amount_minor |
| refund_settled | Verified receipt posted | refund_id, booking_id, elapsed_seconds |

## Metrics

### Definition

How is each metric calculated, over which window, and with which exclusions?

### Content

| Metric | Formula | Window | Exclusions |
| --- | --- | --- | --- |
| Checkout conversion | Sessions with a confirmed booking / eligible checkout sessions | Seven days from session start | Sandbox and staff fixtures |
| Refund submission timeliness | Submitted within ten minutes / eligible host cancellations | Rolling 28 days | Sandbox |

## Data lineage

### Definition

How does a source event become the reported metric through identity resolution, deduplication, transformation and aggregation? Where is the transformation defined?

### Content

```mermaid
flowchart LR
  Raw[SET-1042 received twice] --> Unique[Deduplicate by provider event ID]
  Unique --> Ledger[One verified RF-1042 settlement]
  Ledger --> Fact[One refund_settled fact per refund]
  Fact --> Report[Settlement count by currency and day]
```

A replay changes the received-message count, while the daily report counts one settled refund. Timely *submission* is measured from the outbox and acknowledgment timestamps and has a separate denominator. [Dashboard](<Dashboard Specification.md>)

## Quality checks

### Definition

Which thresholds apply to data quality checks, and who owns them?

### Content

| Check | Threshold | Owner |
| --- | --- | --- |
| Confirmed event without captured charge | Zero per daily reconciliation | Analytics |
| Duplicate settled event ID | Zero after deduplication | Payments Engineering |

## Dashboards

### Definition

Which reports help readers interpret the measures?

### Content

[Booking and refund dashboard](<Dashboard Specification.md>)
