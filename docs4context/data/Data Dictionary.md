---
definition: Defines the fields and values shared by data producers and consumers.
created: 2026-11-30
updated: 2026-12-10
---

# Data Dictionary

## Data objects

### Definition

Which data objects exist, what does each hold, and who owns it?

### Content

| Data object | Definition | Owner |
| --- | --- | --- |
| Catalog and section rules | The packaged document types with their paths, titles, definitions, section questions and content rules, plus the ordered upgrade steps. | Kit maintainers |
| Documentation inventory | One project’s record of adopted pages with their states, and of omitted documents and sections with their reasons. | Consumer team |

## Data elements

### Definition

What does each data element mean, what are its type and unit, and can it be null?

### Content

[Configuration fields](<../engineering/Configuration Reference.md#settings>) · [Inventory field validation](../../src/docs4context/omissions.py)

## Reference data

### Definition

What does each allowed value of a classification or status mean?

### Content

| Value | Meaning |
| --- | --- |
| example | Demonstrates a subject using fictional facts. |
| current | Author identifies the content as describing current behavior. |

## Business rules

### Definition

Which rules constrain a value or derive it from others?

### Content

The check summary counts concrete pages by their declared inventory state, each omitted file or family once, and each omitted heading once for its concrete page. For a valid inventory with two current pages in one family, one whole omitted family and the same heading omitted on both current pages, the contribution to the summary is:

```text
docs4context: structurally valid (2 current).
Marked not applicable: 1 document or document family, 2 sections of existing documents.
```

These counts describe the snapshot supplied to that run. They are computed in memory and printed on success. [Aggregation](../../src/docs4context/validation.py)
