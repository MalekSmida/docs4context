---
definition: Documents credential handling and audit records for sensitive operations.
created: 2026-11-28
updated: 2026-12-01
---

# Secrets and Audit

## Credential classes

### Definition

Who owns each credential, and where is its storage location documented?

### Content

| Class | Owner | Storage reference |
| --- | --- | --- |
| Processor API key | Payments on-call | Production secret store, scoped to payment operations. |
| Callback signing secret | Payments Engineering | Separate inbound verifier secret with rotation window. |
| PM-07 database and backup key | Platform key administrator | Dedicated EU key and vault policy. Restore identity may decrypt only into the approved PM-07 recovery target. |

## Rotation and revocation

### Definition

How are credentials replaced or invalidated?

### Content

1. Provision a replacement in the same environment.
2. Accept the old and new signing key during provider cutover and verify a signed test receipt.
3. Revoke the old key, observe acceptance rates, and attach the change record.

## Audited actions

### Definition

Which event records each audited action, and where is the event sent?

### Content

| Action | Event | Destination |
| --- | --- | --- |
| Cancel paid stay | booking.cancelled | Restricted booking audit stream. |
| Inspect guest financial history | case.booking_read | Staff audit store. |
| Apply settlement | refund.settled | Ledger audit trail. |
| Apply deletion or suppress publication | privacy.deletion_applied | Restricted case records the opaque case ID, placement, affected store, revision and verification time. |
| Restore dedicated backup | placement.restore_verified | Record the key reference, recovery target, deletion watermark and approver before enabling traffic. |

## Audit access and retention

### Definition

Who can read audit data, and how long is it retained?

### Content

| Control | Policy |
| --- | --- |
| Access | Read access requires an active review or incident and is logged. |
| Retention | Keep operational audit logs for 90 days. The finance ledger follows the separate transaction schedule. |
