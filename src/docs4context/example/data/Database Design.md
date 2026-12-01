---
definition: Describes stored entities, their relationships, and integrity constraints.
created: 2026-11-28
updated: 2026-12-01
---

# Database Design

## Entity–relationship diagram (ERD) or document schema

### Definition

How are relational entities connected, or how are records typed in another kind of store?

### Content

For booking BKG-1042, the four reserved nights belong to one listing. Its charge can have one refund, and that refund can receive several distinct processor events. Releasing the nights leaves the booking and its financial history intact.

```mermaid
erDiagram
  LISTING ||--o{ BOOKING : reserves
  GUEST ||--o{ BOOKING : buys
  GUEST ||--o{ CHECKOUT_REQUEST : initiates
  CHECKOUT_REQUEST |o--o| BOOKING : obtains
  LISTING ||--o{ CALENDAR_OUTBOX : publishes
  CALENDAR_OUTBOX {
    string listing_id PK,FK
    date stay_date PK
    int revision PK
    int available
  }
  BOOKING ||--o{ RESERVED_NIGHT : claims
  LISTING ||--o{ RESERVED_NIGHT : supplies
  BOOKING {
    string booking_id PK
    string listing_id FK
    string guest_id FK
    string status
  }
  RESERVED_NIGHT {
    string listing_id PK,FK
    date stay_date PK
    string booking_id FK
  }
  BOOKING ||--o| CHARGE : captures
  CHARGE ||--o| REFUND : reverses
  BOOKING ||--o| PAYOUT : earns
  REFUND ||--o{ PROVIDER_EVENT : receives
  CHARGE {
    string charge_id PK
    string booking_id FK,UK
    int amount_minor
    string currency
  }
  PROVIDER_EVENT {
    string event_id PK
    string refund_id FK
  }
  REFUND {
    string refund_id PK
    string charge_id FK,UK
    int amount_minor
    string currency
    string status
  }
```

## Storage

### Definition

What is each store for, and who owns it?

### Content

| Store | Purpose | Owner |
| --- | --- | --- |
| Pooled PostgreSQL primary | Transactional inventory for independent listings including LST-17. Tenant policy and resource checks restrict private rows. | Marketplace Engineering |
| Dedicated PM-07 primary | Same booking schema on a separate EU database and key. LST-88 claims, checkout results and the outbox commit here. | Marketplace Engineering and Platform |
| Public search index and query cache | Rebuildable date-level projection. Query results expire after five seconds and are invalidated when availability changes. | Discovery Engineering |
| Statement archive | Immutable daily processor settlement export | Finance Operations |

## Integrity

### Definition

Which keys, uniqueness rules and consistency constraints apply? Which writes share a transaction, and what do concurrent writers observe?

### Content

| Key | Constraint |
| --- | --- |
| Listing-night | The primary key is the pair (listing_id, stay_date). A second checkout that overlaps even one night must roll back its whole claim before charging the guest. |
| Refund | Each charge_id appears at most once in refunds. The refund must match its charge on (charge_id, amount_minor, currency). For BKG-1042, EUR 594.00 succeeds once. EUR 540.00 and a second EUR 594.00 refund both fail. |
| Provider event | The processor event ID is the primary key. Repeated delivery of the same settlement event leaves one receipt. |
| Payout | Cancellation before check-in writes a block in the transaction evaluating payout eligibility. |
| Checkout retry | In the owning placement, the guest and checkout key identify one request. Compare the saved input fingerprint before returning its original outcome. |
| Calendar revision | Unique per listing, stay date and revision. Hold acquisition, expiry and release each publish the new absolute availability in the same transaction as the change. |

## Access patterns

### Definition

How does the physical design support important queries?

### Content

| Query | Physical design |
| --- | --- |
| Find guest receipt | Index booking guest ID and booking ID. |
| Old pending refunds | Partial index on creation time for unsettled refund instructions. |
| Reconcile SET-1042 | Unique processor event ID and index on refund ID. |
| Holiday hold on LST-88 | Resolve the listing to PM-07, insert nights in date order, and let the unique index arbitrate concurrent attempts. An index replica may lag and cannot grant a hold. |
| Projector recovery | Read the ordered calendar revisions for the affected listing-night from the outbox during its seven-day replay window. Beyond that window rebuild from a consistent primary snapshot and resume at its watermark. |

## Schema and migrations

### Definition

Where are the authoritative schema and migrations?

### Content

The following SQL excerpt implements the night-claim and full-refund constraints shown above. The [Test Plan](<../engineering/Test Plan.md#coverage>) describes the overlapping-checkout case. The [Data Dictionary](<Data Dictionary.md>) defines the financial units.

```sql
CREATE TABLE listing (
    listing_id TEXT PRIMARY KEY NOT NULL
);
CREATE TABLE booking (
    booking_id TEXT PRIMARY KEY NOT NULL,
    listing_id TEXT NOT NULL REFERENCES listing,
    status TEXT NOT NULL CHECK (status IN ('held','confirmed','checked_in','cancelled','expired')),
    UNIQUE (listing_id, booking_id)
);
CREATE TABLE reserved_night (
    listing_id TEXT NOT NULL,
    stay_date DATE NOT NULL,
    booking_id TEXT NOT NULL,
    PRIMARY KEY (listing_id, stay_date),
    FOREIGN KEY (listing_id, booking_id) REFERENCES booking(listing_id, booking_id)
);
CREATE TABLE charge (
    charge_id TEXT PRIMARY KEY NOT NULL,
    booking_id TEXT UNIQUE NOT NULL REFERENCES booking,
    amount_minor INTEGER NOT NULL CHECK (amount_minor > 0),
    currency TEXT NOT NULL CHECK (currency = 'EUR'),
    UNIQUE (charge_id, amount_minor, currency)
);
CREATE TABLE refund (
    refund_id TEXT PRIMARY KEY NOT NULL,
    charge_id TEXT NOT NULL UNIQUE,
    amount_minor INTEGER NOT NULL,
    currency TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('pending','settled')),
    created_at TIMESTAMP NOT NULL,
    FOREIGN KEY (charge_id, amount_minor, currency)
        REFERENCES charge(charge_id, amount_minor, currency)
);
CREATE INDEX pending_refunds ON refund(created_at) WHERE status = 'pending';
CREATE TABLE checkout_request (
    guest_id TEXT NOT NULL,
    checkout_key TEXT NOT NULL,
    input_fingerprint TEXT NOT NULL,
    outcome TEXT NOT NULL CHECK (outcome IN ('held', 'dates_unavailable')),
    booking_id TEXT UNIQUE REFERENCES booking,
    hold_expires_at TIMESTAMP WITH TIME ZONE,
    PRIMARY KEY (guest_id, checkout_key),
    CHECK ((outcome = 'held' AND booking_id IS NOT NULL AND hold_expires_at IS NOT NULL)
        OR (outcome = 'dates_unavailable' AND booking_id IS NULL AND hold_expires_at IS NULL))
);
CREATE TABLE listing_calendar (
    listing_id TEXT NOT NULL REFERENCES listing,
    stay_date DATE NOT NULL,
    current_revision INTEGER NOT NULL CHECK (current_revision >= 0),
    PRIMARY KEY (listing_id, stay_date)
);
CREATE TABLE calendar_outbox (
    listing_id TEXT NOT NULL REFERENCES listing,
    stay_date DATE NOT NULL,
    revision INTEGER NOT NULL CHECK (revision > 0),
    available INTEGER NOT NULL CHECK (available IN (0, 1)),
    PRIMARY KEY (listing_id, stay_date, revision),
    FOREIGN KEY (listing_id, stay_date) REFERENCES listing_calendar(listing_id, stay_date)
);
```

Claim every night of a stay in one transaction. If one insert conflicts, roll back every night claimed by that attempt before calling the processor. On host cancellation, serialize against check-in and commit cancellation, released nights, blocked payout, pending refund and the outbox together. Deploy nullable settlement fields before new readers, backfill from verified receipts and then tighten constraints.

This excerpt covers keys inside a single placement. The placement directory, production row policies and key management are described in [Tenant Architecture](<../engineering/architecture/Tenant Architecture.md>). Keep a calendar row for each offered night after its hold is released. In the same transaction as each change, lock that row, increment its revision and insert the absolute availability into the outbox. The revision survives expiry of the seven-day replay log. Put the attempted claims inside a savepoint. On a date conflict, undo the tentative booking, all its night claims and outbox writes, then commit only the losing checkout result. A retry can return the same conflict without charging. Concurrent retries with the same guest and key may race to insert the checkout result. On a key collision, roll back the competing transaction and read the committed result. Verify the fingerprint and return the stored deadline even when the original response was lost.
