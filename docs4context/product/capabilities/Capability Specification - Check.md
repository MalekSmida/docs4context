---
definition: Defines the actors, rules, and observable outcomes of a product capability.
created: 2026-11-30
updated: 2026-12-10
---

# Capability Specification - Check

## Actors

### Definition

Who participates in this capability?

### Content

- A writer checking edits and a reviewer checking staged files.

## Preconditions

### Definition

What must be true before the capability can be used?

### Content

- The selected snapshot contains a documentation set with a supported inventory.

## Normal behavior

### Definition

What happens, step by step, when the capability succeeds?

### Content

```mermaid
flowchart TD
    start[Run docs4context check] --> locate[Locate docs4context/ and choose the working tree or the Git index]
    locate --> version{Inventory catalog version matches the installed kit?}
    version -->|No| upgrade[Print the upgrade instruction and exit 1]
    version -->|Yes| pages[Check roles, titles, definitions, dates, sections, references and inventory coverage]
    pages --> ledger{migration.yaml exists?}
    ledger -->|Yes| sources[Require a disposition for every legacy file]
    ledger -->|No| result{Any error?}
    sources --> result
    result -->|Yes| fail[Print each path, section and correction, then exit 1]
    result -->|No| pass[Print counts, omissions hint and migration progress, then exit 0]
```

1. Locate `docs4context/` under the working directory.
2. Check each role, family filename and title, full document definition, creation and update dates, sections, local references, and inventory coverage.
3. When `migration.yaml` exists, require a disposition for every file under its source directories.
4. Return counts on success, followed by migration progress when a ledger exists. If any omissions exist, suggest reviewing them when the project scope changes. With `--show-omissions`, list each document or family path, each omitted heading on its existing page, and the recorded reasons from the selected snapshot.
5. For an unexplained absence, identify the document or heading to add, point to a packaged example when available, and offer an omission entry when the catalog allows one.

## Business rules

### Definition

What outcome follows from each business condition?

### Content

Enumerate the entire documentation directory, including nested and hidden paths. The inventory lists each catalog page. In either snapshot the validator compares the README and any `AGENTS.md` or `CLAUDE.md` pointer with their packaged templates. The README permits its initialization dates and the validation command supplied by the installation. The README links to the inventory under **Document inventory**. The root can also contain the inventory, the optional `AGENTS.md` and `CLAUDE.md` pointers, a standalone `LICENSE`, the optional `migration.yaml` ledger, and linked evidence in supported formats. Removing a pointer needs no inventory edit. Local file links are checked wherever a pointer is present. Level-three headings under a catalog heading are limited to Definition and Content. Deeper headings may organize the answer. Staged validation uses Git index entries for the same inventory.

| Condition | Outcome |
| --- | --- |
| A user enables the local hook in a free default hook path | Each commit validates the staged snapshot. Disable removes the unmodified kit hook. Existing hooks and configured hook paths stay under their owner’s control. |
| A missing eligible subject has a valid inventory entry | Accept the omission. |
| A catalog page has no inventory entry | Report its path and ask for its definition and state under `applicable.files`. |
| A page is labeled example or historical | Apply the same structural checks as for current pages. |
| A family page omits its subject from the level-one title | Report the expected title, formed from the catalog title and the filename subject. |
| A legacy file under a ledger source has no entry | Report its path and the available dispositions. |
| The inventory records an earlier catalog version than the installed kit | Report both versions and the upgrade command, and stop before checking pages. |
| An archived entry links to a branch on GitHub or GitLab | Ask for a link pinned to a full commit. |

## Exceptions

### Definition

What happens when the normal path cannot finish?

### Content

| Condition | Outcome |
| --- | --- |
| The inventory is missing or declares an unsupported format | Report the missing file path or the expected format number. |
| The catalog question is present and Content is empty | Report the missing evidence under the owning heading. |
| An author changes controlled wording | Report the expected catalog definition. |
| An omitted heading reappears | Report a stale entry. |

## Examples

### Definition

What result can a user observe for a concrete input?

### Content

```sh
docs4context hook enable
```

## Evidence

### Definition

What evidence supports the documented behavior?

### Content

[Section and link validation](../../../src/docs4context/validation.py) · [Inventory validation](../../../src/docs4context/omissions.py)
