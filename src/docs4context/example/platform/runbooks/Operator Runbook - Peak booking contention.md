---
definition: Gives an operator a repeatable procedure for a recurring or urgent operation.
created: 2026-12-01
updated: 2026-12-01
---

# Operator Runbook - Peak booking contention

## Triggers

### Definition

Which observations warrant running this procedure?

### Content

- PM-07 lock-wait p95 exceeds 100 ms for two minutes, or the oldest unprojected calendar change exceeds 30 seconds for two minutes.
- Support reports competing confirmations or a charge on a checkout that never secured a hold. Treat either as an integrity incident immediately.

## Prerequisites

### Definition

What conditions and access are required before starting?

### Content

- Obtain the window, listing ID, stay dates, checkout references, placement and a case-scoped read grant. Verify the directory still routes LST-88 to PM-07.
- Read the primary, projector checkpoint and processor lookup through authorized tools. Use the [capacity profile](<../Capacity and Cost.md#capacity-evidence>) for the rehearsal load and expected ceilings.

## Procedure

### Definition

What should the operator do in order, and what should they observe at each step?

### Content

1. At the PM-07 primary, inspect active claims for the night of 15 August and the recorded checkout outcomes for the incident window. If the hold has since expired, match its original claim and release revisions. In the worked race CK-A maps to HLD-8801, CK-B to `dates_unavailable`. Inspect both checkout records and the payment lookup. CK-B must have zero payment attempts.
2. Check connection occupancy and lock-wait p95 by placement. At sustained contention cap new admissions on PM-07 and preserve retry keys. Leave other placements serving.
3. Compare the primary calendar revision, oldest unprojected event, index revision and cached response. If the lag alert fires, suppress date availability for the affected partition. Resume the projector at its acknowledged offset. A duplicate 42 or late 41 cannot reopen the night.
4. Wait for a fresh cache miss and a subsequent cache hit to agree with the latest primary revision. During the drill the held night stays unavailable at 42. If the hold expires, verify the legitimate release at 43 before accepting a visible free night.
5. Restore normal discovery after lag stays below five seconds for five minutes. Relax hold admission when lock-wait p95 stays below 100 ms for five minutes and connection headroom returns. Record the placement, interval, checkout outcomes and watermark in the incident record.

## Stop or rollback

### Definition

When should the operator stop, reverse an action or escalate?

### Content

| Observation | Action |
| --- | --- |
| Two active claims or a processor call for CK-B | Stop new holds on that placement, preserve the evidence and involve Booking and Payments. Reconcile before reopening. |
| Directory and primary disagree | Fence writes and involve Platform. Only one placement may accept the listing. |
| Replay window exhausted | Rebuild the projection from a consistent snapshot and replay after its watermark. Apply withdrawals before serving. |

## Success

### Definition

How can the operator confirm recovery?

### Content

- The guest with CK-A can inspect the original hold. CK-B sees unavailable dates, has no hold and has no processor call.
- A cached and an uncached read match the primary’s latest calendar fact. Old events and the unrelated pooled listing LST-17 do not change that fact.
- Record the five-minute recovery window and the absence of duplicate claims before normal admission resumes.

## Escalation

### Definition

Who takes over, and how can the operator reach them?

### Content

| Role | Route |
| --- | --- |
| Booking and Payments on-call | [Service ownership](<../Service Catalog.md#ownership>) for disputed claims or payment evidence. |
| Discovery and Platform on-call | [Deployment topology](<../../engineering/architecture/Deployment Topology.md>) for stalled projections, exhausted connections or incorrect placement. |

## Escalation decisions

### Definition

Which observations call for recovery, rollback or escalation?

### Content

```mermaid
flowchart TD
  Start{Two claims or unexpected charge?} -->|Yes| Fence[Fence affected writes and reconcile]
  Start -->|No| Route{Correct placement?}
  Route -->|No| Platform[Hold writes and verify directory]
  Route -->|Yes| Lag{Projection lag alert?}
  Lag -->|Yes| Replay[Suppress affected dates and recover projection]
  Lag -->|No| Lock{Sustained primary contention?}
  Lock -->|Yes| Limit[Cap placement admissions]
  Lock -->|No| Verify[Verify guest outcomes and cache freshness]
```
