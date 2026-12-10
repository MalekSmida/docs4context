---
definition: Defines how a suspected security compromise is declared, contained, investigated and communicated.
created: 2026-11-30
updated: 2026-12-10
---

# Incident Response Plan (IRP)

## Structure and responsibilities

### Definition

How is the response capability organized, who holds each role, and which observations activate it?

### Content

Activate security incident response when an unauthorized booking read, unexpected financial mutation or exposed payment credential is suspected. Security leads the investigation, Payments preserves ledger evidence and Privacy reviews affected people.

## Reportable incidents

### Definition

Which events count as reportable incidents, and to whom is each reported?

### Content

| Incident | Criterion | Reported to |
| --- | --- | --- |
| Unauthorized booking read | An account or grant read a booking it does not own. | Privacy, which decides whether to notify the affected people and the supervisory authority |
| Unexpected financial mutation | A charge, refund or payout changed without a matching instruction. | Payments and Finance |
| Exposed payment credential | A processor key or token appears outside its store. | Security and the payment processor |

## Containment and investigation

### Definition

In what order should responders act and preserve evidence?

### Content

```mermaid
flowchart TD
    suspect[Suspected incident] --> record[Open a restricted incident record and identify the environment]
    record --> revoke[Revoke affected grants or credentials and preserve immutable logs]
    revoke --> scope[Scope access by account, booking, time and recorded action]
    scope --> money{Financial movements affected?}
    money -->|Yes| reconcile[Reconcile the movements with Finance]
    money -->|No| restore[Restore approved access and verify monitoring]
    reconcile --> restore
    restore --> evidence[Record containment evidence]
```

1. Open a restricted incident record and identify the affected environment.
2. Revoke affected grants or credentials while preserving immutable logs.
3. Scope access by account, booking, time and recorded action. Reconcile financial movements with Finance.
4. Restore approved access, verify monitoring and record containment evidence.

## Information sharing

### Definition

Who approves and sends notifications, and which information is shared with customers, regulators and partners?

### Content

Support receives a case-specific response approved by the incident lead. Privacy owns communication decisions and records their basis.

## Metrics and review

### Definition

Which measures show how well the response capability works, and who reviews and approves the plan?

### Content

Security measures the time from detection to containment and reviews the access controls that permitted the incident. The security lead approves this plan each year and after every activation.
