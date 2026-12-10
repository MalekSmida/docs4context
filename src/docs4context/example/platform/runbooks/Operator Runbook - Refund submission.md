---
definition: Gives an operator a repeatable procedure for a recurring or urgent operation.
created: 2026-11-30
updated: 2026-12-01
---

# Operator Runbook - Refund submission

## Triggers

### Definition

Which observations warrant running this procedure?

### Content

- Oldest unsubmitted refund exceeds ten minutes.
- A guest has a cancelled booking and a pending refund with no processor acknowledgement.

## Prerequisites

### Definition

What conditions and access are required before starting?

### Content

- Locate booking, charge and refund IDs.
- Obtain case-scoped ledger access and processor lookup permission. Verify environment, currency and amount before any action.

## Procedure

### Definition

What should the operator do in order, and what should they observe at each step?

### Content

1. Inspect BKG-1042. Expect cancelled, payout blocked, CHG-1042 captured and RF-1042 for 59400 EUR cents.
2. Query the processor by RF-1042. If it has a receipt, match amount and currency and record that evidence.
3. If the processor confirms absence and the instruction remains pending, replay the original instruction with the same key.
4. Recheck the receipt and the queue. Keep an acknowledged refund pending until a settlement event or matching statement confirms settlement.

## Stop or rollback

### Definition

When should the operator stop, reverse an action or escalate?

### Content

| Observation | Action |
| --- | --- |
| Existing settlement | Stop replay and reconcile SET-1042. |
| Ambiguous lookup or amount mismatch | Suspend retries for that instruction. Escalate to Finance and Payments. |
| Payout released | Treat as a financial incident. |

## Success

### Definition

How can the operator confirm recovery?

### Content

- Submission has a matching provider reference and pending age returns below threshold.
- The payout block remains in effect and repeated callbacks post once.

## Escalation

### Definition

Who takes over, and how can the operator reach them?

### Content

| Role | Route |
| --- | --- |
| Payments on-call | [Service ownership](<../Service Catalog.md>) |
| Finance duty | [Reconciliation procedure](<Operator Runbook - Booking reconciliation.md>) |

## Escalation decisions

### Definition

Which observations call for recovery, rollback or escalation?

### Content

```mermaid
flowchart TD
  Lookup{Provider evidence?} -->|Matching receipt| Match[Record and reconcile]
  Lookup -->|Confirmed absent| Replay[Replay original key]
  Lookup -->|Uncertain or mismatch| Hold[Hold replay and escalate]
```
