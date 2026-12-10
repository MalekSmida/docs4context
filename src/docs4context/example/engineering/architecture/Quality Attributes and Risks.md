---
definition: Defines quality goals, trade-offs, and measurable responses.
created: 2026-11-28
updated: 2026-12-01
---

# Quality Attributes and Risks

## Quality requirements overview

### Definition

Which qualities have the greatest influence on design decisions?

### Content

- Protect guests from double charges and stranded bookings.
- Give financial operations a recoverable trail through provider outages.
- Preserve availability for search during payment delays.

## Quality scenarios

### Definition

What measurable response is expected under representative conditions?

### Content

| Stimulus | Response | Measure |
| --- | --- | --- |
| Duplicate cancellation | Return original refund | One refund per captured host-cancelled booking. |
| Payment provider unavailable | Persist obligation and display pending | Submit 99% of eligible refunds within ten minutes over 28 days. |
| Search lag | Keep checkout authoritative | Zero confirmed overlapping listing-nights. |

## Trade-offs

### Definition

Which decisions balance competing qualities?

### Content

[Refund outbox decision](<decisions/Architecture Decision Record (ADR) - 001 - Refund outbox.md>) explains why durable pending work can outlive a user session.

## Risks and technical debt

### Definition

Which risks and technical debts remain, what could each cause, and how is it mitigated?

### Content

| Risk | Consequence | Mitigation |
| --- | --- | --- |
| Late receipt | Incorrect retry could duplicate money movement | Use provider lookup and stable refund key. |
| Stale inventory projection | Search offers unavailable dates | Hold nights in the primary database before capture. |
