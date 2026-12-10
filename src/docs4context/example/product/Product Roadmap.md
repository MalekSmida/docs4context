---
definition: Sequences intended product outcomes across time horizons with their owners, delivery status and dependencies.
created: 2026-11-30
updated: 2026-12-10
---

# Product Roadmap

## Objectives and exclusions

### Definition

What is the product trying to achieve in this period, and what is it not doing?

### Content

First protect the promise of a confirmed stay. Then make disruption recovery legible to guests and operators. Expand marketplace scope only after reliable inventory and settlement checks are established.

## Timeline

### Definition

Which outcomes fall in each fixed period, in priority order?

### Content

```mermaid
timeline
    title fakebnb outcomes in priority order
    Shipped : Book and pay for a single-home stay in EUR : Refund status in the EUR receipt pilot
    This quarter : Evaluate the effect on support contacts after a 28-day cohort
    Next quarter : Pilot manual blocks for hosts taking direct bookings
    Later : Investigate charging in another currency
```

Periods are quarters. Within a period, outcomes are listed in priority order.

## Outcomes and delivery status

### Definition

Who owns each outcome, is it shipped, committed or under investigation, and what dependency or evidence could change its status?

### Content

| Outcome | Owner | Delivery status | Dependency |
| --- | --- | --- | --- |
| Book and pay for a single-home stay in EUR | Booking team | Shipped | Reviewed inventory, exclusive holds and a captured quote. |
| Make refund status understandable | Product and Support | Shipped to the EUR receipt pilot | Both guest and case views read the same ledger. [Release Plan](<release-plans/Release Plan - Refund visibility.md>) |
| Evaluate the effect on support contacts | Analytics | Committed to evaluation | Wait for a complete 28-day exposed cohort. [Experiment Report](<../data/experiments/Experiment Report - Refund visibility.md>) |
| Evaluate manual blocks for hosts taking direct bookings | Host Product and Analytics | Proposed pilot, recruitment pending | Hold and paid-stay protections must pass before enrollment. Expansion depends on conflict-related cancellations and day-30 calendar maintenance. [Pilot PRD](<prds/Product Requirements Document (PRD) - Host calendar pilot.md>) |
| Consider charging in another currency | Product and Finance | Investigation only | First demonstrate currency-specific ledger and statement matching. Guests currently pay in EUR. |

## Dependencies

### Definition

Which cross-team decisions could change the sequence of work?

### Content

Receipt rollout depends on reliable settlement ingestion and case visibility. Multi-currency requires a distinct ledger and statement match per currency. [Release gates](<release-plans/Release Plan - Refund visibility.md>)

## Ownership and updates

### Definition

Who maintains the roadmap, how often is it updated, and how should it be read?

### Content

Product owns this roadmap and reviews it at the start of each quarter and whenever a release gate changes the status of an outcome. Read “committed” as staffed work that waits only on the listed dependency, and “investigation only” as work without a delivery promise.

## User story map

### Definition

Which user activities and tasks make up the product, and which release delivers each?

### Content

| Activity | User task | Release |
| --- | --- | --- |
| Find a stay | Search available dates and compare the quoted total | Shipped |
| Book a stay | Hold the nights and pay in EUR | Shipped |
| Recover from a cancellation | Read the refund status on the receipt | EUR receipt pilot |
| Host a home | Publish a reviewed listing | Shipped |
| Host a home | Block dates for a direct booking | Proposed pilot |
| Pay | Pay in another currency | Not scheduled |
