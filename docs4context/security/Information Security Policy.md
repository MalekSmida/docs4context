---
definition: States which information assets are protected, the controls required, who is accountable and how exceptions are approved.
created: 2026-12-01
updated: 2026-12-01
---

# Information Security Policy

## Scope and responsibilities

### Definition

Which assets are protected, and who is accountable for them?

### Content

The maintainer protects the integrity of source revisions, package contents and the commit hook consumers install. Contributors submit changes for review. Consumer maintainers control access to their own documentation and choose the revision they run. This policy covers the release and contribution workflow of this repository. [Threat Model](<Threat Model.md>) · [Git workflow](../../.agents/references/git-workflow.md)

## Control requirements

### Definition

Which requirements are enforceable, and what evidence demonstrates compliance?

### Content

| Asset | Requirement | Evidence |
| --- | --- | --- |
| Source and package contents | Review the staged diff and confirm the pull request head matches the verified commit before handoff. | [Git workflow](../../.agents/references/git-workflow.md) |
| Consumer working files | Preflight initialization destinations and preserve existing content. Verify changes to this behavior with conflict and reinitialization tests. | [Initialization contract](<../product/capabilities/Capability Specification - Initialize.md>) |
| Distributed hook and CLI | Test a packaged revision in a disposable repository before recommending its pin. Verify a real staged failure and its repair. | [Release and Rollback](<../platform/Release and Rollback.md>) |
| Research and issue evidence | Use a synthetic or redacted excerpt when reproducing a consumer problem. Review the scope before attaching any documentation content. | [Issue intake](../../CONTRIBUTING.md#choose-a-contribution) |

## Exceptions and review

### Definition

Who approves exceptions, and when do they expire?

### Content

Document a proposed exception, the affected revision and consumers, the reason, and how the maintainer will verify recovery. The maintainer reviews the exception before recommending the revision. A suspected integrity failure activates the [security incident plan](<Incident Response Plan (IRP).md>). Changes to package distribution, hook behavior or ownership warrant another review.
