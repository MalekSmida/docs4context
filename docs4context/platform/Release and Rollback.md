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
    source[Merged commit] --> build[Verify distributions] --> draft[Attach to draft] --> upload[Publish on PyPI] --> init[Test published CLI] --> release[Publish immutable release]
```

## Release and verification

### Definition

What are the deployment steps, and how does the operator know each step succeeded?

### Content

1. Set an unused `[project].version` in [pyproject.toml](../../pyproject.toml), review the release notes, and merge the PR. Confirm immutable releases are enabled in repository settings. From Actions, manually start [Release](../../.github/workflows/release.yml) on `main`. The run uses the selected commit and derives its tag as `v<version>`.
2. The [verification workflow](../../.github/workflows/ci.yml) builds the source distribution and builds the wheel from it. It checks package metadata and licenses, tests the installed wheel, and exercises the minimum supported Python. Before releasing, complete the [installed-hook and consumer checks](<../engineering/Test Plan.md#running-checks>) on the claimed platforms.
3. The release workflow attaches the verified files to a GitHub draft. The PyPI job uses Trusted Publishing with the `pypi` environment restricted to `main`.
4. After upload, the workflow checks PyPI immediately, then every 10 seconds for up to five minutes while the version or its two files are missing. Once PyPI lists the files, the workflow compares the PyPI and draft file hashes with the build. It initializes a clean consumer using the published version and checks the command in its generated README. Only a successful check permits publication of the immutable GitHub release.
5. After the first upload, update the release notes with the verified PyPI version and GitHub release.

## Migration and compatibility

### Definition

Which compatibility constraints apply, and what migration steps are required?

### Content

The local hook uses the Python environment and kit installation that enabled it. During initial development, coordinate schema edits across the project and example inventories, the reader and its tests under `format: 1`. After external adoption, an incompatible change requires a format increment in both the [seed inventory](../../src/docs4context/example/inventory.yaml) and the [project inventory](../inventory.yaml). Update the [inventory reader](../../src/docs4context/omissions.py) and its tests in the same PR. Document how to update an existing inventory and verify the result with `docs4context check`.

## Recovery

### Definition

How can the operator restore a known working state?

### Content

1. For a failed publication, retain the draft and original build artifacts. Inspect the failed job and both registries. Retry failed jobs from the same run after correcting an external failure. If upload was partial, verify the existing file hashes against the original build before completing the upload.
2. For a defective published version, yank it on PyPI when appropriate and ship a corrected version. Restore the consumer’s previously approved version and matching documentation snapshot.
3. Reinstall the matching package and enable its local hook.
4. Verify both the working-tree and staged checks before committing the recovery.
