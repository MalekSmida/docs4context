---
definition: Defines backup and restoration procedures for owned state or services.
created: 2026-11-28
updated: 2026-12-10
---

# Backup and Recovery Plan

## Recovery time objective (RTO) and recovery point objective (RPO)

### Definition

What are the recovery time and recovery point targets?

### Content

| Service | RTO | RPO |
| --- | --- | --- |
| Booking and payment ledger | 60 minutes | 5 minutes |
| Search projection | 4 hours | Rebuild from approved listing revisions. |

## Backups

### Definition

What is backed up, how often, and for how long?

### Content

| Asset | Frequency | Retention |
| --- | --- | --- |
| Ledger | Daily base backup and continuous log archive | 30 days encrypted. |
| Approved listing content | Daily snapshot | 30 days. |
| PM-07 ledger and approved listing snapshots | Dedicated EU vault, daily base backup and continuous ledger log archive | 30 days under the dedicated key. |
| Deletion and withdrawal register | Persist each accepted request independently of the restored placement | Retain enforced markers through expiry of affected backups and replay sources. |

## Activation and notification

### Definition

Who declares a recovery, on which criteria, and who is notified?

### Content

```mermaid
flowchart TD
    loss[Ledger or listing store is unavailable or corrupted] --> repair{Can the primary be repaired within the recovery time objective?}
    repair -->|Yes| incident[Repair in place under Incident Response]
    repair -->|No| declare[Platform on-call lead declares a recovery]
    declare --> notify[Notify Payments, Finance and Support]
    notify --> tenant{Does it affect the PM-07 dedicated placement?}
    tenant -->|Yes| fence[Fence PM-07 and notify its account owner and Privacy]
    tenant -->|No| start[Start the recovery procedure]
    fence --> start
```

Payments disables outbound payments as soon as a recovery is declared. Support receives the expected recovery point so it can tell guests which recent bookings are being reconciled.

## Recovery

### Definition

How is service restored or failed over?

### Content

1. Restore the primary to an isolated environment at the selected recovery point.
2. Disable outbound payments until processor movements since that point have been matched.
3. Replay verified receipts and rebuild search inventory. Open writes after Finance approves outstanding exceptions.

For a PM-07 recovery, verify the destination placement and key before decrypting. Block serving and outbound traffic, restore to the recovery point, then apply all later deletion markers from the independent register. Rebuild search from the sanitized state and reconcile intervening holds and processor movements before routing traffic back. If either the deletion watermark or authoritative inventory is uncertain, keep PM-07 fenced and continue serving unaffected placements.

## Reconstitution

### Definition

How are restored data and functions validated, and how does the service return to normal operation?

### Content

- No overlapping confirmed nights.
- Every cancelled paid booking has a refund obligation and a blocked payout.
- Provider movement totals match restored ledger entries by currency.
- In a DEL-88 restore, a PM-07 credential can inspect the isolated target. A pooled credential is denied. The former profile and withdrawn listing stay absent after replay. Finance can still reconcile the restricted transaction references. [Lifecycle verification](<../data/Data Lifecycle.md#copies-and-exceptions>)

## Last exercise

### Definition

What did the latest exercise demonstrate, and what evidence is still missing?

### Content

In the fictional 2026-05-20 exercise, the team restored the ledger in 42 minutes to a point three minutes before interruption. One callback arrived during the gap. Matching its existing provider event ID restored the settlement without a second transfer.
