---
definition: Describes how a change will be implemented, covering affected components, interactions, data and interfaces, verification and rollout.
created: 2026-12-01
updated: 2026-12-01
---

# Technical Design Document (TDD) - Staged documentation validation

## Context and scope

### Definition

Which requirements and components does the design affect?

### Content

This records the implemented design for checking a proposed commit. A user can stage an invalid document, repair their working copy and commit the earlier version. The checker must use one source for inventory, pages and local evidence, including a contract outside the documentation root. Inspecting only changed filenames would miss newly broken inbound references. [Staged snapshot acceptance cases](<../Test Plan.md#running-checks>)

## Interactions

### Definition

What happens during the critical request or asynchronous exchange?

### Content

```mermaid
sequenceDiagram
  participant Hook as Pre-commit
  participant CLI as Check command
  participant S as Snapshot
  participant Git as Git index and objects
  participant V as Validator
  Hook->>CLI: Validate staged documentation
  CLI->>S: Build staged snapshot
  S->>Git: Enumerate staged paths, modes and blob IDs
  CLI->>S: Locate documentation relative to the invocation directory
  CLI->>V: Check root using this snapshot
  V->>S: Resolve documentation pages and local references
  S->>Git: Read content by captured blob ID when needed
  V-->>CLI: Diagnostics and counts
  CLI-->>Hook: Process exit status
```

## Data and interfaces

### Definition

Which contracts are authoritative, and how will persisted data change?

### Content

The path-to-blob map is per invocation. A path removed from the index is absent even if a working copy exists. An unresolved index entry prevents choosing a single blob and stops the check. Both working and staged modes share the catalog rules. The local hook invokes the staged validator for its documentation directory. [Snapshot implementation](../../../src/docs4context/repository.py) · [Local hook](../../../src/docs4context/hooks.py)

## Verification and rollout

### Definition

Which checks verify the rollout, and what condition calls for reversing it?

### Content

1. Initialize a disposable consumer, stage a broken referenced contract, then repair only its working copy.
2. Run an ordinary check, then attempt a commit with the local hook enabled. The ordinary check should see the repair. The staged check should report the invalid contract.
3. Stage the repair and verify the hook permits a real commit. If the two views are mixed, hold the candidate and restore the previously verified revision. [Test plan](<../Test Plan.md>)
