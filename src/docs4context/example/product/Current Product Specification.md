---
definition: Describes the shipped product, its users, boundaries and measurable capabilities.
created: 2026-11-28
updated: 2026-12-01
---

# Current Product Specification

## Purpose

### Definition

What problem does the shipped product solve?

### Content

fakebnb matches travellers with independently hosted homes. A listing must clear review before it appears in search. Guests pay at booking, hosts are paid after check-in, and both parties can see what happens to their money if a stay falls through.

## Users and needs

### Definition

Who uses the product, and what do they need?

### Content

| Actor | Need |
| --- | --- |
| Guest | Reserve available nights at a known total and track any refund. |
| Host | Publish accurate availability, confirm stays and see payable earnings. |
| Support and Finance | Explain a single booking and reconcile the provider movements behind it. |
| Property manager | Give staff access to assigned homes and keep private reservations within a contracted storage placement. [Tenant architecture](<../engineering/architecture/Tenant Architecture.md>) |

## Scope

### Definition

Which outcomes are in scope, and which are excluded?

### Content

| Included | Excluded |
| --- | --- |
| Reviewed homes, single-listing stays, full payment in EUR, host cancellations before check-in | Flights, split tender, foreign exchange and relocation guarantees |

## Current capabilities

### Definition

Which capabilities are available, and where is each one specified?

### Content

| Capability | Outcome | Specification |
| --- | --- | --- |
| Publish a listing | Reviewed homes become searchable for available nights | [Listing publication](<capabilities/Capability Specification - Listing publication.md>) |
| Book and complete a stay | Confirm one reservation and release one eligible payout | [Guest booking](<capabilities/Capability Specification - Guest booking.md>) |
| Cancel a paid booking | Rebook immediately and track a full refund | [Host cancellation](<capabilities/Capability Specification - Host cancellation.md>) |

## Success measures

### Definition

How are product outcomes measured, and where do the measurements come from?

### Content

| Metric | Definition | Source |
| --- | --- | --- |
| Booking conversion | Paid confirmed bookings per eligible checkout session | [Tracking plan](<../data/Event Tracking Plan.md>) |
| Timely refund submission | Share of host cancellations reaching the processor in ten minutes | [Service objectives](<../platform/Service Level Objectives (SLOs).md>) |

## Limitations

### Definition

What limitations can users encounter today?

### Content

- Only the host who controls the listing may cancel through the host flow.
- Availability holds last ten minutes. A checkout timeout requires a fresh availability check.
- Bank posting time is outside the marketplace's control.
- Search can show a recently held night while a calendar event is in transit. The [guest booking example](<capabilities/Capability Specification - Guest booking.md#examples>) shows which guest can pay and what the other sees.
