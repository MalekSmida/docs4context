---
definition: Documents release plan for product coordinating a customer release.
created: 2026-12-01
updated: 2026-12-01
---

# Release Plan

## Scope and audience

### Definition

What is included in this release, and which customers are eligible?

### Content

The repository, Python distribution and command use `docs4context`. The first [GitHub release](https://github.com/MalekSmida/docs4context/releases/tag/v0.1.0) is available to consumers with access to the private repository. Public GitHub distribution still requires the anonymous installation check below. PyPI is the proposed channel for one-command installation and version-pinned validation. See the [installation guide](<../../customer-success/User Guide.md#getting-started>).

## Milestones

### Definition

What are the delivery milestones, and how do they depend on one another?

### Content

Each stage depends on the preceding check. The sequence carries no calendar commitment.

```mermaid
timeline
  title First public distribution gates
  Source review : Approve the tracked source snapshot
  Candidate : Build from the selected revision and inspect its metadata
  Consumer rehearsal : Install the package and test a real commit
  Publication decision : Pin the verified revision or hold the release
  Public acceptance : Verify the published package in a clean consumer repository
```

## Gates and recovery

### Definition

Who decides whether to expand, pause or roll back?

### Content

| Gate | Owner | Criterion |
| --- | --- | --- |
| Source review | Product maintainer | Review the clean export and public attribution. Verify the public repository and license links. |
| Candidate verification | Release maintainer | Build the wheel from the unpacked source distribution. Check installation, initialization, repeat initialization, examples and validation in a disposable consumer. |
| Public GitHub acceptance | Release maintainer | Follow the checkout installation instructions using anonymous HTTPS access and an empty cache. Run the validation command from the generated README. |
| Commit integration | Release maintainer | A real commit rejects an invalid staged page while its working copy is repaired, then accepts the staged repair. |
| Public PyPI acceptance | Release maintainer | After publication, run `uvx docs4context init` against public PyPI in a clean Git repository with an empty uv cache. Confirm it creates the documentation. Copy the validation command from the generated README, verify it pins the published version, and run it from the consumer root. It must report `structurally valid` and exit zero. |
| Hold or recover | Release maintainer | Hold publication on a failed check. For existing consumers, restore the matching package and compatible documentation revision using [Release and Rollback](<../../platform/Release and Rollback.md>). |
