---
definition: Traces data from collection through processing, retention, and deletion.
created: 2026-11-30
updated: 2026-12-01
---

# Data Lifecycle

## Sources and destinations

### Definition

Where is information collected and stored, and which boundaries does it cross?

### Content

```mermaid
flowchart LR
    example[Packaged example] --> work[Consumer files]
    work --> index[Git index]
    work --> check[Local validator]
    index --> check
    check --> output[Terminal diagnostics]
```

## Processing

### Definition

What is each processing stage for, and who owns it?

### Content

| Stage | Purpose | Owner |
| --- | --- | --- |
| Initialize | Copy the worked example and inventory into the documentation folder. | CLI |
| Edit and commit | Replace fictional material and retain revision history. | Consumer |
| Validate | Read the selected snapshot and report structural issues. | CLI |

## Retention and deletion

### Definition

What triggers retention or deletion, after how long, and with what action?

### Content

| Trigger | Period | Action |
| --- | --- | --- |
| Consumer edits or removes a page | Governed by local Git history | The consumer commits or restores the change. Reinitialization preserves it. |

## Copies and exceptions

### Definition

How are copies and exceptions to retention rules handled?

### Content

| Copy | Handling |
| --- | --- |
| Packaged fakebnb files | Each fresh initialization copies a new independent example. |
| Staged and working versions | The chosen mode controls which version is read. |
