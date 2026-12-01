---
definition: Defines the fields and values shared by data producers and consumers.
created: 2026-11-28
updated: 2026-12-01
---

# Data Dictionary

## Datasets

### Definition

Which datasets exist, and who owns them?

### Content

| Dataset | Owner |
| --- | --- |
| Booking ledger | Marketplace Engineering owns captured totals and eligibility. |
| Refund instructions | Payments Engineering owns submission attempts and settlement receipts. |
| Statement matches | Finance owns daily matching exceptions. |

## Fields

### Definition

What does each field mean, what are its type and unit, and can it be null?

### Content

| Field | Meaning | Type | Unit | Nullable |
| --- | --- | --- | --- | --- |
| booking_id | Immutable marketplace booking reference | string | booking | no |
| amount_minor | Captured or refunded amount in currency minor units | integer | euro cents | no |
| settled_at | Time of verified settlement event | UTC timestamp | instant | yes, until confirmation |
| provider_reference | Statement reference assigned by processor | string | movement | yes, before receipt |

## Enumerations

### Definition

What does each enumerated value mean?

### Content

| Value | Meaning |
| --- | --- |
| pending | Refund obligation exists and settlement evidence is outstanding. |
| settled | Verified settlement receipt has been applied. |
| blocked | Host payout cannot be released on this booking. |

## Derivations

### Definition

How are calculated field values derived?

### Content

```text
BKG-1042: 4 × 12000 + 6000 = 54000 host earnings in cents
Guest fee = round(54000 × 0.10) = 5400
Charge = refund = 59400 EUR cents; host payable after cancellation = 0
```
