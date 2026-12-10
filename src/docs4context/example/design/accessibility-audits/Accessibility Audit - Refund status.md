---
definition: Records the scope, method, findings and remediation of an accessibility evaluation.
created: 2026-11-30
updated: 2026-12-10
---

# Accessibility Audit - Refund status

## Executive summary

### Definition

What was evaluated, what is the overall result, and which barriers matter most?

### Content

The review of the refund status prototype found two barriers. A guest who cannot perceive color could miss that a refund settled, and keyboard users lost their place when the confirmation dialog closed. Both corrections are scheduled before the pilot retest. No other barrier was observed in the tasks tested.

## Scope of review

### Definition

Which pages, states and user tasks were evaluated, and against which standard and conformance target?

### Content

The review covered the paid booking receipt, the host confirmation dialog and the guest replacement action, in both the pending and the settled refund state. It evaluated them against WCAG 2.2 level AA.

## Review process

### Definition

Who evaluated it, when, in what environment, and with which methods and tools?

### Content

A designer and a support specialist tested the prototype on 2026-05-12 in a desktop browser, using keyboard navigation, 200% zoom and a screen reader. They exercised both the pending and the settlement update for the same booking.

## Results and recommended actions

### Definition

What barriers were observed, who was affected, how severe were they, and what action is recommended?

### Content

| Finding | Impact | Priority | Recommended action |
| --- | --- | --- | --- |
| Status changed through color alone in prototype | A guest could miss that the refund settled | High | Add persistent status text and announce the change once. |
| Focus moved to the page top when the dialog closed | Keyboard users lost their booking context | Medium | Return focus to the booking summary when the dialog closes. |

## Remediation and retest

### Definition

Who owns each correction, and how will it be verified?

### Content

Add persistent status text and announce a single change from pending to settled. Return focus to the booking summary on dialog close. The pilot retest uses the same booking twice to check that a duplicate callback produces one announcement.
