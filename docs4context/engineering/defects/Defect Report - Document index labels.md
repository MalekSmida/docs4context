---
definition: Records a reported software defect, the observed evidence, its disposition and verification.
created: 2026-12-01
updated: 2026-12-01
---

# Defect Report

## Context and impact

### Definition

Which version and environment are affected, what was observed, and how are customers affected?

### Content

During review of the owner-based catalog, the contents index could link the right document using a label that hid its type. An author could call a PRD simply “Refund visibility”, leaving a reader unable to distinguish it from the research or design report about that subject.

## Expected and observed behavior

### Definition

Under which conditions or steps did the defect appear, what result was expected, and what actually happened?

### Content

| Conditions | Expected | Observed |
| --- | --- | --- |
| The documentation map links a singleton SAD under an abbreviated or rewritten label. | Ask for the full catalog title. | The pre-fix index check inspected the link destination, owner and state and accepted an arbitrary label. |
| A family instance is labeled with only its subject. | Ask for the generic family title followed by the subject. | The pre-fix check did not compare the visible label with the family title and filename. |

## Investigation and verification

### Definition

What is confirmed, what is still a hypothesis, who owns the finding, what was decided, and how will it be retested?

### Content

The original fix checked each map label against the catalog title and filename. The README now links directly to the [inventory](../../inventory.yaml), which identifies each page by its path. The [validator](../../../src/docs4context/validation.py) checks those paths against the documentation files.
