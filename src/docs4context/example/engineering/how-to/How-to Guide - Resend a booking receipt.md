---
definition: Guides a reader who already knows the system through one task, from prerequisites to a confirmed result.
created: 2026-12-10
updated: 2026-12-10
---

# How-to Guide - Resend a booking receipt

## Overview

### Definition

What does this guide help the reader accomplish, and when should they use another page instead?

### Content

Use this guide when a guest reports that the receipt for a confirmed stay never arrived. It resends the stored receipt and changes no booking or payment state. For a refund that has not arrived, use the [refund submission runbook](<../../platform/runbooks/Operator Runbook - Refund submission.md>) instead.

## Before you start

### Definition

Which access, tools and knowledge does the reader need first?

### Content

- A support case that names the booking reference.
- Access to the restricted case view.
- The verified contact address on the guest’s account.

## Steps

### Definition

Which steps complete the task, and what result confirms it?

### Content

1. Open the booking in the restricted case view and confirm that the stay is confirmed.
2. Compare the address in the case with the verified address on the account. Send only to the verified address.
3. Select **Resend receipt**. The notification service queues the stored receipt without regenerating it.
4. Confirm that a delivery event appears in the case timeline, then tell the guest when it was sent.

## See also

### Definition

Which pages cover related tasks or background?

### Content

[Support Playbook](<../../customer-success/Support Playbook.md>) · [External Integrations](<../interfaces/External Integrations.md>)
