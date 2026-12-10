---
definition: Defines the fields and values shared by data producers and consumers.
created: 2026-11-28
updated: 2026-12-10
---

# Data Dictionary

## Data objects

### Definition

Which data objects exist, what does each hold, and who owns it?

### Content

| Data object | Definition | Owner |
| --- | --- | --- |
| Booking ledger | Captured totals and payout eligibility for each booking. | Marketplace Engineering |
| Refund instructions | Submission attempts and settlement receipts for each refund. | Payments Engineering |
| Statement matches | Daily matches between processor statements and ledger entries, with their exceptions. | Finance |

## Data elements

### Definition

What does each data element mean, what are its type and unit, and can it be null?

### Content

| Field | Meaning | Type | Unit | Nullable |
| --- | --- | --- | --- | --- |
| booking_id | Immutable marketplace booking reference | string | booking | no |
| amount_minor | Captured or refunded amount in currency minor units | integer | euro cents | no |
| settled_at | Time of verified settlement event | UTC timestamp | instant | yes, until confirmation |
| provider_reference | Statement reference assigned by processor | string | movement | yes, before receipt |

## Reference data

### Definition

What does each allowed value of a classification or status mean?

### Content

| Value | Meaning |
| --- | --- |
| pending | Refund obligation exists and settlement evidence is outstanding. |
| settled | Verified settlement receipt has been applied. |
| blocked | Host payout cannot be released on this booking. |

## Missing data and quality codes

### Definition

Which codes mark a missing, unknown or unreliable value?

### Content

| Code | Meaning |
| --- | --- |
| `settled_at` is null | Settlement has not been verified. The refund is pending, not failed. |
| `provider_reference` is null | The processor has not issued a receipt for the movement yet. |

## Business rules

### Definition

Which rules constrain a value or derive it from others?

### Content

```text
BKG-1042: 4 × 12000 + 6000 = 54000 host earnings in cents
Guest fee = round(54000 × 0.10) = 5400
Charge = refund = 59400 EUR cents; host payable after cancellation = 0
```
