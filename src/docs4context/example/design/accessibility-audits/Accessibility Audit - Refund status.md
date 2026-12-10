---
definition: Documents accessibility audit for designers reviewing accessibility evidence.
created: 2026-11-30
updated: 2026-12-01
---

# Accessibility Audit - Refund status

## Scope and method

### Definition

Which user tasks were assessed, in what environment, and by what method?

### Content

Test the paid booking receipt, host confirmation dialog and guest replacement action with keyboard navigation, zoom and a screen reader. Exercise both pending and settlement updates.

## Findings

### Definition

What barriers were observed, who was affected, and how severe were they?

### Content

| Finding | Impact | Priority |
| --- | --- | --- |
| Status changed through color alone in prototype | A guest could miss that the refund settled | High |
| Focus moved to the page top when the dialog closed | Keyboard users lost their booking context | Medium |

## Remediation and retest

### Definition

Who owns each correction, and how will it be verified?

### Content

Add persistent status text and announce a single change from pending to settled. Return focus to the booking summary on dialog close. The pilot retest uses the same booking twice to check that a duplicate callback produces one announcement.
