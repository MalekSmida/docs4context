---
definition: Explains domain concepts, their responsibilities, relationships and invariants.
created: 2026-11-30
updated: 2026-12-01
---

# Domain Model

## Domain concepts and responsibilities

### Definition

What decisions does each domain concept own, and where does responsibility pass to another concept?

### Content

| Concept | Responsibility |
| --- | --- |
| Listing and inventory night | A reviewed listing revision determines what a guest can book. A hold owns a particular set of nights for ten minutes. |
| Booking | Owns stay dates and the transition from confirmation to check-in or cancellation. |
| Charge and refund | The charge preserves the agreed currency and captured total. The refund tracks the obligation to return that amount and the provider evidence received. |
| Payout | Tracks whether earnings can be released to the host. A pre-check-in host cancellation blocks release. |

## Unified Modeling Language (UML) class diagram

### Definition

Which associations and multiplicities among a bounded set of concepts explain the domain rule?

### Content

```mermaid
classDiagram
    Listing "1" --> "*" Booking : reserves
    Booking "1" --> "0..1" Charge : captures
    Charge "1" --> "0..1" Refund : reverses
    Booking "1" --> "0..1" Payout : earns
    Refund "1" --> "*" ProviderEvent : receives
```

## Business invariants

### Definition

What must remain true across operations, and which contract, storage constraint or test enforces each rule?

### Content

| Invariant | Enforcement |
| --- | --- |
| Two active reservations cannot own the same listing-night. | Claim all requested nights in one transaction. [Database Design](<../../data/Database Design.md>) |
| Repeating host cancellation returns the same refund. | Lock the booking, block the payout and record the obligation once against the charge. [Host cancellation](<../../product/capabilities/Capability Specification - Host cancellation.md>) |
| A cancelled stay can have a pending refund. | Only verified settlement advances the money state. The read model displays booking and refund independently. [Sequence diagram](<Runtime Interactions.md#sequence-diagram>) |
