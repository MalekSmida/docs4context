---
definition: Documents service monitoring signals, alerts, and dashboards.
created: 2026-11-28
updated: 2026-12-10
---

# Observability

## Health signals

### Definition

Which signals indicate service health, and where are they measured?

### Content

| Signal | Meaning | Source |
| --- | --- | --- |
| Oldest unsubmitted refund | Time since eligible cancellation awaiting submission | Outbox timestamps |
| Unmatched settlement | Provider movement lacks a matching refund or amount | Daily reconciliation |
| Double-booking conflict | Hold acquisition correctly rejected overlapping dates | Booking transaction metrics |
| Calendar backlog age | Age of oldest committed event still awaiting index application or cache invalidation | Per-partition outbox and consumer checkpoints. Zero with no outstanding work. |
| Booking lock-wait p95 and connections | Distinguish normal hold conflicts from exhausted write capacity | Primary wait samples and pool gauges by placement. |
| CDN origin and query-cache misses | Determine which upstream receives additional traffic | Edge counters for public media and Search counters for date queries. |

## Dashboards, logs and traces

### Definition

How do signals travel from workloads to dashboards, logs and traces, and where can an operator find the evidence needed to diagnose service health?

### Content

```mermaid
flowchart LR
    booking[Booking service] -->|booking, refund and provider references| events[Operational events]
    worker[Refund worker] -->|submission and settlement results| events
    processor[Payment processor] -->|callbacks| worker
    events --> signals[Health signals by provider and creation cohort]
    events --> cases[Restricted case view]
    signals --> dashboard[Operations dashboard]
    signals --> alerts[Alerts]
```

[Operations dashboard](<../data/dashboards/Dashboard Specification - Refund operations.md>) groups by provider and creation cohort. Follow an individual booking using its booking, refund and provider references in the restricted case view.

## Alerts

### Definition

What triggers each alert, who is affected, who owns it, and how should they respond?

### Content

| Condition | Impact | Owner | Runbook |
| --- | --- | --- | --- |
| Oldest unsubmitted age exceeds ten minutes | Guests may wait longer for refund submission | Payments on-call | [Recover pending refunds](<runbooks/Operator Runbook - Refund submission.md>) |
| Statement mismatch | Incorrect financial reporting or payout | Finance duty | [Reconcile a booking](<runbooks/Operator Runbook - Booking reconciliation.md>) |
| Calendar backlog age above 30 seconds for two minutes | Guests may see stale dates | Discovery on-call | [Peak booking contention](<runbooks/Operator Runbook - Peak booking contention.md>) |
| Lock-wait p95 above 100 ms for two minutes | Affected placement can exhaust its hold budget | Booking on-call | [Peak booking contention](<runbooks/Operator Runbook - Peak booking contention.md>) |

## Blind spots

### Definition

Which material conditions could monitoring miss?

### Content

- Provider settlement does not establish the date a guest sees the credit in their bank account.
- Completed refunds can hide a backlog if charts show only successful events. Inspect open cohorts.
