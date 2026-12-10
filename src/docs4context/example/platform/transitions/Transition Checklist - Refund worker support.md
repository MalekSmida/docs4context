---
definition: Records the scope, readiness evidence, exceptions and acceptance of an operational handover.
created: 2026-11-30
updated: 2026-12-01
---

# Transition Checklist - Refund worker support

## Scope and responsibilities

### Definition

Which service revision is being handed over, between which owners, with what dependencies and scope?

### Content

Payments Engineering hands the refund worker on-call rotation to Platform after the May throttling incident. Payments retains processor contract and ledger ownership. The handover covers queue monitoring, initial diagnosis and escalation for the worker revision with backlog-age monitoring.

## Readiness checks

### Definition

What evidence supports each handover check, who verified it, and what was the outcome?

### Content

| Check | Evidence | Verifier | Outcome |
| --- | --- | --- | --- |
| Find a stalled obligation before submission | [Incident corrective actions](<../postmortems/Incident Postmortem - Delayed refunds.md>) and a deliberately stalled fixture. | Receiving on-call | Backlog signal observed in rehearsal. |
| Locate settlement and escalation steps | [Refund runbook](<../runbooks/Operator Runbook - Refund submission.md>) | Platform lead | Operator located the stop condition and Payments escalation route. |

## Acceptance and exceptions

### Definition

When was the acceptance decision made, what work remains, who owns it, and when is the next review?

### Content

On May 22 the Platform lead accepted first response for the worker. Processor credential rotation stays with Payments until both teams observe a provider acknowledgement after rotation. Record that result at the next rotation before widening the support boundary.
