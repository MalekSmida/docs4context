---
definition: Documents customer data handling and privacy or contractual controls.
created: 2026-11-28
updated: 2026-12-01
---

# Privacy and Controls

## Data classes and purposes

### Definition

Which classes of data are processed, and why?

### Content

| Data class | Purpose |
| --- | --- |
| Identity and contact | Authenticate and communicate changes to the stay. |
| Financial references | Resolve refunds and reconcile money movement. |
| Exact property address | Disclose privately for an authorized reservation. |

## Commitments

### Definition

Which commitments apply, what is their scope, and where are they recorded?

### Content

| Source | Scope |
| --- | --- |
| [Privacy notice](<Privacy Notice.md>) | Guest and host accounts. |
| [Processing schedule](<dpas/Data Processing Agreement (DPA) - Notification processor.md>) | Contracted processors handling transactional messages. |
| [Harbor Homes storage schedule](<Terms of Service (ToS).md#price-payment-and-delivery>) | PM-07 private reservations, replicas, keys and recovery copies. Approved public listing fields and authorized processor exchanges have separate scopes. |

## Controls

### Definition

Who owns each control, and what evidence supports it?

### Content

| Control | Owner | Evidence |
| --- | --- | --- |
| Case-scoped read | Support lead | [Access matrix](<../security/Identity and Access Management (IAM).md>) |
| Retention schedule | Privacy lead | [Lifecycle](<../data/Data Lifecycle.md>) |
| Dedicated placement | Platform lead | Verify a pooled credential is denied and a PM-07 backup restores only in its assigned EU target. Retain key reference and restore result. [Recovery](<../platform/Backup and Recovery Plan.md#reconstitution>) |
| Withdrawal and deletion | Privacy owner | Compare the suppression revision with search and cache results. Record the financial hold, last affected snapshot expiry and who verified each outcome. [Worked request](<../data/Data Lifecycle.md#copies-and-exceptions>) |

## Third parties and locations

### Definition

Who processes the data, and where does processing take place?

### Content

[Processing inventory](<Record of Processing Activities (RoPA).md>) identifies the approved recipient by operation. The fictional settlement and messaging processors are configured for EU processing.

## Requests and exceptions

### Definition

How are requests and exceptions handled?

### Content

1. Verify account ownership and request scope.
2. Retrieve linked records, redact counterpart private data, and explain any transaction hold.
3. Record completion and the date outstanding holds will be reviewed.

Worked case DEL-88 starts after the last stay closes. An authorized Harbor Homes manager withdraws LST-88 and requests erasure of their own former host profile. Privacy verifies both authorities. Finance documents the retained ledger fields and their review date. Privacy tells the requester which data was removed, which records remain restricted, why, and when the last recovery copy expires. Keep the case open through the outstanding verifications. [Deletion evidence](<../data/Data Lifecycle.md#copies-and-exceptions>)
