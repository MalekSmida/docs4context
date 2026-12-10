---
definition: Coordinates the scope, audience, milestones and decision gates of a customer-facing release.
created: 2026-12-01
updated: 2026-12-01
---

# Release Plan - First public distribution

## Scope and audience

### Definition

What is included in this release, and which customers are eligible?

### Content

Docs4Context ships a Python CLI and worked documentation. The first distribution targets maintainers using PyPI. GitHub hosts the reviewed source, contributor workflow and immutable release record. [Installation guide](<../../customer-success/User Guide.md#getting-started>)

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
  Publication decision : Prepare the draft from the verified main commit
  Public acceptance : Test the PyPI package and publish the immutable draft
```

## Gates and recovery

### Definition

Who decides whether to expand, pause or roll back?

### Content

| Gate | Owner | Criterion |
| --- | --- | --- |
| Source review | Product maintainer | Review reachable history, PR content, Actions logs, package contents and attribution before changing visibility. After making the repository public, verify secret scanning, push protection, private vulnerability reporting, and the repository and license links. |
| Candidate verification | Release maintainer | Build the wheel from the unpacked source distribution. Check installation, initialization, repeat initialization, examples and validation in a disposable consumer. |
| Public GitHub acceptance | Release maintainer | Verify that an anonymous reader can open the repository, source license, contributor guide and security reporting page. |
| Commit integration | Release maintainer | A real commit rejects an invalid staged page while its working copy is repaired, then accepts the staged repair. |
| Public PyPI acceptance | Release maintainer | After publication, run `uvx docs4context init` against public PyPI in a clean Git repository with an empty uv cache. Confirm it creates the documentation. Copy the validation command from the generated README, verify it pins the published version, and run it from the consumer root. It must report `structurally valid` and exit zero. |
| Hold or recover | Release maintainer | Hold publication on a failed check. For existing consumers, restore the matching package and compatible documentation revision using [Release and Rollback](<../../platform/Release and Rollback.md>). |
