---
definition: Describes how tenant identities, resources, and operations are isolated.
created: 2026-11-28
updated: 2026-12-01
---

# Tenant Architecture

## Tenant identity

### Definition

How does a request identify its tenant?

### Content

The listing host controls inventory for that listing. A booking additionally links the paying guest. Every read evaluates the caller's relationship to the specific resource. A traveller who also hosts other properties retains separate permissions in the two contexts.

The tenant is the host organization. A one-home operator is a tenant with one authorized owner. Independent listing LST-17 belongs to the pooled placement. Harbor Homes manages several homes as tenant PM-07. Its contract places private reservation data, backups and the storage key in a dedicated EU placement. Guests still book only one home per stay. For LST-88, Booking resolves PM-07 from the trusted listing directory. A tenant supplied by a client cannot select a database or confer membership.

## Isolation

### Definition

Where are tenant boundaries enforced?

### Content

```mermaid
flowchart LR
  Host[Verified host or manager] --> HostGrant[Check membership and assigned listing]
  Guest[Verified traveller] --> GuestGrant[Check guest owns the booking for receipt reads]
  Case[Support with active case] --> CaseGrant[Check case covers this tenant and booking]
  HostGrant --> Directory[Resolve trusted placement]
  GuestGrant --> Directory
  CaseGrant --> Directory
  Directory -->|Independent host| Shared[(EU pooled PostgreSQL with tenant row policies)]
  Directory -->|PM-07| Private[(Dedicated EU PostgreSQL)]
  Shared -->|Approved public fields| Index[Public search projection]
  Private -->|Approved public fields| Index
  Private -->|Dedicated key| Vault[PM-07 backup vault]
```

Pooled queries bind the verified tenant to a transaction and enforce it with row-level policies. The dedicated store uses its own credential and key. Receipt reads require the booking guest or an active case grant. Creating a new hold requires a verified guest and a published listing. Guests can book across host organizations without becoming members of those organizations. A database outage returns a retryable failure for that placement. Sending its traffic to the pool could sell the same night twice and would breach Harbor Homes’ isolation agreement.

## Shared resources

### Definition

How are tenants isolated when they share resources?

### Content

| Resource | Isolation |
| --- | --- |
| Listings | Filter drafts and editing operations by host ID. |
| Booking receipts | Restrict to booking guest or authorized support case. |
| Search index | Project approved public attributes only. |
| Directory | Globally unique listing and booking references point to a single placement. Directory entries contain routing metadata only. |
| Public discovery | A listing ID, published calendar dates and approved photos may leave PM-07. Private addresses, receipt details, contact data and tenant credentials stay off the shared index and CDN. |

## Tenant lifecycle

### Definition

How are tenants created, changed and removed?

### Content

1. Verify account and payout destination before first publication.
2. On host closure, pause new inventory and resolve outstanding stays.
3. Retain restricted transaction records until the scheduled financial retention deadline.
4. For a contracted placement, provision its key, database, standby and vault. Verify a scoped restore and a denied read by an unrelated tenant before publishing its directory entry.
5. To move an existing listing, fence writes on the source, drain its outbox and copy and reconcile active night claims. Switch the directory only after verification. Resume writes on exactly one primary. A failed cutover keeps writes paused until the authoritative copy is identified.

## Cross-tenant operations

### Definition

Which controls govern privileged operations across tenants, and what evidence shows they work?

### Content

| Operation | Control | Evidence |
| --- | --- | --- |
| Refund inquiry | Require linked support case and log the read | [Audit trail](<../../security/Secrets and Audit.md>) |
| Cross-account export | Privacy operator verifies identity and redacts counterpart data | [Lifecycle](<../../data/Data Lifecycle.md>) |
| Harbor Homes case | Staff authenticate with MFA. The case grant binds the agent, PM-07 and one booking. Expiry revokes the read. | [IAM permissions](<../../security/Identity and Access Management (IAM).md>) |
| PM-07 restore | Restore into an isolated PM-07 target using its key and replay deletion records before traffic resumes. | [Recovery gates](<../../platform/Backup and Recovery Plan.md#restore-and-failover>) |
