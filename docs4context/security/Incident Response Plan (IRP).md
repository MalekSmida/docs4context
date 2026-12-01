---
definition: Documents security incident response plan for security responders handling suspected compromise.
created: 2026-12-01
updated: 2026-12-01
---

# Incident Response Plan (IRP)

## Activation and roles

### Definition

Which observations trigger a response, and who responds?

### Content

Use this plan when a package or hook differs from the reviewed revision, a release reference may have been altered without authorization, or there is credible evidence of consumer impact from an untrusted revision. The repository maintainer coordinates containment and the release decision. Consumers control their repositories and assess which revision actually ran. A dependency advisory without evidence of compromise follows the [Vulnerability Management Policy](<Vulnerability Management Policy.md>).

## Containment and investigation

### Definition

In what order should responders act and preserve evidence?

### Content

1. Pause release recommendations for the affected revision. Capture the observed commit IDs, tag or hook configuration, package metadata and timestamps before changing references.
2. Compare the reported artifact with the reviewed source and identify the last verified package and matching hook. Keep sensitive repository material in a restricted record.
3. Scope the affected installation paths. Distinguish a consumer who pinned an earlier commit from one who installed the suspect artifact. Record uncertainty where no installation inventory exists.
4. Prepare a verified replacement or recovery pin. Test the installed package, initialization and a real staged commit in a clean consumer before recommending it. [Release and Rollback](<../platform/Release and Rollback.md>)

## Communications and review

### Definition

Who approves actions, sends notifications and follows up?

### Content

The maintainer records which revision to avoid, who may be affected, what consumers can verify locally, and the replacement revision when it is ready. Use the repository’s release guidance to reach consumers whose identities are unknown. Record the evidence behind closure, outstanding exposure and the change to release verification. Activation criteria and recovery steps are procedures for a possible incident.
