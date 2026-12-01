---
definition: Documents critical behaviors, risk coverage and how to run checks.
created: 2026-11-28
updated: 2026-12-01
---

# Test Plan

## Critical behaviors

### Definition

Which behaviors create material risk if they fail?

### Content

| Behavior | Risk |
| --- | --- |
| Exclusive listing-night hold | Two guests could pay for the same stay. |
| Atomic cancellation | A paid-out host and a fully refunded guest could coexist. |
| Settlement deduplication | A repeated callback could duplicate a ledger posting. |

## Coverage

### Definition

Which reproducible check covers each material risk, what result is expected, where is the evidence, and who owns it?

### Content

| Risk | Test | Owner | Evidence |
| --- | --- | --- | --- |
| Overlapping requests | Start two checkouts for LST-17 over the same four nights. Only one receives all four active claims and proceeds to capture. | Booking | [Composite listing-night key](<../data/Database Design.md#integrity>) |
| Duplicate cancellation | Issue the same host command twice. Expect one refund key and zero payout eligibility. | Payments | [BKG-1042 worked outcome](<../product/capabilities/Capability Specification - Host cancellation.md#examples>) |
| Late or repeated settlement | Process SET-1042 twice. Expect one €594 posting, matched to one statement movement. | Finance Engineering | [Reconciliation evidence](<../platform/runbooks/Operator Runbook - Booking reconciliation.md#success>) |
| A delayed public calendar or duplicate event sells the night twice | Pause the projector at 41. Submit CK-A and CK-B for the same LST-88 night on different connections. Allow either to win, then inspect both checkouts, night claims, outbox and provider calls. Replay the winning update twice and the older one last. | Booking and Discovery | [Runtime trace](<architecture/Runtime Interactions.md#sequence-diagram>) and [runbook pass conditions](<../platform/runbooks/Operator Runbook - Peak booking contention.md#success>) |
| A stale backup republishes a withdrawn home | Restore PM-07 in isolation from before DEL-88. Reapply the deletion marker and replay old calendar events. Verify withdrawal, restricted ledger access and denial of pooled credentials. | Platform and Privacy | [Deletion evidence](<../data/Data Lifecycle.md#copies-and-exceptions>) |

## Data and environments

### Definition

Which environments and data are used for verification?

### Content

Use the synthetic [booking case](<../product/capabilities/Capability Specification - Host cancellation.md>) in a local database. Exercise processor timeouts and signed callbacks in staging before production rollout.

## Running checks

### Definition

How are checks run, and how should their results be interpreted?

### Content

```sh
python -m unittest booking.tests.test_inventory payments.tests.test_host_cancellation
refundctl reconcile --booking BKG-1042 --statement-date 2026-05-12
```

## Coverage gaps

### Definition

Which important behaviors still lack coverage?

### Content

- Sandbox settlement confirms the processor contract. Actual bank posting time requires guest or bank evidence.
- Load tests use synthetic peaks and need comparison with holiday booking traffic.

## Operational Acceptance Testing (OAT)

### Definition

What triggers operational acceptance testing, where does it run, what counts as a pass, who verifies it, and what evidence is retained?

### Content

| Trigger | Environment | Pass condition | Verifier | Evidence |
| --- | --- | --- | --- | --- |
| Worker credential rotation | Processor sandbox | A new refund receives an acknowledgement and a replay produces one instruction. | Payments on-call | Retain the redacted acknowledgement and the matching ledger row. |
| Support ownership transfer | Staging | The receiving operator detects a stalled refund and reaches the correct escalation route. | Platform on-call | [Transition checklist](<../platform/transitions/Transition Checklist - Refund worker support.md>) |
| Holiday traffic rehearsal | Synthetic staging load for ten minutes, with a three-minute projector pause | Expected conflicts cause zero losing charges. The projector converges after duplicate delivery. The recovery gates pass on the affected placement. | Booking and Discovery | [Rehearsal figures](<../platform/Capacity and Cost.md#capacity-evidence>) |
| Dedicated-store recovery | Isolated EU restore target | Match the deletion watermark, scope the key and reconcile live claims before enabling traffic. | Platform and Privacy | [Restore and failover](<../platform/Backup and Recovery Plan.md#restore-and-failover>) |
