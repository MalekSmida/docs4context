---
definition: Defines the actors, rules, and observable outcomes of a product capability.
created: 2026-11-30
updated: 2026-12-10
---

# Capability Specification - Guest booking

## Actors

### Definition

Who participates in this capability?

### Content

- Guest selects dates and pays.
- Host sees reserved nights.
- Payments worker releases host earnings after check-in.

## Preconditions

### Definition

What must be true before the capability can be used?

### Content

- A published listing has consecutive free nights.
- Checkout quotes accommodation, cleaning and service fee in EUR.
- Guest can authenticate and provide a processor payment token.

## Normal behavior

### Definition

What happens, step by step, when the capability succeeds?

### Content

```mermaid
flowchart TD
    request[Guest requests the nights] --> hold[Place a ten-minute exclusive hold]
    hold --> capture[Capture the quoted total]
    capture --> confirm[Confirm the stay and store the captured charge]
    confirm --> checkin{Booking eligible at check-in?}
    checkin -->|Yes| payout[Release accommodation plus cleaning to the host]
    checkin -->|No| exception[Follow the exceptions below]
    payout --> reconcile[Reconcile the payout reference with the booking ledger]
```

1. Place a ten-minute exclusive hold on the requested nights.
2. Capture the quoted total. Confirm the stay and store the captured charge.
3. On check-in, verify the booking is eligible and release accommodation plus cleaning to the host.
4. Reconcile the payout reference with the booking ledger.

## Business rules

### Definition

What outcome follows from each business condition?

### Content

| Condition | Outcome |
| --- | --- |
| Two guests request overlapping nights | Only one active hold can claim each listing-night. |
| Completed check-in on a paid booking | Host receives accommodation plus cleaning. The marketplace retains the service fee. |
| Guest retries checkout | Reuse the checkout reference and return the existing outcome. |

## Exceptions

### Definition

What happens when the normal path cannot finish?

### Content

| Condition | Outcome |
| --- | --- |
| Payment declined | Release the hold and show the guest how to retry. |
| Late capture after hold expiry | Verify the charge and return it if the nights can no longer be confirmed. |
| Paid booking cancelled before check-in by host | Follow the host cancellation policy and block payout. |
| The search result still shows the last night | If someone else committed the hold first, show “These dates are no longer available.” Keep the guest in search with no hold and no charge. |
| Booking cannot reach the assigned store | Ask the guest to retry with the original checkout reference. Only a confirmed hold unlocks payment. |

## Examples

### Definition

What result can a user observe for a concrete input?

### Content

```text
LST-17: 4 nights × EUR 120 = EUR 480
Cleaning EUR 60 + guest fee EUR 54 → capture EUR 594
On completed check-in: host EUR 540, marketplace EUR 54
```

In the holiday case, two guests see LST-88 available for 15–16 August 2026 at search revision 41. CK-A reaches the owning database first and receives HLD-8801, expiring at 12:10 UTC. CK-B receives `409 dates_unavailable`. The second guest can change dates immediately and has no payment to reverse. CK-A can pay for its hold or let it expire. The page in search catches up when revision 42 arrives. [Sequence and failure handling](<../../engineering/architecture/Runtime Interactions.md#sequence-diagram>) · [Operator verification](<../../platform/runbooks/Operator Runbook - Peak booking contention.md#success>)

## Evidence

### Definition

What evidence supports the documented behavior?

### Content

[Pricing and fees](<../Pricing & Packaging.md>) · [Host cancellation](<Capability Specification - Host cancellation.md>)

## State machine diagram

### Definition

How does the object change state, what triggers each transition, and what happens if an action expires, is cancelled or is repeated?

### Content

```mermaid
stateDiagram-v2
  [*] --> Held: all requested nights claimed
  Held --> Confirmed: capture and commit
  Held --> Expired: timeout or payment declined
  Confirmed --> CheckedIn: check in
  Confirmed --> Cancelled: eligible host cancellation
```

A conflicting checkout obtains no hold and cannot proceed to payment. [Inventory constraints](<../../data/Database Design.md#integrity>) · [Concurrency coverage](<../../engineering/Test Plan.md#coverage>)
