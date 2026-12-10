---
definition: Documents external dependencies, exchanged data, and failure behavior.
created: 2026-11-28
updated: 2026-12-10
---

# External Integrations

## Dependencies

### Definition

Which external providers are used, for what purpose, and who owns each relationship?

### Content

```mermaid
flowchart LR
    guest[Guest] --> fakebnb[fakebnb marketplace]
    host[Host] --> fakebnb
    fakebnb -->|charges, refunds and payouts| processor[Payment processor]
    processor -->|settlement callbacks and statements| fakebnb
    fakebnb -->|booking and cancellation receipts| notify[Notification service]
    fakebnb -->|approved photos and purge requests| cdn[Media CDN]
    cdn -->|purge acknowledgements| fakebnb
```

| Provider | Purpose | Owner |
| --- | --- | --- |
| Payment processor | Capture guest charges, return refunds and issue host payouts | Payments Engineering |
| Notification service | Send booking and cancellation receipts | Marketplace Operations |
| Media CDN | Distribute approved public listing photos and acknowledge purges | Discovery Engineering |

## Data exchanged

### Definition

What information is exchanged in each direction?

### Content

| Data | Direction |
| --- | --- |
| Payment token, charge amount, currency and stable key | Outbound to processor |
| Signed receipt with amount, movement reference and settlement time | Inbound to verified handler |
| Guest delivery address and booking reference | Outbound for transactional mail |
| Approved versioned photo and object key | Outbound from the public media origin to the CDN. Private booking receipts and addresses bypass this path. |

## Authentication

### Definition

How does each integration authenticate, and where are its credentials referenced?

### Content

| Mechanism | Reference |
| --- | --- |
| Scoped processor credentials and callback signing keys | [Rotation and audit](<../../security/Secrets and Audit.md>) |
| Notification worker identity | [Access control](<../../security/Identity and Access Management (IAM).md>) |

## Degraded behavior

### Definition

How does each dependency failure affect customers?

### Content

| Dependency | Customer impact |
| --- | --- |
| Processor unavailable | Checkout cannot confirm new paid stays. Existing cancellation remains visible with a pending refund. |
| Notification delayed | Guests can open the same receipt in Trips. |
| CDN purge unacknowledged | Keep the origin withdrawal in force and follow up with the provider. Keep the privacy case open until old copies have expired or removal is verified. |

## Contracts

### Definition

Which interfaces and terms govern the integration?

### Content

[Cancellation API](<api-specifications/Application Programming Interface (API) Specification - Booking.md>) · [Event payloads](<Events and Messaging.md>)

The processor supplies daily itemized movements with stable reference, amount and currency. Finance matches each to a booking before closing the day. An aggregate total cannot establish which guest was refunded. [Statement reconciliation](<../../platform/runbooks/Operator Runbook - Booking reconciliation.md>)
