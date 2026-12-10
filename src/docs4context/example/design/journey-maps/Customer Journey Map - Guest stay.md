---
definition: Traces a user outcome across steps, actors, and handoffs.
created: 2026-11-28
updated: 2026-12-01
---

# Customer Journey Map - Guest stay

## Actors and goals

### Definition

Who participates in the journey, and what outcome does each participant want?

### Content

| Actor | Goal |
| --- | --- |
| Host | List a verified home and know when earnings become payable. |
| Host handling a direct inquiry (proposed pilot) | Promise dates to a direct traveller only after checking whether a marketplace guest has a claim. |
| Guest | Secure the dates, understand the total, and recover if the host cancels. |

## Stages

### Definition

What happens between the initial trigger and the outcome?

### Content

```mermaid
flowchart LR
  Draft[Host submits listing] --> Review[Reviewer approves] --> Search[Guest finds home] --> Hold[Hold nights] --> Paid[Confirm payment]
  Paid --> Stay[Check in and pay host]
  Paid --> Cancel[Host cancels] --> Rebook[Guest rebooks while refund settles]
```

The proposed host-calendar pilot introduces a decision before a host promises a direct stay. On 10 September the host of LST-17 is asked about Saturday night while a guest has until 09:10 UTC to pay. The host can tell the direct traveller when they will check back without revealing who is holding the night.

```mermaid
flowchart LR
  Ask[Direct inquiry] --> Discuss[Keep dates unchanged during discussion]
  Discuss --> Check[Host requests block before accepting]
  Check -->|Free| Commit[Confirm direct stay after block succeeds]
  Check -->|Guest hold| Wait[Tell traveller when to check back]
  Wait --> Check
  Check -->|Paid stay| Other[Keep booking and offer other dates]
```

[Worked branch outcomes](<../../product/capabilities/Capability Specification - Direct booking blocks.md#examples>)

## Handoffs

### Definition

Where does responsibility pass from one participant to another?

### Content

| Stage | Actor | Outcome |
| --- | --- | --- |
| Publication | Reviewer | Approved revision is discoverable. |
| Checkout | Guest and processor | Paid confirmation replaces the hold. |
| Disrupted stay | Host and Support | Guest sees refund status and can search again. |
| Proposed direct booking | Host to direct traveller | A committed block lets the host confirm externally. A pending marketplace hold leaves the direct request unanswered until the host has rechecked. |

## Recovery paths

### Definition

How can a participant resume a blocked journey?

### Content

| Condition | Recovery |
| --- | --- |
| Expired hold | Recheck dates before offering a new quote. |
| Proposed block encounters a confirmed stay | Offer different dates. If the host elects to displace the guest, show the full refund in the separate host-cancellation review and require explicit confirmation. |
| Host cancellation | Open replacement search with the original dates and display the original refund separately. |
| Settlement inquiry | Support checks the refund reference in booking history. |
