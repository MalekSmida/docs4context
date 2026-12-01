# Docs4Context

Docs4Context is an opinionated toolkit for maintaining company documentation in Git. It defines where each kind of document belongs, which questions it must answer, and what evidence a section should contain. Strict validation keeps that structure consistent as people and AI agents edit the documentation, so readers know where to find an answer and reviewers can see what changed.

Start with the fictional fakebnb marketplace, replace its answers with your own, and check the structure and local references offline.

## Try it from this checkout

With Python 3.10 or later, install the kit from its checkout. In the directory where you want your documentation, run `docs4context init` to create the `docs4context/` folder.

```sh
python3 -m venv /tmp/docs4context-env
. /tmp/docs4context-env/bin/activate
python -m pip install .
cd /path/to/consumer-repository
docs4context init
docs4context check
```

Open the index printed by `init`. As you adopt the examples, run `docs4context check` from the same directory. To validate each proposed commit, enable the optional local hook with `docs4context hook enable`.

- [User Guide](https://github.com/MalekSmida/docs4context/blob/main/docs4context/customer-success/User%20Guide.md) for installation, editing and commit hooks
- [Example docs](https://github.com/MalekSmida/docs4context/blob/main/src/docs4context/example/README.md) for the fictional fakebnb marketplace
- [Project docs](https://github.com/MalekSmida/docs4context/blob/main/docs4context/README.md) for the kit and [Contributing](https://github.com/MalekSmida/docs4context/blob/main/CONTRIBUTING.md) for your first change
- [Template sources and reuse](https://github.com/MalekSmida/docs4context/blob/main/TEMPLATE-SOURCES.md) for the origins of the document outlines

Docs4Context is available under the [MIT License](https://github.com/MalekSmida/docs4context/blob/main/LICENSE).
