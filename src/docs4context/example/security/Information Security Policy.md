---
definition: States which information assets are protected, the controls required, who is accountable and how exceptions are approved.
created: 2026-11-30
updated: 2026-12-01
---

# Information Security Policy

## Scope and responsibilities

### Definition

Which assets are protected, and who is accountable for them?

### Content

Marketplace Engineering protects guest bookings, Payments owns financial instruction integrity, and Support is accountable for case-scoped access. The policy applies to production, exported statements and restored copies.

## Control requirements

### Definition

Which requirements are enforceable, and what evidence demonstrates compliance?

### Content

| Asset | Requirement | Evidence |
| --- | --- | --- |
| Provider credentials | Store scoped keys separately per environment and rotate under dual review | [Secrets inventory](<Secrets and Audit.md>) |
| Booking data | Limit access by resource ownership or assigned case | [Permission matrix](<Identity and Access Management (IAM).md>) |
| Settlement ledger | Deduplicate receipts and reconcile statements | [Finance procedure](<../platform/runbooks/Operator Runbook - Booking reconciliation.md>) |

## Exceptions and review

### Definition

Who approves exceptions, and when do they expire?

### Content

Record exceptions with an accountable owner, affected data, compensating control and expiry. Security reviews active exceptions monthly and immediately after a financial or privacy incident.
