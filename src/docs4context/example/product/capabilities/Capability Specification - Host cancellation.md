---
definition: Defines the actors, rules, and observable outcomes of a product capability.
created: 2026-11-30
updated: 2026-12-10
---

# Capability Specification - Host cancellation

## Actors

### Definition

Who participates in this capability?

### Content

- Host who controls the booked listing and initiates cancellation.
- Guest who paid and can book a replacement.
- Finance operator who reconciles settlement.

## Preconditions

### Definition

What must be true before the capability can be used?

### Content

- The booking is confirmed, paid in EUR, and has not reached check-in.
- The caller controls the listing. The captured charge and original price breakdown are available.

## Normal behavior

### Definition

What happens, step by step, when the capability succeeds?

### Content

```mermaid
flowchart TD
    show[Show the stay dates and the full refundable total] --> confirm{Host confirms?}
    confirm -->|No| unchanged[Leave the booking unchanged]
    confirm -->|Yes| commit[Commit together: cancel, block the payout, release the nights, create a pending refund]
    commit --> reference[Return the refund reference to both dashboards]
    reference --> rebook[Guest may start another booking]
    reference --> submit[Worker submits the refund to the processor]
    submit --> settled[Mark the refund settled and record the processor reference]
```

1. Show the host the stay dates and full refundable total. Require confirmation.
2. Commit cancellation, block the payout, release the reserved nights and create a pending refund instruction together.
3. Return the refund reference to both dashboards. A worker submits it to the processor. The guest may immediately start another booking.
4. Mark the refund settled when the processor confirms settlement and record its reference for reconciliation.

## Business rules

### Definition

What outcome follows from each business condition?

### Content

| Condition | Outcome |
| --- | --- |
| Paid host cancellation before check-in | Refund accommodation, cleaning and guest service fee to the original payment method. |
| Same booking cancelled twice | Return the original refund reference and amount. |
| Processor acknowledges submission | Keep the refund pending until settlement evidence arrives. |

## Exceptions

### Definition

What happens when the normal path cannot finish?

### Content

| Condition | Outcome |
| --- | --- |
| Different host | Deny the request and disclose no guest details. |
| Check-in already reached | Stop self-service cancellation and route the host to Support for review. |
| Processor times out | Preserve cancellation and the payout block. Look up the existing refund key before any retry. |

## Examples

### Definition

What result can a user observe for a concrete input?

### Content

```text
BKG-1042 / CHG-1042: EUR 480.00 accommodation + 60.00 cleaning + 54.00 service = 594.00
Host confirms before check-in → cancelled / refund RF-1042 pending / payout blocked
Processor settlement SET-1042 → RF-1042 settled / EUR 594.00 refunded / host payout EUR 0.00
```

## Evidence

### Definition

What evidence supports the documented behavior?

### Content

[Transaction sequence](<../../engineering/architecture/Runtime Interactions.md>) · [Refund status for guests](<../../customer-success/User Guide.md>) · [Finance reconciliation](<../../platform/runbooks/Operator Runbook - Booking reconciliation.md>)

## State machine diagram

### Definition

How does the object change state, what triggers each transition, and what happens if an action expires, is cancelled or is repeated?

### Content

```mermaid
stateDiagram-v2
  [*] --> Pending: cancellation committed
  Pending --> Pending: accepted submission or duplicate command
  Pending --> Settled: verified settlement
  Settled --> Settled: repeated provider event
```

The stay is already cancelled throughout the refund lifecycle. [Domain responsibilities](<../../engineering/architecture/Domain Model.md>)
