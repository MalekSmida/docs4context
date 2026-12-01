---
definition: Traces data from collection through processing, retention, and deletion.
created: 2026-11-28
updated: 2026-12-01
---

# Data Lifecycle

## Sources and destinations

### Definition

Where is information collected and stored, and which boundaries does it cross?

### Content

```mermaid
flowchart LR
  Guest --> Booking[Booking ledger] --> Processor
  Processor --> Receipts[Settlement receipts] --> Finance[Statement matching]
  Booking --> Metrics[Deidentified metrics]
```

## Processing

### Definition

What is each processing stage for, and who owns it?

### Content

| Stage | Purpose | Owner |
| --- | --- | --- |
| Capture | Preserve agreed dates and price | Marketplace Engineering |
| Settlement | Match provider movement to the original charge and refund | Finance |
| Analytics | Count checkout outcomes using pseudonymous session IDs | Analytics |

## Retention and deletion

### Definition

What triggers retention or deletion, after how long, and with what action?

### Content

| Trigger | Period | Action |
| --- | --- | --- |
| Booking closure | Five years under the fictional finance policy | Purge identifiable transaction detail when the retention hold expires. |
| Support case closure | 90 days | Delete conversation attachments. |
| Backup creation | 30 days | Expire encrypted snapshots. |

## Export

### Definition

How can data be exported?

### Content

1. Verify the requester against the account and record the case.
2. Export their booking, charge and refund history using stable references.
3. Remove host bank details and counterpart private information before releasing the export.

## Copies and exceptions

### Definition

How are copies and exceptions to retention rules handled?

### Content

| Copy | Handling |
| --- | --- |
| Backups | Keep isolated until expiry and reapply deletion records after restore. |
| Dispute hold | Finance records the case and expiry review. Release the hold after resolution. |

For DEL-88, Platform records an opaque deletion marker outside the backup being restored. Discovery checks the withdrawal register before serving listing results, including cached results, and before applying replayed events. Keep the marker until old events and restorable copies can no longer republish the listing. It contains the listing key and disposition, with personal details held separately under case access.

```mermaid
flowchart TD
  Case[Privacy verifies DEL-88] --> Mark[Record listing withdrawal and deletion marker]
  Mark --> Store[Remove former host profile in PM-07]
  Mark --> Search[Suppress listing and remove indexed dates]
  Search --> Edge[Purge query entries and public photo copies]
  Mark --> Ledger[Restrict retained transaction fields]
  Mark --> Restore[Reapply marker on isolated restore]
  Store --> Verify[Privacy checks results and remaining deadlines]
  Edge --> Verify
  Ledger --> Verify
  Restore --> Verify
```

| Copy | Verification for DEL-88 | Accountable owner |
| --- | --- | --- |
| Live PM-07 store | Confirm the former manager can no longer sign in with that membership or retrieve the removed contact profile. Active stay and payout exceptions have already closed. | Tenant Operations |
| Index, query cache, origin and CDN | A fresh date search and a formerly cached query omit LST-88. The photo origin denies the old object and the CDN acknowledges purge. Replay an older calendar event and check it stays absent. | Discovery |
| Financial ledger | Limit access to the minimum transaction evidence for the existing five-year period after booking closure. Record its expiry separately from removal of the profile. | Finance |
| Backups | Record the last affected snapshot and its 30-day expiry. During restoration, apply the external marker before serving, rebuilding search or enabling outbound traffic. Verify expiry at the end of the window. | Platform |

Privacy records verification times and remaining retention exceptions in the restricted case. The durations are fakebnb’s fictional policy for this example.
