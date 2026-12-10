---
definition: Defines shared business metrics with their grain, formula, window, owner and interpretation rules.
created: 2026-11-30
updated: 2026-12-10
---

# Metrics Dictionary

## Metric definitions

### Definition

What are the grain, formula, measurement window and owner of each metric?

### Content

| Metric | Grain | Formula | Window | Owner |
| --- | --- | --- | --- | --- |
| Checkout conversion | Eligible checkout session | Sessions producing a paid confirmed booking within seven days / eligible checkout sessions | Seven days from session start | Analytics |
| Timely refund submission | One host cancellation | First acknowledged submission within ten minutes / all eligible host cancellations | Rolling 28 days | Payments |
| Guest net after cancellation | Booking and currency | Captured amount minus settled refund amount | At each settlement | Finance |
| Proposed pilot conflict-related cancellations per 100 confirmed stays | Distinct confirmed marketplace booking | 100 × bookings the host cancels before check-in due to accepting the same nights directly / all confirmed bookings in the enrolled hosts’ confirmation cohort. | Equal 30-day windows before and after each host’s activation | Product Analytics and Support |
| Proposed pilot hosts maintaining availability at day 30 | Distinct enrolled host | Enrolled hosts with a deliberate calendar correction or a dated diary check confirming accuracy in days 24–30 / all enrolled hosts. Report count and percentage. | Days 24–30 after activation | Host Research |
| Completed stays | Confirmed booking | Confirmed stays that reach check-in without a host cancellation | Calendar week | Product |
| Repeat booking rate | Guest with a completed stay | Guests who confirm another stay within 180 days / guests with a completed stay | 180 days from check-in | Product |

## Exclusions and reconciliation

### Definition

Which exclusions and checks matter when interpreting the measures?

### Content

Exclude sandbox and staff fixtures. Count each immutable session, booking or refund once at the declared grain. A pending €594 refund leaves €594 net captured until settlement. For BKG-1042 the final net is zero. [Reconciliation](<../platform/runbooks/Operator Runbook - Booking reconciliation.md>)

For the proposed host pilot, compare equal 30-day confirmation windows immediately before and after each host’s activation. Attribute each booking to the window of its confirmation and retain it in the denominator if later cancelled. Support codes the cancellation reason from the host or case record. Track unknown reasons separately and deduplicate resubmissions by booking ID. Follow open bookings through original check-in before closing the comparison. For host maintenance, day 1 starts at activation. Count each host once, keep dropouts in the denominator and exclude passive logins and automatic updates from the numerator. A zero denominator yields an undefined rate. [Worked calculation and pending outcomes](<experiments/Experiment Report - Host calendar pilot.md>)
