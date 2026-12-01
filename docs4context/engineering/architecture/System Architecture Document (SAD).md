---
definition: Explains system boundaries, building blocks, critical interactions and design constraints.
created: 2026-11-30
updated: 2026-12-01
---

# System Architecture Document (SAD)

## Purpose and boundary

### Definition

What does the system do, and where does its ownership end?

### Content

Docs4Context runs locally as a Python process. The installed package supplies the rules and the fakebnb example. The consumer repository owns the documentation, its inventory, and any local files cited as evidence.

## System context diagram in the C4 model

### Definition

Who uses the system, and which external systems interact with it?

### Content

```mermaid
flowchart LR
    author[documentation author] -->|init or check| kit[Docs4Context CLI]
    hook[Consumer pre-commit hook] -->|validate Git index| kit
    kit -->|initialize or read| files[Consumer working tree]
    kit -->|read staged files| git[Consumer Git index and objects]
    kit -->|summary or diagnostics| author
```

## C4 container diagram

### Definition

Which applications and data stores are inside the system, what does each do, and how do they communicate?

### Content

```mermaid
flowchart LR
  Author --> CLI[Docs4Context Python application]
  Hook[Git pre-commit] --> CLI
  CLI -->|Read catalog and example| Package[(Installed package data)]
  CLI -->|Read or write local files| Tree[(Consumer working tree)]
  CLI -->|Read staged entries and blobs| Git[(Git repository)]
```

## Responsibilities

### Definition

Who owns each building block, and where is its source?

### Content

| Building block | Owner | Source |
| --- | --- | --- |
| Commands and process exit | CLI module parses flags, selects the root and snapshot, and prints results. | [cli.py](../../../src/docs4context/cli.py) |
| Initialization and file access | Initialization copies the packaged example. The repository reader supplies the working or staged snapshot. | [Initializer](../../../src/docs4context/examples.py) · [Repository reader](../../../src/docs4context/repository.py) |
| Documentation standard | Catalog specifies document paths, headings, accepted section contents, and diagram families. | [catalog.json](../../../src/docs4context/catalog.json) |
| Applicability | Inventory parser checks eligible names, catalog definitions, and repository-specific reasons. | [omissions.py](../../../src/docs4context/omissions.py) |
| Structural validation | Validator parses front matter and Markdown, checks each section against its role, and checks the index and links. | [validation.py](../../../src/docs4context/validation.py) |
| Commit integration | The optional local hook checks the full staged documentation on every commit. | [Hook installer](../../../src/docs4context/hooks.py) |

## Constraints and strategy

### Definition

Which constraints and decisions shape the architecture?

### Content

A check must read a consistent version of a document and the files it cites. In staged mode the kit reads the inventory, pages, and local contracts from the Git index and its corresponding blobs. A repair saved only to disk leaves the staged result unchanged until the author stages the fix. [Staged snapshot test](../../../tests/test_validation.py)

## Package dependency diagram

### Definition

Which packages or modules depend on each other, in which direction, and what rule determines where a change belongs?

### Content

Arrows follow direct imports within the Python package. A new section rule belongs in the catalog when an existing content check can express it. A new check belongs in validation. Both checking and refreshing definitions use the repository snapshot reader for file access.

```mermaid
flowchart LR
  CLI[cli] --> Definitions[definitions]
  CLI --> Validation[validation]
  CLI --> Repository[repository]
  Definitions --> Validation
  Definitions --> Omissions[omissions]
  Definitions --> Repository
  Validation --> Omissions
  Validation --> Repository
  Omissions --> Repository
```

[CLI imports](../../../src/docs4context/cli.py) · [Refresh dependencies](../../../src/docs4context/definitions.py) · [Validation dependencies](../../../src/docs4context/validation.py)

## Runtime and deployment

### Definition

Where are the system’s interaction sequences and physical topology documented?

### Content

[Local command sequence](<Runtime Interactions.md>)
