---
definition: Describes the order of interactions and their failure behavior.
created: 2026-11-30
updated: 2026-12-01
---

# Runtime Interactions

## Critical scenarios

### Definition

In which scenarios does the order of events matter?

### Content

[Validate an edited or staged documentation](<../../product/capabilities/Capability Specification - Check.md>)

## Sequence diagram

### Definition

In what order do participants exchange messages, and when do a durable write, acknowledgment or asynchronous handoff affect what the caller sees?

### Content

```mermaid
sequenceDiagram
    participant C as CLI
    participant S as Snapshot
    participant V as Validator
    C->>S: Locate documentation in current directory
    C->>V: Check root using the package catalog
    V->>S: Read omission inventory
    V->>S: Read documents and local targets
    V-->>C: Diagnostics and counts
```

## Failure handling

### Definition

How is each material failure detected, what has already taken effect, and how does recovery work? How can an operator tell whether the first attempt succeeded before retrying?

### Content

| Failure | Detection | Outcome |
| --- | --- | --- |
| Missing document inventory | Inventory lookup | Command exits before validation. |
| Missing referenced file | Target lookup in selected snapshot | Report owning document and reference. |

## Consistency and timing

### Definition

What timing and consistency guarantees apply, and where do they hold?

### Content

| Guarantee | Scope |
| --- | --- |
| Staged blob IDs captured at snapshot creation | All staged reads during that check. |
| Ordinary reads resolve current filesystem contents | Working-tree mode assumes files are stable during the command. |
