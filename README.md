# Docs4Context

Docs4Context is an opinionated toolkit for maintaining company documentation in Git. It defines where each kind of document belongs, which questions it must answer, and what evidence a section should contain. Strict validation keeps that structure consistent as people and AI agents edit the documentation, so readers know where to find an answer and reviewers can see what changed.

Start with the fictional fakebnb marketplace, replace its answers with your own, and check the structure and local references offline.

## Getting started

To initialize with the [PyPI distribution](https://pypi.org/project/docs4context/), run the following command from the project directory with [uv](https://docs.astral.sh/uv/) installed.

```sh
uvx docs4context init
```

Open the generated `docs4context/README.md` and run its version-pinned check command as you edit. For a persistent CLI and optional Git hook, install the same published version with `uv tool install "docs4context==<version>"` (substitute the version from the generated README), then run `docs4context hook enable`. Contributors can [install the checkout](https://github.com/MalekSmida/docs4context/blob/main/CONTRIBUTING.md).

- [User Guide](https://github.com/MalekSmida/docs4context/blob/main/docs4context/customer-success/User%20Guide.md) for installation, editing and commit hooks
- [Example docs](https://github.com/MalekSmida/docs4context/blob/main/src/docs4context/example/README.md) for the fictional fakebnb marketplace
- [Project docs](https://github.com/MalekSmida/docs4context/blob/main/docs4context/README.md) for the kit and [Contributing](https://github.com/MalekSmida/docs4context/blob/main/CONTRIBUTING.md) for your first change
- [Template sources and reuse](https://github.com/MalekSmida/docs4context/blob/main/TEMPLATE-SOURCES.md) for the origins of the document outlines

Docs4Context is available under the [MIT License](https://github.com/MalekSmida/docs4context/blob/main/LICENSE).
