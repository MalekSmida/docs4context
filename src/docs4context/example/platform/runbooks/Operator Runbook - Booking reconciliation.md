---
definition: Gives an operator a repeatable procedure for a recurring or urgent operation.
created: 2026-11-30
updated: 2026-12-01
---

# Operator Runbook - Booking reconciliation

## Triggers

### Definition

Which observations warrant running this procedure?

### Content

- Daily provider statement is available.
- Support reports conflicting charge, refund or host payout amounts.

## Prerequisites

### Definition

What conditions and access are required before starting?

### Content

Obtain the contracted itemized statement with stable references, amount and currency. Hold unmatched items open if the provider supplies only an aggregate total. [Processor contract](<../../engineering/interfaces/External Integrations.md>)

- Use a read-only statement for the settlement date and the booking ledger.
- Match provider references as well as amount and currency. Two bookings may have identical prices.

## Procedure

### Definition

What should the operator do in order, and what should they observe at each step?

### Content

1. Locate BKG-1042 and the €594 capture CHG-1042. Verify the original €480 accommodation, €60 cleaning and €54 guest fee.
2. Read cancellation history and confirm that the payout was blocked before check-in. Search the payout ledger and provider statement for any transfer to the host.
3. Match RF-1042 to the €594 debit on the statement using SET-1042. Confirm the verified event is posted once.
4. Close the exception when guest net is €0, host paid is €0 and retained fee is €0. Attach the statement date and references to the case.

## Stop or rollback

### Definition

When should the operator stop, reverse an action or escalate?

### Content

| Observation | Action |
| --- | --- |
| Pending with no matching debit | Carry forward for the next statement and follow the submission runbook if overdue. |
| Any host transfer or mismatched currency | Keep the exception open and escalate. Preserve the original records. |

## Success

### Definition

How can the operator confirm recovery?

### Content

- For the settled case, +59400 captured −59400 refunded = 0 EUR cents.
- No host payout movement exists. The ledger retains the eligibility block and one settlement posting.

Worked close for the 12 May 2026 EUR statement:

| Record inspected | Booking or movement reference | Amount | Evidence |
| --- | --- | --- | --- |
| Original captured charge | BKG-1042 / CHG-1042 | +€594.00 | Four nights €480, cleaning €60, service fee €54 |
| Refund debit on statement | RF-1042 / SET-1042 | −€594.00 | One matching settlement posting for CHG-1042 |
| Host payout ledger and statement | BKG-1042 | €0.00 | Eligibility blocked before check-in, zero transfer rows |
| Reconciliation close | BKG-1042 | €0.00 difference | Guest net, host paid and marketplace fee all zero |

## Escalation

### Definition

Who takes over, and how can the operator reach them?

### Content

| Role | Route |
| --- | --- |
| Finance duty | [Service ownership](<../Service Catalog.md>) |
| Payments on-call | [Refund submission](<Operator Runbook - Refund submission.md>) |

## Escalation decisions

### Definition

Which observations call for recovery, rollback or escalation?

### Content

```mermaid
flowchart TD
  Statement --> Match{Charge and refund match?}
  Match -->|No| Open[Carry exception]
  Match -->|Yes| Paid{Any host payout?}
  Paid -->|Yes| Incident[Escalate financial incident]
  Paid -->|No| Close[Record zero balance]
```
