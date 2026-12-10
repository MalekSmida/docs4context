---
definition: Defines the company promise, intended customers, strategic bets and evidence for investment.
created: 2026-11-30
updated: 2026-12-01
---

# Company Vision & Strategy Memo

## Opportunity

### Definition

Which market is underserved, and what job do its customers need to accomplish?

### Content

A guest books a home for fixed dates and bears the cost of uncertainty if the host cancels. An independent host needs a dependable calendar and an understandable payout. A successful marketplace must account for both sides of the same stay, including when no stay takes place.

## Vision and target customer

### Definition

What long-term outcome is the company pursuing, and which customers will it serve?

### Content

A guest should know which home is reserved, what they paid and what to do if the stay falls through. A host should know which nights they have committed and when earnings become payable. Each reservation covers one home and settles in EUR. Independent hosts share infrastructure. The Harbor Homes agreement adds dedicated storage for a property manager while preserving the same guest booking rules. [Tenant agreement](<../legal/Terms of Service (ToS).md#price-payment-and-delivery>)

## Ecosystem

### Definition

Who creates, distributes and receives value?

### Content

```mermaid
flowchart LR
  Host -->|Approved home and available nights| Market[fakebnb]
  Guest -->|Dates and payment authorization| Market
  Market -->|Charge or refund instruction| Processor
  Processor -->|Settlement evidence| Market
  Market -->|Reservation and receipt| Guest
  Market -->|Calendar and eligible earnings| Host
```

## Strategic horizons

### Definition

What is each investment betting on, what evidence supports it, and over what time horizon?

### Content

| Horizon | Bet | Evidence |
| --- | --- | --- |
| In operation | Make one listing-night sellable to one guest at a time. | [Guest booking](<../product/capabilities/Capability Specification - Guest booking.md>) |
| Committed evaluation | Measure whether clearer receipts reduce avoidable support contacts. | [Experiment report](<../data/experiments/Experiment Report - Refund visibility.md>) |
| Investigation | Evaluate another settlement currency when Finance can reconcile each currency independently. | [Product roadmap](<../product/Product Roadmap.md>) |

## Risks and measures

### Definition

What is the leading risk, and which measure will guide investment?

### Content

A quicker rebooking experience can mask an outstanding financial obligation. Review the age of unsettled refunds alongside replacement bookings. For BKG-1042, success requires explaining the €594 return and verifying zero host transfers. [Product choices](<../product/Product Strategy.md>) · [Financial evidence](<../platform/runbooks/Operator Runbook - Booking reconciliation.md>)
