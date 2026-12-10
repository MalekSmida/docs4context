---
definition: Specifies a shared dashboard with its audience, the decisions it supports, its views and filters, and the source and freshness of its data.
created: 2026-11-30
updated: 2026-12-01
---

# Dashboard Specification - Refund operations

## Audience and decisions

### Definition

Who uses the dashboard, and what decision does it support?

### Content

Payments on-call decides whether delayed refunds need intervention. Support checks whether a delay affects multiple guests, and Finance uses the statement exceptions view to close each booking by currency.

## Views and filters

### Definition

What does each view display, at what grain, and with which filters?

### Content

| View | Grain | Filter |
| --- | --- | --- |
| Outstanding refunds | One eligible instruction | Age bucket, acknowledgement and processor. |
| Settled refunds | Distinct refund ID by settlement day and currency | Processor and settlement date. Repeated callbacks leave the count unchanged. |
| Checkout conversion | Session creation cohort | Listing region and device. |
| Statement exceptions | Booking and currency | Movement date, difference amount and payout status. |
| Booking contention and availability | One placement or calendar partition per minute | Hold outcomes, lock-wait p95, pool occupancy, oldest unprojected change and revision gap. |

## Source and freshness

### Definition

Where does the data come from, when is it updated, and how are stale results detected?

### Content

[Event tracking](<../Event Tracking Plan.md>) supplies operational views every five minutes. The statement view updates after daily import. Display source timestamps and retain pending instructions until settlement or explicit exception closure.

The booking contention view uses 15-second operational samples aggregated per minute. Alerts evaluate those underlying samples directly. A healthy checkout can return 409 when another guest already owns the night. Separate expected conflicts, rejected admissions and unexpected write failures before interpreting a spike.
