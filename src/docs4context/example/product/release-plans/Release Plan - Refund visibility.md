---
definition: Coordinates the scope, audience, milestones and decision gates of a customer-facing release.
created: 2026-11-30
updated: 2026-12-01
---

# Release Plan - Refund visibility

## Scope and audience

### Definition

What is included in this release, and which customers are eligible?

### Content

Product approved receipt 1.1 for the controlled pilot on 21 May 2026 after Support verified the guest and case views. It applies to pre-check-in host cancellations of paid EUR stays in the pilot cohort. The recorded disposition covers pilot entry. Wider exposure depends on reconciliation and the 28-day contact review. [Release Notes](<../../engineering/Release Notes.md>) · [Experiment Report](<../../data/experiments/Experiment Report - Refund visibility.md>)

## Milestones

### Definition

What are the delivery milestones, and how do they depend on one another?

### Content

```mermaid
gantt
  title Refund visibility pilot
  dateFormat YYYY-MM-DD
  section Verification
  Receipt and case review :a, 2026-05-18, 3d
  Guest pilot :b, after a, 7d
  Follow-up assessment :after b, 28d
```

## Gates and recovery

### Definition

Who decides whether to expand, pause or roll back?

### Content

| Gate | Owner | Criterion |
| --- | --- | --- |
| Pilot entry | Support lead | Explain pending and settled accurately using the reference booking. |
| Expansion | Product and Payments | Verify no payout release or duplicate refund and review full-window contact rate. |
| Rollback | Release lead | Restore prior presentation if status diverges. Keep financial instructions intact. |
