---
definition: Points readers to the document inventory and explains how to edit and validate the documentation.
created: 2026-11-28
updated: 2026-12-01
---

# Company documentation

## Document inventory

### Definition

Where are the documents and adoption decisions recorded?

### Content

Open the [document inventory](inventory.yaml) to find a page, see its adoption state, or read why a document or section was omitted.

## How to edit the documentation

### Definition

How do authors update documentation pages and the inventory, and verify their changes?

### Content

1. Choose a page from the inventory. Verify its claims against project evidence such as code, tests, decisions or policies.
2. Keep the catalog title, headings and `### Definition` questions. Write the answer and its evidence under `### Content`, using `####` or deeper headings to organize a long answer. Where a section asks for a diagram, draw it in Mermaid and continue below it with the text, lists or tables that explain it. Preserve `created` and set `updated` to the edit date.
3. Record the path, catalog definition and state in `inventory.yaml`. Mark adopted pages as `current` and record a reason for eligible omissions.
4. From the directory containing `docs4context/`, run `docs4context check`. Stage the pages, inventory and referenced files together.

Docs4Context maintains this README and the optional `AGENTS.md` and `CLAUDE.md` pointers beside it. Put project-specific guidance in the relevant documentation page or the repository-root README or AGENTS.md.

Docs4Context is available under the [MIT License](https://github.com/MalekSmida/docs4context/blob/main/LICENSE).
