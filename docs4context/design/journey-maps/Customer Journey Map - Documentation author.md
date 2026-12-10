---
definition: Traces a user outcome across steps, actors, and handoffs.
created: 2026-11-30
updated: 2026-12-01
---

# Customer Journey Map - Documentation author

## Actors and goals

### Definition

Who participates in the journey, and what outcome does each participant want?

### Content

| Actor | Goal |
| --- | --- |
| Maintainer | Seed an example without overwriting project files. |
| Author | Replace a sample with reviewed project facts. |
| Reviewer | Inspect the content and validate the proposed commit. |

## Stages

### Definition

What happens between the initial trigger and the outcome?

### Content

```mermaid
flowchart LR
    init[Initialize] --> edit[Edit page or inventory] --> check[Check working tree] --> stage[Stage changes] --> review[Check and review commit]
```

## Handoffs

### Definition

Where does responsibility pass from one participant to another?

### Content

| Stage | Actor | Outcome |
| --- | --- | --- |
| Adoption | Maintainer | Commits the documentation folder. |
| Review | Author | Stages pages, referenced files, and applicability reasons together. |

## Recovery paths

### Definition

How can a participant resume a blocked journey?

### Content

| Condition | Recovery |
| --- | --- |
| Destination collision | Choose an unused root or resolve the named conflicts. |
| Staged check still reports a repaired heading | Stage the repaired page and run the staged check again. |
