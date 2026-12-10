---
definition: Defines the actors, rules, and observable outcomes of a product capability.
created: 2026-11-30
updated: 2026-12-10
---

# Capability Specification - Listing publication

## Actors

### Definition

Who participates in this capability?

### Content

- Host drafts and submits a home.
- Marketplace reviewer checks listing accuracy.
- Guest searches published inventory.

## Preconditions

### Definition

What must be true before the capability can be used?

### Content

- The host has a verified account and an active payout destination.
- The draft includes address, sleeping capacity, nightly price, cleaning fee and available dates.

## Normal behavior

### Definition

What happens, step by step, when the capability succeeds?

### Content

```mermaid
flowchart TD
    draft[Save a private draft and preview the price breakdown] --> submit[Submit a fixed revision for review]
    submit --> review{Revision approved?}
    review -->|Yes| publish[Publish the approved revision]
    review -->|No| exception[Follow the exceptions below]
    publish --> search[Open its available dates to search]
```

1. Save a private draft and preview the guest-facing price breakdown.
2. Submit a fixed revision for review.
3. On approval, publish the approved revision and open its available dates to search.

## Business rules

### Definition

What outcome follows from each business condition?

### Content

| Condition | Outcome |
| --- | --- |
| Missing address or price | Keep the revision in draft and identify each missing field. |
| Reviewer requests changes | Show the reason to the host and require a new revision. |
| Private address | Return only the approximate location in public search. |

## Exceptions

### Definition

What happens when the normal path cannot finish?

### Content

| Condition | Outcome |
| --- | --- |
| Payout verification withdrawn | Pause new bookings until verification completes. Existing bookings stay visible to Support. |
| Search indexing delayed | Listing detail shows published while discovery catches up. Inspect index lag before resubmitting. |

## Examples

### Definition

What result can a user observe for a concrete input?

### Content

```text
LST-17 rev 3 → needs changes: occupancy exceeds described beds
LST-17 rev 4 → approved: 2 guests, EUR 120/night, EUR 60 cleaning
Search for 4 free nights → listing returned with price breakdown
```

## Evidence

### Definition

What evidence supports the documented behavior?

### Content

[Host journey](<../../design/journey-maps/Customer Journey Map - Guest stay.md>) · [Permissions](<../../security/Identity and Access Management (IAM).md>)

## State machine diagram

### Definition

How does the object change state, what triggers each transition, and what happens if an action expires, is cancelled or is repeated?

### Content

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> InReview: submit revision
  InReview --> Draft: changes requested
  InReview --> Published: approve revision
  Published --> Paused: pause inventory
  Paused --> Published: verification passes
  Paused --> Closed: retire listing
```
