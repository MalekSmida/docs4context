---
definition: Explains domain concepts, their responsibilities, relationships and invariants.
created: 2026-11-30
updated: 2026-12-01
---

# Domain Model

## Domain concepts and responsibilities

### Definition

What decisions does each domain concept own, and where does responsibility pass to another concept?

### Content

| Concept | Responsibility |
| --- | --- |
| Catalog role | Defines one page or a repeatable family, generic headings and required evidence. Inventory checks, page validation and definition refresh share the [catalog lookup by path](../../../src/docs4context/repository.py). |
| Inventory | Assigns adoption state to each installed page and records explicit file or section omissions. |
| Repository snapshot | Resolves documentation pages and local evidence against the working tree or the staged index. |

## Unified Modeling Language (UML) class diagram

### Definition

Which associations and multiplicities among a bounded set of concepts explain the domain rule?

### Content

```mermaid
classDiagram
  CatalogRole "1" --> "*" SectionRule : defines
  CatalogRole "1" --> "*" DocumentPage : governs
  DocumentInventory "1" --> "*" DocumentPage : registers
  Snapshot --> DocumentPage : reads
```

## Business invariants

### Definition

What must remain true across operations, and which contract, storage constraint or test enforces each rule?

### Content

| Invariant | Enforcement |
| --- | --- |
| Every present page has a catalog role and one concrete adoption state. | [Inventory validation](../../../src/docs4context/validation.py) |
| A whole-file omission covers an absent page or empty family. A section omission refers to an optional heading of a present page. | [Inventory validation](../../../src/docs4context/omissions.py) |
| All evidence for a staged check belongs to the same index. | [Repository snapshot](../../../src/docs4context/repository.py) |
