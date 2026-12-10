---
definition: Reviews a customer-impacting incident, covering its impact, timeline, causes, response and corrective actions.
created: 2026-11-30
updated: 2026-12-01
---

# Incident Postmortem - Delayed refunds

## Summary and impact

### Definition

How many customers were affected, for how long, and what symptoms did they observe?

### Content

On 12 May 2026, 18 host-cancelled bookings waited more than ten minutes for refund submission. Booking cancellation and rebooking remained available. The oldest instruction waited 24 minutes. Finance found zero duplicate movements and zero host payouts for the cohort.

## Timeline

### Definition

In what order did detection, mitigation and verified recovery occur?

### Content

```mermaid
timeline
  title May 12 refund delay in UTC
  1400 : Processor throttled refund requests
  1411 : Oldest-age alert paged Payments
  1415 : Worker concurrency reduced
  1424 : Oldest delayed submission acknowledged
  1500 : Finance matched the affected cohort
```

## Root cause analysis (RCA) and contributing factors

### Definition

What evidence connects the fault to the customer impact?

### Content

```mermaid
flowchart LR
  Throttle[Processor rate limit] --> Burst[Concurrent retries] --> Queue[Oldest instructions waited] --> Late[Guests remained pending]
```

## Response and lessons

### Definition

Which response actions helped, and where did detection or coordination lag?

### Content

The duty engineer limited retries and checked existing keys before resuming. Support could confirm that rebooking remained open. The initial dashboard showed completed submissions only, so Finance had to query outstanding obligations to count affected guests.

## Corrective actions

### Definition

Who owns each corrective action, when is it due, and how can completion be verified?

### Content

| Action | Owner | Due date | Verification |
| --- | --- | --- | --- |
| Include unsubmitted obligations in age chart | Analytics | 2026-05-19 | An intentionally stalled fixture raises the visible backlog. |
| Rehearse provider throttling | Payments | 2026-05-22 | All held instructions reconcile once after recovery. |
