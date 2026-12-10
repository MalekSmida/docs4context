---
definition: Defines how a suspected security compromise is declared, contained, investigated and communicated.
created: 2026-12-01
updated: 2026-12-10
---

# Incident Response Plan (IRP)

## Structure and responsibilities

### Definition

How is the response capability organized, who holds each role, and which observations activate it?

### Content

Use this plan when a package or hook differs from the reviewed revision, a release reference may have been altered without authorization, or there is credible evidence of consumer impact from an untrusted revision. The repository maintainer coordinates containment and the release decision. Consumers control their repositories and assess which revision actually ran. A dependency advisory without evidence of compromise follows the [Vulnerability Management Policy](<Vulnerability Management Policy.md>).

## Reportable incidents

### Definition

Which events count as reportable incidents, and to whom is each reported?

### Content

| Incident | Criterion | Reported to |
| --- | --- | --- |
| Altered distribution | A published package or hook differs from the reviewed source revision. | Consumers, through the repository’s release guidance and a security advisory |
| Unauthorized release reference | A tag, release or package version was created or moved without the maintainer’s authorization. | Consumers, and the hosting or package index provider that controls the reference |
| Consumer impact from an untrusted revision | Credible evidence that a consumer ran a revision the maintainer did not review. | The affected consumer, who assesses their own repository |

A dependency advisory without evidence of compromise is not reportable under this plan. It follows the [Vulnerability Management Policy](<Vulnerability Management Policy.md>).

## Containment and investigation

### Definition

In what order should responders act and preserve evidence?

### Content

```mermaid
flowchart TD
    activate[Plan activated] --> pause[Pause release recommendations for the affected revision]
    pause --> capture[Capture commit IDs, tag or hook configuration, package metadata and timestamps]
    capture --> compare[Compare the reported artifact with the reviewed source]
    compare --> scope[Scope the affected installation paths and record what is unknown]
    scope --> replacement[Prepare a verified replacement or recovery pin]
    replacement --> tested{Clean consumer test passes?}
    tested -->|No| replacement
    tested -->|Yes| recommend[Recommend the replacement and share the notification]
```

1. Pause release recommendations for the affected revision. Capture the observed commit IDs, tag or hook configuration, package metadata and timestamps before changing references.
2. Compare the reported artifact with the reviewed source and identify the last verified package and matching hook. Keep sensitive repository material in a restricted record.
3. Scope the affected installation paths. Distinguish a consumer who pinned an earlier commit from one who installed the suspect artifact. Record uncertainty where no installation inventory exists.
4. Prepare a verified replacement or recovery pin. Test the installed package, initialization and a real staged commit in a clean consumer before recommending it. [Release and Rollback](<../platform/Release and Rollback.md>)

## Information sharing

### Definition

Who approves and sends notifications, and which information is shared with customers, regulators and partners?

### Content

The maintainer records which revision to avoid, who may be affected, what consumers can verify locally, and the replacement revision when it is ready. Use the repository’s release guidance to reach consumers whose identities are unknown. Record the evidence behind closure, outstanding exposure and the change to release verification. Activation criteria and recovery steps are procedures for a possible incident.

## Metrics and review

### Definition

Which measures show how well the response capability works, and who reviews and approves the plan?

### Content

The project has had no security incident, so no response time has been measured. After an incident, record the time from report to paused recommendation, from report to verified replacement, and the number of consumers who could not be reached. The repository maintainer reviews and approves this plan when the release process, the hosting provider or the package index changes, and after every activation.
