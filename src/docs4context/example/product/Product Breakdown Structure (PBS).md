---
definition: Breaks the product into areas, capabilities and features, with the status, specification and owner of each feature.
created: 2026-12-10
updated: 2026-12-10
---

# Product Breakdown Structure (PBS)

## Breakdown

### Definition

Which areas make up the product, and which capabilities belong to each?

### Content

```mermaid
flowchart TD
    product[fakebnb marketplace] --> discovery[Discovery]
    product --> booking[Booking]
    product --> hosting[Hosting]
    product --> money[Payments and refunds]
    product --> support[Support]
    discovery --> search[Search by dates]
    discovery --> quote[Quoted total]
    booking --> guestbooking[Guest booking]
    hosting --> publication[Listing publication]
    hosting --> blocks[Direct booking blocks]
    hosting --> cancellation[Host cancellation]
    money --> capture[Charge capture]
    money --> refunds[Refund receipts]
    money --> payouts[Host payouts]
    support --> cases[Case view]
```

Each leaf is a capability. The matrix below lists the features inside the capabilities that have a specification.

## Feature matrix

### Definition

What is the status of each feature, which specification defines it, and who owns it?

### Content

| Area | Capability | Feature | Status | Specification | Owner |
| --- | --- | --- | --- | --- | --- |
| Booking | Guest booking | Ten-minute exclusive hold and captured quote | Shipped | [Guest booking](<capabilities/Capability Specification - Guest booking.md>) | Booking team |
| Hosting | Listing publication | Reviewed revision opens its dates to search | Shipped | [Listing publication](<capabilities/Capability Specification - Listing publication.md>) | Discovery Engineering |
| Hosting | Host cancellation | Full refund, blocked payout and released nights | Shipped | [Host cancellation](<capabilities/Capability Specification - Host cancellation.md>) | Payments Engineering |
| Hosting | Direct booking blocks | Block and release nights by reference | Proposed pilot | [Direct booking blocks](<capabilities/Capability Specification - Direct booking blocks.md>) | Host Product |
| Payments and refunds | Refund receipts | Refund reference and state on the receipt | EUR receipt pilot | [Refund receipts RFC](<../engineering/rfcs/Request for Comments (RFC) - Refund receipts.md>) | Payments Engineering |
