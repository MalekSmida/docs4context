---
definition: Proposes a change for review, compares the alternatives, and records the open questions and the decision reached.
created: 2026-11-30
updated: 2026-12-10
---

# Request for Comments (RFC) - Refund receipts

## Summary

### Definition

What change is proposed, in one paragraph?

### Content

Show the refund reference, amount, destination and last verified state on the guest receipt and in the support case view, both read from the refund ledger.

## Motivation

### Definition

Why make this change, which problem or use case does it address, and when does review close?

### Content

Support and guests previously inferred financial progress from the booking status, which cannot distinguish a cancellation from a settled refund. Guests contacted Support to ask where their money was. Review closes when Payments Engineering and Support have both commented.

## Guide-level explanation

### Definition

How would a user or contributor understand and use the change once it is in place?

### Content

After a host cancels, the guest opens the receipt in Trips and sees the refund reference, the amount, a masked destination and either “pending” or “settled”, with the time the state was last verified. A support agent who opens the same booking sees the same four facts in the case view, so both describe the refund in the same words.

## Rationale and alternatives

### Definition

Which alternatives are credible, what consequences follow from each, and why is this design preferred?

### Content

| Option | Benefit | Cost |
| --- | --- | --- |
| Infer from booking | Simple user interface | Cannot distinguish cancellation from settlement. |
| Read refund ledger | Both views describe the same evidence | Requires a join and handling of missing receipts. |

## Prior art

### Definition

Which earlier work, inside or outside the project, informs the proposal?

### Content

The [host cancellation capability](<../../product/capabilities/Capability Specification - Host cancellation.md>) already returns the refund reference to both dashboards. This proposal reuses that reference instead of adding an identifier.

## Reference-level explanation

### Definition

How does the design work in detail, and how does it alter the current component or data flow?

### Content

```mermaid
flowchart LR
  Before[Cancelled booking] --> Guess[Contact Support]
  After[Cancelled booking with refund ID] --> Status[Inspect pending or settled] --> Decide[Rebook or follow up]
```

Both views read one ledger-backed model keyed by the refund reference. A refund without a settlement receipt renders as pending with its last verified time, never as settled.

## Drawbacks

### Definition

Why might this change not be worth making?

### Content

- Every receipt view adds a join against the refund ledger.
- When a processor receipt arrives late, the receipt shows “pending” after the money has reached the guest.

## Unresolved questions

### Definition

Which questions remain open, and what feedback is requested?

### Content

- Do guests understand “pending” without further explanation? The pilot measures it.
- Does the join keep receipt latency acceptable during rollout? Payments Engineering monitors it.

## Future possibilities

### Definition

Which later extensions does this change make possible?

### Content

- Show the same reference in the host payout view.
- Notify the guest when the state changes to settled.

## Decision

### Definition

Who owns the decision, and what was decided?

### Content

Payments Engineering owns the decision. Adopt the ledger-backed read model. [Design](<../technical-designs/Technical Design Document (TDD) - Refund receipts.md>)
