---
definition: Documents capacity limits, scaling decisions, and operating costs.
created: 2026-11-28
updated: 2026-12-01
---

# Capacity and Cost

## Drivers

### Definition

Which measurable factors drive the cost of each workload?

### Content

| Workload | Unit | Cost driver |
| --- | --- | --- |
| Search | Listing-date query | Cache misses and approved inventory volume. |
| Checkout | Held listing-night | Contention on popular dates. |
| Refund processing | Processor submission | Provider rate quota and retry volume. |

The fictional 1 August holiday rehearsal models ten minutes at 8,000 public photo requests/s, 2,400 date searches/s, and 120 hold attempts/s across all placements. Twenty hold attempts/s target PM-07’s LST-88. Booking and search run separate deployments so an image or search spike cannot consume the booking connection budget.

## Bottlenecks

### Definition

What resource ceilings apply, and how would reaching them affect customers?

### Content

| Limit | Effect |
| --- | --- |
| Processor throttling | New submissions wait while cancellations remain durable. |
| Ledger lock contention | Competing holds take longer and checkout conversion may fall. |
| Hot listing-night | Concurrent inserts serialize on one key. More Booking pods can add connection waits without selling an additional night. A normal dates-unavailable response is a valid business result. |
| Projector paused | The query cache may expire and reload the same stale index entry. Increasing Search replicas cannot advance the projector watermark. |

## Scaling

### Definition

What triggers scaling, which actions follow, and what limits apply?

### Content

| Trigger | Action | Ceiling |
| --- | --- | --- |
| Oldest unsubmitted age rising | Add workers within the provider rate allowance and prioritize oldest eligible work | Stop when throttling increases. |
| Search exceeds 250 requests/s per ready pod for 60 seconds | Kubernetes scales Search from four toward ten pods at 2,400 requests/s. Inspect index latency and cache hits separately. | Twelve pods. If the index is saturated, limit search traffic. |
| PM-07 checkout lock-wait p95 exceeds 100 ms for two minutes | Cap admission at the placement, return retryable 503s on overload, and keep the original checkout key. | At most 96 Booking connections per primary across all pods. Reserve 24 of 120 connections for workers, recovery and operations. |
| Oldest unprojected calendar change exceeds 30 seconds for two minutes | Page Discovery, suppress date availability for the affected partition and drain the projector backlog. | Restore availability claims after lag is below five seconds for five minutes and the sampled revisions agree. |

## Capacity evidence

### Definition

Which measurements support the capacity assumptions?

### Content

[Operations dashboard](<../data/dashboards/Dashboard Specification - Refund operations.md>) compares backlog age, submission rate and processor failures. The [delay review](<postmortems/Incident Postmortem - Delayed refunds.md>) records the affected cohort, retry limits and time to recovery.

The following are illustrative staging observations for the worked holiday peak. They supply a repeatable load profile for the reader.

| Sample | Observation | Decision |
| --- | --- | --- |
| Warm CDN and five-second query cache | 95% photo hits leave 400 origin requests/s. 75% query-cache hits leave 600 index reads/s. | Size the image origin and index against misses. If the photo hit rate falls to 80%, the origin sees 1,600 requests/s at the same guest traffic. |
| PM-07 hot date | In a two-minute overload interval the Booking connection pool reached 96 and lock-wait p95 reached 140 ms. CK-A secured the night. CK-B received a conflict with zero processor calls. | Limit admissions to that placement. Keep unrelated tenants serving and check the [runbook](<runbooks/Operator Runbook - Peak booking contention.md>). |
| Three-minute projector pause | Search still advertised revision 41 when revision 42 committed. Replay converged on 42 despite duplicates. | Measure lag from commit and verify both the index and the next uncached query before declaring recovery. |

At this ten-minute peak the warm CDN saves 4.56 million origin requests (7,600/s × 600 s). Dedicated tenancy adds a standby, backup storage and restore work even when a tenant is idle. Production rates and unit prices would be needed for a monetary forecast.
