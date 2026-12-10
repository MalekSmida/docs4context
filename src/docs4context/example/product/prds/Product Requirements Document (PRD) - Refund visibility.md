---
definition: Specifies the problem, intended outcome, requirements and success measures of a proposed product capability.
created: 2026-11-30
updated: 2026-12-01
---

# Product Requirements Document (PRD) - Refund visibility

## Problem and opportunity

### Definition

Who experiences the problem, and what evidence shows its impact?

### Content

In a fictional moderated study, four of six guests interpreted “cancelled” as proof that their bank had credited the refund. Three delayed rebooking while looking for the money. [Research report](<../../design/research-reports/User Experience (UX) Research Report - Refund visibility.md>)

## Goals and non-goals

### Definition

What outcome is intended, and where does the work stop?

### Content

Make the amount, destination and progress visible from Trips and allow immediate rebooking. Processor settlement and bank posting remain separate events. The pilot changes the receipt presentation only.

## Users and stories

### Definition

Who are the actors, what do they want to accomplish, and what result can they observe?

### Content

| Actor | Story | Acceptance |
| --- | --- | --- |
| Guest | Understand where €594 went | Receipt shows original charge, refund reference, current status and last update. |
| Support agent | Explain pending versus settled | Case view and guest receipt agree on the instruction. |

## Actor-to-goal diagram

### Definition

Which goals sit inside the system boundary, and which outside actors can achieve each one? The Mermaid subgraph marks the boundary.

### Content

The pilot changes what the guest and Support see. Host cancellation creates the refund obligation, and Finance verifies its settlement. These existing capabilities define the boundary of the receipt change.

```mermaid
flowchart LR
  Host[Host]
  Guest[Guest]
  Support[Support agent]
  Finance[Finance analyst]
  subgraph Market[fakebnb marketplace]
    Cancel(Cancel an eligible stay)
    Inspect(View refund amount and status)
    Rebook(Book a replacement stay)
    Reconcile(Reconcile the settled refund)
  end
  Host --> Cancel
  Guest --> Inspect
  Guest --> Rebook
  Support --> Inspect
  Finance --> Reconcile
```

## User workflow

### Definition

Which path should the user take, and where do they make decisions?

### Content

```mermaid
flowchart LR
  Trips --> Cancelled --> Details[Check amount and destination]
  Details --> Search[Rebook immediately]
  Details --> Support[Ask about overdue refund]
```

## Lifecycle

### Definition

Which states and transitions are valid for the affected entity?

### Content

```mermaid
stateDiagram-v2
  [*] --> Pending: cancellation committed
  Pending --> Settled: verified settlement
  Settled --> [*]
```

## Requirements and edge cases

### Definition

What functional behavior, quality constraints and failure outcomes are required?

### Content

| Condition | Required outcome |
| --- | --- |
| Duplicate provider receipt | No duplicate posting or guest alert. |
| Refund delayed | Show pending and allow replacement search. |
| Keyboard-only guest | Reach refund details and rebooking using labelled controls. |

## Success metrics

### Definition

What are the baseline, target and observation window for the change?

### Content

| Metric | Baseline | Target | Window |
| --- | --- | --- | --- |
| Correctly explains refund status | 2 of 6 in discovery | At least 5 of 6 in moderated retest | First pilot week |
| Refund-related contacts | 24 per 100 host cancellations | At most 18 per 100 | 28 days after exposure |

## Rollout and open questions

### Definition

Which dependencies, release gates and decisions still need attention?

### Content

Version 1.1 shipped to the eligible EUR pilot. The acceptance case covers the receipt and rebooking action. A reduction in production contacts requires the full 28-day window and remains unverified in the pilot record. [Release gates](<../release-plans/Release Plan - Refund visibility.md>) · [Experiment results](<../../data/experiments/Experiment Report - Refund visibility.md>)
