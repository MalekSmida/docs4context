---
definition: Specifies the problem, intended outcome, requirements and success measures of a proposed product capability.
created: 2026-12-01
updated: 2026-12-01
---

# Product Requirements Document (PRD) - Host calendar pilot

## Problem and opportunity

### Definition

Who experiences the problem, and what evidence shows its impact?

### Content

Should fakebnb let an independent host reserve dates for a booking arranged directly with a traveller? In the fictional research, 9 of 14 interviewed hosts recalled competing requests for the same dates. Five agreed to a follow-up call. An inquiry can fall through, so closing a night too early can cost the host a marketplace booking. Promising the night twice can strand a guest who has already paid. Product proposes a small, manually operated pilot. Recruitment, release and the 30-day evaluation are pending. [Host research](<../../marketing/market-research/Market Research Report - Independent host demand.md>)

## Goals and non-goals

### Definition

What outcome is intended, and where does the work stop?

### Content

Let hosts make a direct commitment with confidence and preserve the existing guest’s ten-minute hold or confirmed stay. The pilot covers enrolled one-home hosts, manual blocks and whole listing-local nights. Direct-channel messages, payments and refunds stay with the host. Automatic calendar imports, price synchronization and new cancellation entitlements are outside the pilot.

## Users and stories

### Definition

Who are the actors, what do they want to accomplish, and what result can they observe?

### Content

| Actor | Story | Acceptance |
| --- | --- | --- |
| Independent host | I want to answer a direct inquiry without losing an available night. | Reading an inquiry leaves the calendar open. When ready to accept, I can block all the selected nights and see confirmation before promising them. |
| Guest holding a quote | I need the full time shown at checkout. | An attempted host block preserves my original hold and deadline. I can complete payment until the hold expires. |
| Guest with a confirmed stay | I need to know if the host can still honor my stay. | A competing block cannot displace me. The existing cancellation flow displays the refund consequence and requires the host’s separate confirmation. |

## Actor-to-goal diagram

### Definition

Which goals sit inside the system boundary, and which outside actors can achieve each one? The Mermaid subgraph marks the boundary.

### Content

```mermaid
flowchart LR
  Host[Listing host] --> Block
  Guest[Marketplace guest] --> Pay
  Host --> Cancel
  subgraph Market[fakebnb]
    Block[Block free dates for a direct booking]
    Pay[Confirm the existing guest hold]
    Cancel[Review and confirm a host cancellation]
  end
```

## User workflow

### Definition

Which path should the user take, and where do they make decisions?

### Content

```mermaid
flowchart TD
  Ask[Direct traveller asks about Saturday] --> Decide{Host ready to accept?}
  Decide -->|Still discussing| Open[Leave the dates unchanged]
  Decide -->|Ready| Check[Check all nights in the owning store]
  Check -->|Free| Save[Commit block then confirm with direct traveller]
  Check -->|Held| Wait[Show deadline and ask host to recheck]
  Wait --> Check
  Check -->|Confirmed| Keep[Keep the stay and offer different dates]
```

If the host elects to cancel a confirmed stay, the existing cancellation screen must show the financial consequence before confirmation. [Host journey and handoffs](<../../design/journey-maps/Customer Journey Map - Guest stay.md>)

## Lifecycle

### Definition

Which states and transitions are valid for the affected entity?

### Content

```mermaid
stateDiagram-v2
  [*] --> Available
  Available --> Available: Direct inquiry
  Available --> Blocked: Host commits direct block
  Blocked --> Available: Host releases block
  Available --> Held: Guest claims night
  Held --> Available: Hold expires unpaid
  Held --> Confirmed: Guest pays in time
  Confirmed --> Available: Eligible cancellation commits
```

These are states of a listing-night. The direct traveller’s agreement remains outside fakebnb. A new block requires a fresh check after any release.

## Requirements and edge cases

### Definition

What functional behavior, quality constraints and failure outcomes are required?

### Content

| Class | Condition | Required outcome | Acceptance check |
| --- | --- | --- | --- |
| Functional (FR-1) | A direct traveller inquires and the host takes no action. | The night remains available. | Compare the calendar revision before and after the inquiry. It is unchanged. |
| Functional (FR-2) | The host submits a date range with one active guest hold. | Reject the whole block, show the existing deadline, and let the host check again. | Try two nights, one free and one held. The free night stays open. Expiry alone creates no block. |
| Functional (FR-3) | A guest confirms before the host retries. | Preserve the stay and offer different dates. Only an explicit, eligible host cancellation can release it. | Open the cancellation review, read the full refund and leave. Verify the booking stays confirmed and no refund is created. |
| Functional (FR-4) | All nights are free, or a host retries after losing the successful response. | Commit one block across the range and return the same result on the matching retry. | Submit the original request twice and inspect the same block reference and night set. |
| Non-functional (NFR-1), freshness | Search projects a committed block or release. | Apply it and invalidate affected cached results within five seconds for 99% of committed changes over a rolling 28 days. | Compare commit and invalidation timestamps, including overdue unapplied events. Eligibility at checkout always comes from the primary. [Service objective](<../../platform/Service Level Objectives (SLOs).md>) |
| Non-functional (NFR-2), privacy | A host inspects a conflict or retries another host’s listing ID. | Show an authorized owner only dates and hold expiry for an unconfirmed guest. Deny an unrelated host access. | Inspect both responses. Neither may disclose the holding guest’s name, contact details or payment reference. [Access rules](<../../security/Identity and Access Management (IAM).md>) |

## Success metrics

### Definition

What are the baseline, target and observation window for the change?

### Content

| Metric | Baseline | Target | Window |
| --- | --- | --- | --- |
| Conflict-related host cancellations per 100 confirmed stays | Same enrolled hosts’ bookings confirmed in the 30 days before activation. Value pending. | Lower than baseline, with counts and unresolved bookings reported. | Compare with bookings confirmed in the first 30 days after activation and follow each cohort through original check-in. |
| Enrolled hosts maintaining availability at day 30 | No enrolled cohort yet. | Proposed feasibility threshold of at least 80%. Show the count alongside the percentage. | At least one dated, deliberate calendar correction or confirmation of accuracy in days 24–30. |

[Metric definitions](<../../data/Metrics Dictionary.md>) · [Pilot evidence and decision](<../../data/experiments/Experiment Report - Host calendar pilot.md>)

## Rollout and open questions

### Definition

Which dependencies, release gates and decisions still need attention?

### Content

Before enrollment, Booking must demonstrate the hold-versus-block race on the same authoritative inventory and Support must verify the cancellation preview. Ask the five volunteers whether they will participate and record actual enrollments. Pause the pilot on any displaced confirmed stay or shortened hold. Review host participation at day 30 and cancellation outcomes when the booking cohorts mature. Low event counts call for more observation before expansion. [Capability acceptance cases](<../capabilities/Capability Specification - Direct booking blocks.md>)
