---
definition: Assesses the necessity, risks and safeguards of a processing activity that is likely to affect people’s privacy.
created: 2026-11-30
updated: 2026-12-01
---

# Data Protection Impact Assessment (DPIA) - Refund status

## Processing and purpose

### Definition

What processing is proposed, whose data is involved, and what benefit is intended?

### Content

The guest and Support need accurate information about the original charge, refund amount, destination and progress after a host cancellation. Expose a masked payment destination and a stable refund reference.

## Data flow diagram (DFD) and trust boundaries

### Definition

Where does personal data flow, and where does responsibility change hands?

### Content

```mermaid
flowchart LR
  Processor --> Handler[Verified receipt handler] --> Ledger
  Ledger --> Guest[Authenticated trip view]
  Ledger --> Support[Assigned case view]
```

## Necessity and alternatives

### Definition

Why is the data needed, and what less intrusive alternatives were considered?

### Content

A general booking label was insufficient to answer whether money had moved. A masked destination and amount distinguish the payment without exposing full payment credentials. Aggregated operations metrics omit guest identity.

## Risks and measures

### Definition

Which privacy harms could occur, which controls address them, and what risks remain?

### Content

| Risk | Measure | Residual issue |
| --- | --- | --- |
| Another guest sees a receipt | Per-booking authorization and access tests | Incorrect case assignment remains possible. |
| Excess detail in logs | Log stable IDs with restricted access | Case history still needs periodic review. |

## Consultation and outcome

### Definition

Who participated in the review, which questions remain open, and what was decided?

### Content

Privacy and Support reviewed a synthetic €594 receipt. Approve the pilot with access logging, masked destinations and a retention review after the first cohort. Escalate any cross-account access to Security.
