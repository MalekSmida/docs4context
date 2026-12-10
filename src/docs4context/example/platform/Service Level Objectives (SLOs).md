---
definition: Sets measurable reliability targets for critical user journeys and the response when an error budget is spent.
created: 2026-11-30
updated: 2026-12-10
---

# Service Level Objectives (SLOs)

## User journey and service level indicator (SLI)

### Definition

Which user operation is critical, and how is success measured?

### Content

When a host cancels a paid stay, measure elapsed time from the committed cancellation to the first confirmed processor submission. Use all eligible production cancellations, including those still waiting, so a stalled worker appears in the denominator.

For guest discovery, measure from the booking primary’s committed calendar change to applying it in the search index and invalidating affected query-cache entries. Count all committed public calendar changes in the window. A change still unapplied after five seconds is late. A correctly rejected overlapping checkout is a successful inventory decision. Duplicate confirmed nights are an integrity incident at any volume.

Each indicator is a ratio of good events to eligible events:

- Timely refund submission: eligible cancellations submitted within ten minutes / all eligible cancellations.
- Successful booking reads: successful authorized trip reads / authorized attempts.
- Calendar freshness: changes applied and invalidated within five seconds / committed public calendar changes.

## Service level objectives (SLOs) and error budget

### Definition

What is the target, over what window, and how much failure is tolerable?

### Content

| Indicator | Target | Window | Error budget |
| --- | --- | --- | --- |
| Submitted within ten minutes | 99% | Rolling 28 days | At most 1% late, or 10 out of 1,000 eligible cancellations. |
| Authorized trip reads succeeding | 99.9% | Rolling 28 days | At most 1 failed read per 1,000 attempts. |
| Calendar changes visible in search within five seconds | 99% | Rolling 28 days | Up to 100 late changes per 10,000 committed changes. |

## Review and response

### Definition

How does the team respond to sustained use of the error budget?

### Content

Payments reviews missed submissions weekly with Support. Page when oldest unsubmitted age exceeds ten minutes. Pause payment-worker rollouts during sustained budget exhaustion. Settlement and bank posting are tracked separately.

Discovery responds to sustained lag and Booking owns the authoritative write. [Capacity thresholds](<Capacity and Cost.md#scaling>) specify when to suppress date availability and when to restore it.
