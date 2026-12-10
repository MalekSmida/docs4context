---
definition: Defines the actors, rules, and observable outcomes of a product capability.
created: 2026-11-30
updated: 2026-12-10
---

# Capability Specification - Initialize

## Actors

### Definition

Who participates in this capability?

### Content

- A maintainer adopting the kit in a repository.

## Preconditions

### Definition

What must be true before the capability can be used?

### Content

- The maintainer can invoke the CLI and write to the destination.

## Normal behavior

### Definition

What happens, step by step, when the capability succeeds?

### Content

```mermaid
flowchart TD
    start[Run docs4context init] --> inspect{docs4context/ already holds files?}
    inspect -->|Yes| stop[Leave every file as it is and report the conflict]
    inspect -->|No| dates[Set creation and update dates to today]
    dates --> copy[Copy the fakebnb pages, inventory and agent pointers]
    copy --> pin[Write the README with the validation command pinned to this installation]
    pin --> done[Print the path to the index]
```

1. Inspect `docs4context/` in the current working directory.
2. Set the new pages’ creation and update dates to the initialization date. Copy the fakebnb pages, document inventory, and optional `AGENTS.md` and `CLAUDE.md` pointers.
3. Print the path to its index. The managed README links to the inventory and explains the common editing procedure. For a GitHub installation, the editing procedure includes the validation command pinned to the resolved commit. For a package index installation, it pins the installed version. The agent pointer directs readers to that procedure.

## Business rules

### Definition

What outcome follows from each business condition?

### Content

| Condition | Outcome |
| --- | --- |
| A valid document inventory already exists | Report the existing directory and preserve the documentation. |
| An existing directory contains unrelated files | Report the existing paths and leave the directory untouched. Choose an empty root for first initialization. |

## Exceptions

### Definition

What happens when the normal path cannot finish?

### Content

| Condition | Outcome |
| --- | --- |
| A target file or symlink blocks initialization | Return the conflicting paths before writing. |
| A later write fails | Attempt to remove the files and directories created by this invocation. |

## Examples

### Definition

What result can a user observe for a concrete input?

### Content

```sh
docs4context init
docs4context check
```

## Evidence

### Definition

What evidence supports the documented behavior?

### Content

[Initializer and conflict handling](../../../src/docs4context/examples.py)

## State machine diagram

### Definition

How does the object change state, what triggers each transition, and what happens if an action expires, is cancelled or is repeated?

### Content

```mermaid
stateDiagram-v2
  [*] --> Empty
  Empty --> Empty: Conflict detected before writing
  Empty --> Initialized: Pages and inventory written
  Initialized --> Initialized: Repeat preserves contents
```

The inventory identifies an existing documentation set. If the inventory is missing from a populated folder, initialization reports a conflict. A check reports deleted or invalid pages. Repeating initialization preserves that deletion. [Initializer](../../../src/docs4context/examples.py)
