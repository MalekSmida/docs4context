# Contributing to Docs4Context

## Choose a contribution

Small corrections, clearer worked examples and focused bug fixes can start with a fork and pull request. You can skip opening an issue first. For a bug report, include the version, command, exit code, exact diagnostic, and whether the change was staged. Use a minimal synthetic example and redact private paths. Report security concerns through the [security policy](SECURITY.md).

For a new document type, start with an issue. Tell us who owns the document, what decision it helps them make, and where the existing catalog falls short. A concrete example from your field is enough to start the discussion.

## Find the right file

| What you want to improve | Where to work |
| --- | --- |
| The answer in a worked example | Edit the relevant `### Content` in the [example docs](src/docs4context/example/README.md). For example, a clearer explanation of the refund problem belongs in the [worked PRD](<src/docs4context/example/product/prds/Product Requirements Document (PRD) - Refund visibility.md#problem-and-opportunity>). |
| The question every PRD asks | Edit the section definition in the PRD entry in the [catalog](src/docs4context/catalog.json). Update the matching definitions in the example docs and project docs, including any affected omission records. |
| A template or section attribution | Edit its source note in the catalog, then run `python3 scripts/render-template-sources.py > TEMPLATE-SOURCES.md`. Explain what the source contributed and credit it. Follow the [Development Guide](<docs4context/engineering/Development Guide.md#run-and-verify>) when incorporating third-party material. |
| CLI or validator behavior | Edit the implementation in [src/docs4context](src/docs4context/), cover the changed behavior, and update the affected [project docs](docs4context/README.md) pages in the same PR. |

Keep `format: 1` during initial development. Once other projects depend on the schema, increment the format for incompatible changes such as renaming a required key. Adding a document, revising a section question, or editing an omission uses the current format. Follow the [inventory compatibility procedure](<docs4context/platform/Release and Rollback.md#migration-and-compatibility>) for a schema change.

## Verify and submit

1. Fork the repository, clone your fork, and start a task branch from an up-to-date `main`. Follow the [development guide](<docs4context/engineering/Development Guide.md#setup>) to install the checkout.
2. Run the checks below from the checkout root. Stage the intended changes together. The optional local hook checks the staged snapshot on commit. The [test plan](<docs4context/engineering/Test Plan.md#running-checks>) explains the checks and when to exercise the installed CLI.
3. Push the branch to your fork and open a pull request against this project’s `main`. Use a descriptive [Conventional Commit title](.agents/references/git-workflow.md#naming), such as `docs: clarify the worked PRD`. Describe what improved and which checks you ran. The maintainer reviews incoming changes and squash-merges after the Verify package check passes.

```sh
docs4context check
python -m unittest discover -s tests -v
python scripts/check-diagrams.py
```

Contributions are licensed under the [MIT License](LICENSE).
