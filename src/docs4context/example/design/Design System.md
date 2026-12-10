---
definition: Defines the shared foundations, components and usage rules of the product interface.
created: 2026-11-30
updated: 2026-12-01
---

# Design System

## Foundations

### Definition

Which visual and interaction principles apply across designs?

### Content

Use durable text labels for financial states. Pair the booking label “Cancelled” with a distinct refund label and render currency from integer minor units using the guest locale. Announce meaningful receipt changes to assistive technology.

## Components and states

### Definition

Which components can be reused, and how do they behave across states?

### Content

| Component | State | Behavior |
| --- | --- | --- |
| Booking status | Cancelled | Retain dates and receipt history. |
| Refund badge | Pending | Display original destination and last update in text. |
| Refund badge | Settled | Display settlement reference. Keep bank posting time qualified. |
| Rebook action | Enabled | Open a fresh availability search without altering the original refund. |

## Usage and examples

### Definition

Where is the authoritative component example or design artifact?

### Content

[Trip interactions](<User Experience (UX) Design Specification.md>) · [Keyboard and status announcement audit](<accessibility-audits/Accessibility Audit - Refund status.md>)

## Content and localization guidelines

### Definition

Which terms are used, who owns translation, and how does behavior vary by locale or when content is missing?

### Content

Content Design owns the distinction between “refund submitted” and “refund settled”. Translators preserve that difference and leave booking and processor references unchanged. Render EUR amounts using the visitor’s locale from integer minor units. If a translation is missing, use the reviewed default-language label and record the missing key before release. Verify both the visual badge and its screen-reader announcement.
