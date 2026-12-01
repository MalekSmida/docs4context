---
definition: Defines service ownership, objectives, and support commitments.
created: 2026-11-28
updated: 2026-12-01
---

# Service Catalog

## Ownership

### Definition

Who handles each escalation, and how can they be reached?

### Content

| Role | Escalation route |
| --- | --- |
| Booking primary | Marketplace on-call for confirmation, holds and availability. |
| Payments primary | Payments on-call for refund submission and settlement gaps. |
| Finance duty | Finance exception queue for amount or currency discrepancies. |
| Discovery primary | Search API, query cache and calendar projection lag or replay. |
| Platform primary | Kubernetes limits, placement directory, per-tenant database failover and backup vaults. |

## Critical functions

### Definition

Which functions are essential, and who owns them?

### Content

- Prevent overlapping paid stays.
- Cancel future host stays and retain refund obligations.
- Reconcile processor movements daily before releasing exceptions.

## Objectives

### Definition

Which indicators measure service levels, against which targets and over what windows?

### Content

| Indicator | Formula | Target | Window |
| --- | --- | --- | --- |
| Timely refund submission | Eligible cancellations submitted in ten minutes / all eligible cancellations | 99% | Rolling 28 days |
| Successful booking reads | Successful authorized trip reads / authorized attempts | 99.9% | Rolling 28 days |
| Calendar freshness | Changes applied and invalidated within five seconds / committed public calendar changes | 99% | Rolling 28 days |

## Customer commitments

### Definition

Which terms govern the service commitments?

### Content

[Guest terms](<../legal/Terms of Service (ToS).md>) · [Refund guidance](<../customer-success/User Guide.md>)

## Support coverage

### Definition

What does support cover, and when is it available?

### Content

| Service | Coverage |
| --- | --- |
| Booking and refund alerts | 24-hour engineering on-call. |
| Statement exceptions | Daily Finance close with incident escalation for incorrect payouts. |
