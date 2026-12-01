---
definition: Defines the fields and values shared by data producers and consumers.
created: 2026-11-30
updated: 2026-12-01
---

# Data Dictionary

## Datasets

### Definition

Which datasets exist, and who owns them?

### Content

| Dataset | Owner |
| --- | --- |
| Catalog and section rules | Kit maintainers |
| documentation inventory | Consumer team |

## Fields

### Definition

What does each field mean, what are its type and unit, and can it be null?

### Content

[Configuration fields](<../engineering/Configuration Reference.md#settings>) · [Inventory field validation](../../src/docs4context/omissions.py)

## Enumerations

### Definition

What does each enumerated value mean?

### Content

| Value | Meaning |
| --- | --- |
| example | Demonstrates a subject using fictional facts. |
| current | Author identifies the content as describing current behavior. |

## Derivations

### Definition

How are calculated field values derived?

### Content

The check summary counts concrete pages by their declared inventory state, each omitted file or family once, and each omitted heading once for its concrete page. For a valid inventory with two current pages in one family, one whole omitted family and the same heading omitted on both current pages, the contribution to the summary is:

```text
docs4context: structurally valid (2 current).
Marked not applicable: 1 document or document family, 2 sections of existing documents.
```

These counts describe the snapshot supplied to that run. They are computed in memory and printed on success. [Aggregation](../../src/docs4context/validation.py)
