---
definition: Describes stored entities, their relationships, and integrity constraints.
created: 2026-11-30
updated: 2026-12-01
---

# Database Design

## Entity–relationship diagram (ERD) or document schema

### Definition

How are relational entities connected, or how are records typed in another kind of store?

### Content

Each applicable-file record identifies one catalog page. Its schema is shown below.

```json
{"type":"object","properties":{"path":{"type":"string"},"definition":{"type":"string"},"state":{"enum":["example","current"]}},"required":["path","definition","state"],"additionalProperties":false}
```

## Storage

### Definition

What is each store for, and who owns it?

### Content

| Store | Purpose | Owner |
| --- | --- | --- |
| documentation YAML | Stores the format, each applicable page’s path, definition and state, and definitions and reasons for omissions. | Documentation authors |

## Integrity

### Definition

Which keys, uniqueness rules and consistency constraints apply? Which writes share a transaction, and what do concurrent writers observe?

### Content

| Key | Constraint |
| --- | --- |
| path and section | Unique within the inventory at the specified level and governed by the catalog. |

## Access patterns

### Definition

How does the physical design support important queries?

### Content

| Query | Physical design |
| --- | --- |
| Locate the documentation | Open `docs4context/inventory.yaml` in the current directory. |
| Resolve an omission | Load the documentation’s inventory and match a catalog path or a concrete file and heading. |

## Schema and migrations

### Definition

Where are the authoritative schema and migrations?

### Content

[Configuration and applicability](<../engineering/Configuration Reference.md>)
