---
definition: Documents application principals, permissions, and access provisioning.
created: 2026-11-28
updated: 2026-12-01
---

# Identity and Access Management (IAM)

## Principals

### Definition

Who needs an identity, and which provider supplies it?

### Content

| Principal | Identity provider |
| --- | --- |
| Guest or host | Verified marketplace account and signed session. |
| Support agent | Staff identity provider with MFA and assigned case. |
| Payments worker | Separate service identity scoped to payment operations. |
| Property manager | Signed staff membership of the host organization, with grants for assigned listings. |
| Placement-scoped service identity | Short-lived credentials for the named pooled or dedicated database. Platform owns the mapping from workload to permitted placement. |

## Authentication (AuthN)

### Definition

How is identity verified across the participants in the exchange?

### Content

```mermaid
sequenceDiagram
  User->>Identity: Sign in
  Identity-->>API: Verified account subject
  API->>Ledger: Check booking guest or listing owner
  Ledger-->>API: Resource decision
```

## Authorization (AuthZ) and permissions

### Definition

Which actions can each actor perform on a resource?

### Content

| Actor | Resource | Action |
| --- | --- | --- |
| Guest | Own booking | Read original charge and refund status. |
| Host | Own listing and future confirmed stay | Publish revisions or request host cancellation. |
| Support | Assigned booking case | Inspect status and contact Finance. |
| Payments worker | Existing financial instruction | Submit with its stable key. |
| PM-07 manager | Assigned Harbor Homes listing | Edit LST-88 after verifying membership and listing grant. An independent host or another manager cannot read its private bookings. |
| Support agent with a PM-07 case | One booking in the dedicated store | Use a time-limited case grant and log the read. Guessing a booking reference, supplying another tenant header or closing the case gives no access. |

## Provisioning and revocation

### Definition

How is access granted and revoked?

### Content

1. Verify account ownership before assigning listing access.
2. Grant staff case access for the case duration and record the approver.
3. On closure or role removal, revoke the grant and verify that the booking view is denied.

## Emergency access

### Definition

How is emergency access obtained and controlled?

### Content

Require on-call approval, a time-limited role, and a linked incident. Review every emergency ledger read against the [audit log](<Secrets and Audit.md>).
