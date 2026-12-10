---
definition: Defines the response to incidents affecting customers of a service.
created: 2026-11-28
updated: 2026-12-10
---

# Incident Response

## Severity

### Definition

How does observed customer impact determine incident severity?

### Content

| Impact | Severity |
| --- | --- |
| Provider delay with obligations durable | SEV2 when pending age exceeds ten minutes across multiple guests. |
| Duplicate financial movement or incorrect host transfer | SEV1 and immediate Finance involvement. |

## Roles and communication

### Definition

Who handles each response role, and which channels do they use?

### Content

| Role | Channel |
| --- | --- |
| Incident lead | Operations incident channel and decision log. |
| Support lead | Case queue and guest status update. |
| Finance duty | Restricted ledger exception thread. |

## Response lifecycle

### Definition

How is an incident detected, addressed and resolved?

### Content

```mermaid
flowchart TD
    detect[Alert or support escalation] --> confirm[Confirm the affected booking cohort and the earliest unsubmitted instruction]
    confirm --> assign[Assign incident, payments and communication owners]
    assign --> freeze[Freeze unsafe replays]
    freeze --> update[Publish the next update time]
    update --> recovered{Recovery reconciles against the statement?}
    recovered -->|No| update
    recovered -->|Yes| review[Review open cases]
```

1. Confirm affected booking cohort and earliest unsubmitted instruction.
2. Assign incident, payments and communication owners. Freeze unsafe replays.
3. Publish the next update time, reconcile recovery against the statement and review open cases.

## Customer updates

### Definition

When and how do customers receive updates?

### Content

```text
14:20 UTC — Some refunds for cancelled stays are awaiting submission. Affected guests can rebook immediately. Your original refund remains recorded in Trips. Next update at 14:50 UTC.
```

## Review

### Definition

Where is the post-incident review process or record?

### Content

[Example delay review](<postmortems/Incident Postmortem - Delayed refunds.md>)
