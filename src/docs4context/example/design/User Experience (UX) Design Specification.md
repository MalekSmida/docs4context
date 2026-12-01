---
definition: Documents the graphical interface owned by the product.
created: 2026-11-28
updated: 2026-12-01
---

# User Experience (UX) Design Specification

## Navigation

### Definition

How do users reach the principal screens?

### Content

```mermaid
flowchart TD
  Search --> Listing --> Checkout --> Trip
  Trip --> Refund[Refund details]
  Trip --> Rebook[Find another home]
  Host[Host dashboard] --> Cancel[Confirm cancellation]
```

## Principal screens

### Definition

Which wireframe or prototype defines the interface?

### Content

![Trip receipt showing cancelled stay, pending €594 refund and replacement search](<wireframes/Wireframe - Trip receipt.svg>)

Read the screen from top to bottom. Booking status describes the stay. The payment panel groups amount, destination, reference and last verified status. The action below it starts a separate checkout. Keep all three visible when the processor is slow. [Accessible status behavior](<accessibility-audits/Accessibility Audit - Refund status.md>)

## Interaction states

### Definition

What does the user see in each interaction state?

### Content

| State | Behavior |
| --- | --- |
| Cancelled, pending | Display original amount, payment destination and last status update. Keep rebooking available. |
| Settled | Display refund reference and settlement date. |
| Retrieval failure | Keep the last known status with its timestamp and offer Support. |

## Design system

### Definition

Which design patterns do these screens use?

### Content

[Status labels and components](<Design System.md>)

## Accessibility and limitations

### Definition

Which accessibility requirements apply, and what evidence supports the assessment?

### Content

| Requirement | Evidence |
| --- | --- |
| Keyboard operation | Review cancellation, confirm, and return focus to the booking status. [Audit](<accessibility-audits/Accessibility Audit - Refund status.md>) |
| Live updates | Announce settlement once and retain text after refresh. |
