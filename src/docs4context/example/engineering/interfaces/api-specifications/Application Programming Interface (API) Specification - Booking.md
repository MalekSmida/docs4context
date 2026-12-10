---
definition: Specifies a synchronous service API and its consumer contract.
created: 2026-11-30
updated: 2026-12-01
---

# Application Programming Interface (API) Specification - Booking

## Consumers and access

### Definition

Who consumes the API, and how do they authenticate?

### Content

| Consumer | Authentication |
| --- | --- |
| Host dashboard | Signed-in host session with listing ownership checked at the booking. |
| Support reader | Case-scoped read access. Money movement commands are excluded. |
| Guest checkout | Verified guest session. The server resolves the listing placement. Scope the idempotency key to the guest within that placement and bind it to the requested listing and dates. |

## Application programming interface (API) contract

### Definition

Where is the machine-readable API contract?

### Content

The [booking OpenAPI contract](<../contracts/OpenAPI Specification - Booking.yaml>) defines the cancellation response, authorization failure and check-in conflict.

The same contract defines `POST /listings/{id}/holds`. Check-in is inclusive and check-out is exclusive. Successful creation returns the hold ID and UTC expiry. The holder can proceed to payment before expiry.

## Errors and limits

### Definition

Which response does the API return for each failure condition or usage limit?

### Content

| Condition | Response |
| --- | --- |
| Different listing owner | 403, no traveller details. |
| Booking checked in | 409, contact Support for case review. |
| Repeat cancellation | 200 with the original refund reference. |
| A night is already held | 409 `dates_unavailable`. Roll back all requested nights and return no payment reference. |
| Guest repeats a previously accepted request | 200 with the original hold and deadline. An expired deadline requires a fresh checkout key to attempt a new hold. |
| The same guest reuses a key with different dates for the same listing | 409 `key_reused`. Preserve the original request. |
| Placement unavailable or commit outcome unknown | 503 `placement_unavailable`. Retry the same request and key on its owning placement. |

## Compatibility

### Definition

What compatibility guarantees do clients receive?

### Content

- Clients read refund status separately from booking status.
- Tolerate additive response fields. Preserve v1 reference and minor-unit semantics during deployments.

## Worked interaction

### Definition

What do a representative request and its response look like?

### Content

```http
POST /bookings/BKG-1042/host-cancellation HTTP/1.1

HTTP/1.1 200 OK
Content-Type: application/json

{"booking_id":"BKG-1042","status":"cancelled","refund_id":"RF-1042","refund_status":"pending","amount_minor":59400,"currency":"EUR"}
```

```http
POST /listings/LST-88/holds HTTP/1.1
Idempotency-Key: CK-A
Content-Type: application/json

{"check_in":"2026-08-15","check_out":"2026-08-16"}

HTTP/1.1 201 Created
Cache-Control: no-store

{"hold_id":"HLD-8801","expires_at":"2026-08-01T12:10:00Z"}
```

The concurrent CK-B request for those dates returns `409 {"code":"dates_unavailable"}`. Search never learns the winning guest’s identity. [Transaction ordering](<../../architecture/Runtime Interactions.md#sequence-diagram>)

## Request sequence

### Definition

How does a critical interaction cross the boundary between the client and the service?

### Content

```mermaid
sequenceDiagram
  Host->>API: Cancel booking
  API->>Ledger: Check owner and commit refund instruction
  Ledger-->>API: RF-1042
  API-->>Host: Cancelled with pending refund
```
