---
definition: Guides support staff through evidence collection, triage, escalation and closure.
created: 2026-12-01
updated: 2026-12-01
---

# Support Playbook

## Intake

### Definition

What information is needed to understand the issue?

### Content

Ask for the package or Git revision, command, exit code, exact diagnostic, working directory and whether the change was staged. For a hook failure ask which installation enabled it and which documentation directory it covers. A minimal synthetic page and inventory entry are usually sufficient. Consumers can keep their product pages, private paths and credentials out of the report. [User guide](<User Guide.md>)

## Triage and escalation

### Definition

Which safe action follows from each customer symptom?

### Content

```mermaid
flowchart TD
  Report[Read command and diagnostic] --> Init{Initialization conflict?}
  Init -->|Yes| Root[Inspect the destination and its document inventory]
  Init -->|No| Diff{Only the staged check fails?}
  Diff -->|Yes| Snapshot[Compare the index with the working tree including referenced files]
  Diff -->|No| Rule{Diagnostic names a catalog section?}
  Rule -->|Yes| Section[Compare the page and inventory with the owning rule]
  Rule -->|No| Repro[Escalate a minimal reproducible case to the maintainer]
```

After applying the indicated correction, run the original command again. If the behavior contradicts the contract, give the maintainer the smallest reproducing fixture and both observed results. Possible tampering with a release follows the [incident plan](<../security/Incident Response Plan (IRP).md>).

## Closure

### Definition

When can the ticket be closed, and what evidence should be retained?

### Content

Record the revision, correction and successful rerun. For a staged discrepancy retain the results from both snapshots and the successful staged repair. If a code correction was necessary, link the fixed revision and regression test so another maintainer can verify it. The [index label case](<../engineering/defects/Defect Report - Document index labels.md>) shows the evidence for closing one such defect.
