---
definition: Describes how to package, verify, distribute, and recover a release.
created: 2026-11-30
updated: 2026-12-01
---

# Release and Rollback

## Artifacts and provenance

### Definition

Which artifacts are released, and how can their origins be traced?

### Content

| Artifact | Source | Version |
| --- | --- | --- |
| Installable Python package | Repository revision containing code, catalog, and example | Package metadata and Git revision |
| pre-commit hook | Installed by the local CLI | Same Git revision |

## Pipeline

### Definition

What stages does a release pass through, and what lets it proceed?

### Content

```mermaid
flowchart LR
    source[Select revision] --> install[Install in clean environment] --> init[Initialize disposable consumer] --> hook[Verify a commit] --> pin[Pin verified revision]
```

## Release and verification

### Definition

What are the deployment steps, and how does the operator know each step succeeded?

### Content

1. Set `version` in the `[project]` table of [pyproject.toml](../../pyproject.toml). From a clean checkout, run `python -m build --sdist`. Unpack the source archive in a temporary directory. Run `python -m build --wheel` there and collect both distributions in an empty output directory. The source archive contains the build inputs, license and README. Tests and maintenance tools live in the repository.
2. Install this wheel into a clean environment. Run the checkout’s test suite with that environment’s Python from outside the source tree. Compare the exported examples against the checkout and inspect both distribution file lists. Confirm its metadata version matches the declared package version. Run `python scripts/check-package-licenses.py dist` to verify that both distributions declare `License-Expression: MIT` and contain the exact root `LICENSE`. Run `docs4context init` and `docs4context check` in a disposable Git repository.
3. Run the [installed-hook checks](<../engineering/Test Plan.md#running-checks>) for top-level and nested documentation. Verify real commits reject a broken staged page and a staged deletion, and accept the staged repair. Record the verified commit SHA.
4. Read `[project].version` from that commit’s [pyproject.toml](../../pyproject.toml). Create a Git tag named `v<version>` on the verified commit and push it. Publish the GitHub Release for that tag with the verified wheel, source archive and consumer-facing notes. For example, package version `0.1.0` produces tag `v0.1.0`. If a published tag already exists, use a new version for changed contents.
5. Confirm the remote tag resolves to the verified SHA. With an empty uv cache and a fresh Git repository, run `uvx --from git+ssh://git@github.com/MalekSmida/docs4context.git@<tag> docs4context init` using an account with repository access. In the generated README, check that the validation command pins the full SHA and run it. It must report `structurally valid`.

## Migration and compatibility

### Definition

Which compatibility constraints apply, and what migration steps are required?

### Content

For a pre-release installation using `handbook.yaml`, rename it to `inventory.yaml` inside `docs4context/` and update links to its filename. Keep the recorded states, omissions and reasons. Run `docs4context check` and update the README entry’s definition to the wording in its diagnostic. Move any team-specific index or pointer instructions into an authored page or the repository-root files. Generate a fresh scaffold in a temporary directory with the same installation and copy its README and, if used, AGENTS.md into place. Update old links to the editing heading to `README.md#how-to-edit-the-documentation`. Run the check again before committing.

The local hook uses the Python environment and kit installation that enabled it. During initial development, coordinate schema edits across the project and example inventories, the reader and its tests under `format: 1`. After external adoption, an incompatible change requires a format increment in both the [seed inventory](../../src/docs4context/example/inventory.yaml) and the [project inventory](../inventory.yaml). Update the [inventory reader](../../src/docs4context/omissions.py) and its tests in the same PR. Document how to update an existing inventory and verify the result with `docs4context check`.

## Recovery

### Definition

How can the operator restore a known working state?

### Content

1. Restore the previously approved source revision and matching consumer snapshot.
2. Reinstall the matching package and enable its local hook.
3. Verify both the working-tree and staged checks before committing the recovery.
