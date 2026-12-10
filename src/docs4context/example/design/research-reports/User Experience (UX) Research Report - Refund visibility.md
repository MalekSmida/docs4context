---
definition: Reports the method, evidence, findings and recommendations of a completed user research study.
created: 2026-11-30
updated: 2026-12-01
---

# User Experience (UX) Research Report - Refund visibility

## Research question and method

### Definition

Which decision did the study address, how was it designed, and what limits does the sample impose?

### Content

Six travellers used the paid-booking cancellation prototype in individual moderated sessions. Each saw the same synthetic receipt and was asked to arrange another home.

## Findings

### Definition

What evidence supports each observed finding?

### Content

| Observation | Evidence | Implication |
| --- | --- | --- |
| Cancellation interpreted as bank credit | Four of six expected the money already in their account | Name the money status beside the booking status. |
| Replacement delayed | Three of six searched for refund timing before rebooking | Keep replacement search available on the receipt. |
| Amount easy to verify | Five of six found the €594 original total | Keep the itemized receipt visible. |

## Journey

### Definition

Which stages and participants were observed?

### Content

```mermaid
flowchart LR
  Notice[Cancellation notice] --> Receipt[Find original total] --> Uncertain[Is the refund complete?] --> Search[Choose another home]
```

## Empathy map

### Definition

What did participants say and do, and which feelings or beliefs are inferred?

### Content

| Dimension | Study note |
| --- | --- |
| Says | “Can I use that refund for the next place today?” |
| Does | Returns to Trips to inspect the original charge. |
| Needs | Clear status, payment destination and a separate rebooking action. |

## Recommendations and artifact

### Definition

Which decision does the design evidence support, and where can a reader inspect it?

### Content

[Product requirements](<../../product/prds/Product Requirements Document (PRD) - Refund visibility.md>) and the [receipt design](<../User Experience (UX) Design Specification.md>) trace the findings into acceptance cases.
