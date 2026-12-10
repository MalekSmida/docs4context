---
definition: Records a reported software defect, the observed evidence, its disposition and verification.
created: 2026-11-30
updated: 2026-12-01
---

# Defect Report - Receipt status after refresh

## Context and impact

### Definition

Which version and environment are affected, what was observed, and how are customers affected?

### Content

On the staging release candidate a guest refreshed the receipt immediately after the settlement callback for BKG-1042. One browser displayed Pending after a read of the ledger reported settled. The finding concerns the receipt display. The observed charge and refund both remained €594. Production exposure is unknown.

## Expected and observed behavior

### Definition

Under which conditions or steps did the defect appear, what result was expected, and what actually happened?

### Content

| Conditions | Expected | Observed |
| --- | --- | --- |
| Open receipt after accepted settlement SET-1042 | The receipt shows the settled refund from the current revision. | The first refresh displayed Pending. A later read displayed Settled. |
| Repeat the settlement callback | One €594 refund credit on the ledger. | One refund credit remained after replay. |

## Investigation and verification

### Definition

What is confirmed, what is still a hypothesis, who owns the finding, what was decided, and how will it be retested?

### Content

Receipt Engineering is investigating cache invalidation. The single stale read establishes a symptom only. To close the report, capture the callback revision and the revision served after refresh, confirm the receipt changes to Settled, and verify [reconciliation](<../../platform/runbooks/Operator Runbook - Booking reconciliation.md>) still finds exactly one movement. Retest pending.
