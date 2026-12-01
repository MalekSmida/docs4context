# Dogfooding Docs4Context

Docs4Context maintains [its own documentation](../../docs4context/README.md) with the installed CLI. Install the checkout in editable mode using the [development setup](<../../docs4context/engineering/Development Guide.md#setup>).

1. When changing a command, rule, or hook, update the pages that describe what a user will observe. If a catalog rule changes, review the corresponding [fakebnb example](../../src/docs4context/example/README.md) as well.
2. When a subject is inapplicable to Docs4Context, record the catalog path or heading, its exact definition, and the project-specific reason in the [document inventory](../../docs4context/inventory.yaml). Check the catalog’s applicability condition against the work this project actually does. When the project faces the decision a document supports, write up the available evidence even if one maintainer fills several roles. Name open questions and distinguish proposed work from completed work. Remove the omission when restoring the subject. List each present catalog page under `applicable.files` with its path, definition and state.
3. From the repository root, run `docs4context check` on the working tree. Stage the related edits together. The optional local Git hook validates the index at commit time.
