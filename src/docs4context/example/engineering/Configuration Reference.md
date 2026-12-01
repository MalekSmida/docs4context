---
definition: Documents settings and how to apply and verify them.
created: 2026-11-28
updated: 2026-12-01
---

# Configuration Reference

## Sources and precedence

### Definition

In what order do configuration sources take effect?

### Content

1. Load base service configuration and validate types.
2. Apply environment-specific endpoints and thresholds.
3. Resolve scoped processor credentials at startup and log the active environment without secrets.

## Settings

### Definition

Which keys can be configured, and what are their defaults, scopes and effects?

### Content

| Key | Type | Default | Scope | Effect |
| --- | --- | --- | --- | --- |
| HOLD_MINUTES | integer | 10 | Booking service | Cancels unpaid inventory holds at expiry. |
| REFUND_ALERT_MINUTES | integer | 10 | Payments worker | Pages on oldest unsubmitted eligible refund age. |
| PROCESSOR_ENV | enum | sandbox locally | Deployment | Chooses provider credentials and endpoint together. |

## Apply and verify

### Definition

How are settings applied, and how can someone confirm the result?

### Content

1. Change staging first and simulate a delayed submission.
2. Confirm pending age and the expected alert route.
3. Apply production changes through a reviewed deployment and verify normal settlement processing.
