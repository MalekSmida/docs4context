---
definition: Specifies public commands or module entry points, inputs, outputs, and errors.
created: 2026-11-28
updated: 2026-12-01
---

# Command-Line Interface (CLI) or Module Contract

## Entry points

### Definition

Which entry points can callers use, and what does each do?

### Content

| Entry point | Purpose |
| --- | --- |
| refundctl inspect | Read the booking, financial instruction, payout block and receipt timestamps. |
| refundctl reconcile | Compare one refund to processor evidence and report a mismatch for Finance. |

## Inputs

### Definition

What inputs are accepted, with which types, defaults and constraints?

### Content

| Input | Type | Default | Constraint |
| --- | --- | --- | --- |
| booking | string | required | Existing booking reference attached to the support case. |
| statement date | ISO date | previous UTC day | Use the date of the provider movement. |

## Outputs and effects

### Definition

What values are returned, and what side effects can callers observe?

### Content

| Output | Effect |
| --- | --- |
| Status record | Read-only snapshot including last update and amount. |
| Reconciliation report | Lists captured, refunded and paid-out amounts, with the difference in minor units. |

## Usage

### Definition

What does a representative invocation look like, and what result should it produce?

### Content

```sh
refundctl inspect --booking BKG-1042
# booking=cancelled refund=RF-1042 status=pending payout=blocked currency=EUR amount_minor=59400
refundctl reconcile --booking BKG-1042 --statement-date 2026-05-12
# CHG-1042 +59400; RF-1042 / SET-1042 -59400 EUR cents
# settlement_postings=1 host_transfers=0 retained_fee_minor=0 difference_minor=0
```

## Errors and compatibility

### Definition

Which errors and exit behaviors can callers observe, and what compatibility can they expect?

### Content

| Condition | Result |
| --- | --- |
| Missing settlement | Return an unresolved exception for the next reconciliation run. |
| Different currency or amount | Escalate to Finance without issuing a new payment instruction. |
