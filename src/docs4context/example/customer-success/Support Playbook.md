---
definition: Guides support staff through evidence collection, triage, escalation and closure.
created: 2026-11-30
updated: 2026-12-01
---

# Support Playbook

## Intake

### Definition

What information is needed to understand the issue?

### Content

Verify the guest and assignment before opening the case. Request the booking reference, symptom and time of the last status change. For BKG-1042 compare the €594 capture, RF-1042, the masked destination and the provider's last acknowledgment. Keep bank credentials out of case notes. A cancelled booking and a pending refund can coexist.

## Triage and escalation

### Definition

Which safe action follows from each customer symptom?

### Content

```mermaid
flowchart TD
  Check{Amount or destination disagrees?} -->|Yes| Finance[Freeze adjustments and ask Finance to reconcile]
  Check -->|No| Settled{Settlement recorded?}
  Settled -->|Yes| Trace[Give settlement date and reference for bank tracing]
  Settled -->|No| Ack{Submission acknowledged?}
  Ack -->|No after ten minutes| Payments[Escalate existing refund ID to Payments]
  Ack -->|Yes past next daily statement| Finance
  Ack -->|Within review window| Follow[Record next check and tell guest what happens next]
```

Tell the guest their stay is cancelled, the full €594 goes to their original payment method and they may book again immediately. A replacement has its own price and charge. A submission receipt is evidence that the provider received the instruction. Only verified settlement establishes the settlement date. [Payments procedure](<../platform/runbooks/Operator Runbook - Refund submission.md>) · [Finance reconciliation](<../platform/runbooks/Operator Runbook - Booking reconciliation.md>)

## Closure

### Definition

When can the ticket be closed, and what evidence should be retained?

### Content

Record the verified status, amount, reference, evidence time and agreed next contact. Keep an unresolved discrepancy assigned until Finance supplies a reconciliation result. For the worked case, SET-1042 accounts for one €594 refund and zero host transfers. If a bank posting is still outstanding, give the settlement reference and explain the follow-up route.
