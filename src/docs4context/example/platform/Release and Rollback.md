---
definition: Describes how to package, verify, distribute, and recover a release.
created: 2026-11-28
updated: 2026-12-01
---

# Release and Rollback

## Artifacts and provenance

### Definition

Which artifacts are released, and how can their origins be traced?

### Content

| Artifact | Source | Version |
| --- | --- | --- |
| Booking API and worker images | Reviewed revision with passing concurrent-booking tests | Immutable image digest per release. |
| Database change set | Same revision as compatibility tests | Ordered migration ID. |

## Pipeline

### Definition

What stages does a release pass through, and what lets it proceed?

### Content

```mermaid
flowchart LR
  Test --> Migrate[Expand schema] --> Canary --> Replay[Check sandbox refund replay] --> Rollout --> Monitor
```

## Release and verification

### Definition

What are the deployment steps, and how does the operator know each step succeeded?

### Content

1. Deploy additive columns before new writers.
2. Send a synthetic cancellation through staging and verify the payout block and settlement.
3. Roll out a small production cohort and compare pending age, checkout errors and unbalanced ledger entries.

## Migration and compatibility

### Definition

Which compatibility constraints apply, and what migration steps are required?

### Content

| Change | Compatible versions |
| --- | --- |
| New nullable receipt fields | Old and new workers can read existing rows. |
| New event payload | v1 consumers ignore additive fields and retain the stable refund ID. |

## Recovery

### Definition

How can the operator restore a known working state?

### Content

1. Pause new rollout, leaving committed refund obligations durable.
2. Restore the previous compatible image and resume the queue using existing keys.
3. Reconcile all provider submissions spanning the rollback before closing the incident.
