---
definition: Documents settings and how to apply and verify them.
created: 2026-11-30
updated: 2026-12-01
---

# Configuration Reference

## Sources and precedence

### Definition

In what order do configuration sources take effect?

### Content

1. On first initialization, run `docs4context init` in the directory that will contain `docs4context/`.
2. Run subsequent commands from the same parent directory.
3. Edit adoption states and omissions in `docs4context/inventory.yaml`. The commit hook reads this file and the pages it describes from the Git index.

## Settings

### Definition

Which keys can be configured, and what are their defaults, scopes and effects?

### Content

| Key | Type | Default | Scope | Effect |
| --- | --- | --- | --- | --- |
| format | Integer | 1 | Inventory | Identifies the schema for applicable pages and omissions. |
| applicable.files | List | Populated by init | Inventory | One concrete path, full document definition and state per applicable page. |
| not_applicable.files | List | Empty when all files apply | Inventory | Omitted eligible file paths or empty family patterns with their definitions and reasons. |
| not_applicable.sections | List | Empty when all headings apply | Inventory | Concrete page path, optional heading, section definition and reason for each omitted heading. |

## Apply and verify

### Definition

How are settings applied, and how can someone confirm the result?

### Content

1. Copy the missing subject entry from the diagnostic and record its reason in the inventory.
2. Remove the omitted page or section and any inbound links. Remove stale inventory entries when restoring subjects.
3. Run the working-tree check, then stage the changes and run the staged check.
