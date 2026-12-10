---
definition: Defines the actors, rules, and observable outcomes of a product capability.
created: 2026-12-01
updated: 2026-12-10
---

# Capability Specification - Direct booking blocks

## Actors

### Definition

Who participates in this capability?

### Content

- The enrolled host controls the listing and records or releases a block when ready to accept a direct booking.
- The marketplace guest keeps any active hold or confirmed stay.
- The direct traveller gets confirmation from the host outside fakebnb. Support can explain the marketplace outcome using its reference.

## Preconditions

### Definition

What must be true before the capability can be used?

### Content

- These are proposed pilot rules. Enrollment and rollout approval are pending. [Pilot PRD](<../prds/Product Requirements Document (PRD) - Host calendar pilot.md>)
- The host signs in to their own published listing and selects whole nights. Arrival is inclusive and departure is exclusive.
- The booking primary for that listing is authoritative for holds, confirmed nights and direct blocks. A stale calendar view can prompt a request but cannot authorize it.

## Normal behavior

### Definition

What happens, step by step, when the capability succeeds?

### Content

```mermaid
flowchart TD
    inquiry[Host receives a direct inquiry] --> request[Host selects the dates and requests a block]
    request --> check{Every night in the range is free?}
    check -->|No| refuse[Commit nothing]
    check -->|Yes| commit[Commit the block for every night and show its reference]
    commit --> publish[Publish the calendar revision to search]
    publish --> outcome{Direct booking goes ahead?}
    outcome -->|Yes| keep[Host confirms the dates directly]
    outcome -->|No| release[Host releases the block by reference]
    release --> republish[Republish only the nights that are free]
```

1. The host receives a direct inquiry. While the parties discuss dates, nothing changes in fakebnb.
2. When ready to accept, the host selects the dates and requests a block. The owning store checks the full range and commits every night or none.
3. On success, show the listing, dates and block reference. The host can now confirm the dates directly. Publish the change to search using the existing calendar revision rules.
4. If the direct booking falls through, the host releases its block by reference. Republish availability only for nights that are actually free.

## Business rules

### Definition

What outcome follows from each business condition?

### Content

| Condition | Outcome |
| --- | --- |
| Free night at the time of commit | A successful host block removes the night from marketplace checkout. It creates no marketplace booking, charge or payout. |
| Guest already has a live hold | Show its expiry. Keep the full hold intact. Require the host to recheck explicitly after it resolves. |
| Guest has confirmed | Keep the reservation. Offer other dates or link to the existing host-cancellation review, where eligibility and the full refund appear before confirmation. |
| Request races a new marketplace hold | Whichever claim commits first owns the night. Return the conflict and leave all other requested nights unchanged. |
| Host cancels a confirmed marketplace stay | Apply the existing cancellation and refund rules. A separate block request must acquire the newly released dates before the host promises them elsewhere. |

## Exceptions

### Definition

What happens when the normal path cannot finish?

### Content

| Condition | Outcome |
| --- | --- |
| Host loses the response | Retry the same date range and request key. Return its recorded result. A different range or a fresh attempt after a resolved conflict needs a new key. |
| The displayed deadline passes while payment is resolving | Recheck the owning store. A countdown reaching zero does not authorize a block. |
| The primary cannot confirm ownership, or a different host sends the request | Leave inventory unchanged. Ask the authorized host to retry after an outage. Deny an unrelated host without disclosing booking details. |
| Guest has checked in | Self-service host cancellation is closed. Route the case to Support. A calendar block cannot change the stay. |

## Examples

### Definition

What result can a user observe for a concrete input?

### Content

Proposed acceptance case for LST-17, Saturday night, 12–13 September 2026. Times below are UTC on 10 September. The independent host receives a direct inquiry at 09:03 while a marketplace guest holds the night until 09:10.

```text
09:03  Read the inquiry. Availability stays under the existing guest hold.
09:04  Try to block Friday and Saturday. Saturday is held. Friday remains free.
Path A  The hold expires unpaid. A fresh request for Saturday succeeds if still free.
Path B  The guest confirms at 09:09. A fresh block request reports the confirmed stay.
```

In path B the guest paid €120 for the night, €60 cleaning and an €18 service fee. A host reviewing an eligible cancellation sees the full €198 refund and €0 host payout if they confirm. Leaving the review preserves the paid stay and creates no refund. [Pricing](<../Pricing & Packaging.md>) · [Host cancellation](<Capability Specification - Host cancellation.md>)

## Evidence

### Definition

What evidence supports the documented behavior?

### Content

[Research and demand limits](<../../marketing/market-research/Market Research Report - Independent host demand.md>) · [Guest hold and retry behavior](<Capability Specification - Guest booking.md>) · [Calendar event and replay rules](<../../engineering/interfaces/Events and Messaging.md>) · [Pilot measurement](<../../data/experiments/Experiment Report - Host calendar pilot.md>)

## State machine diagram

### Definition

How does the object change state, what triggers each transition, and what happens if an action expires, is cancelled or is repeated?

### Content

```mermaid
stateDiagram-v2
  [*] --> Free
  Free --> Free: Inquiry only
  Free --> DirectBlocked: All requested nights acquired
  DirectBlocked --> Free: Owner releases direct block
  Free --> GuestHeld: Guest acquires night
  GuestHeld --> GuestHeld: Host block rejected
  GuestHeld --> Free: Hold released unpaid
  GuestHeld --> GuestConfirmed: Payment confirms
  GuestConfirmed --> GuestConfirmed: Host block rejected
  GuestConfirmed --> Free: Eligible cancellation confirmed
```

Each transition concerns one listing-night. In a multi-night request all transitions commit together.
