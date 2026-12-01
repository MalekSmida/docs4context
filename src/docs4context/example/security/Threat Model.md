---
definition: Identifies assets, trust boundaries, threats, and mitigations.
created: 2026-11-28
updated: 2026-12-01
---

# Threat Model

## Assets and assumptions

### Definition

Which assets need protection, and what assumptions govern their use?

### Content

| Asset | Assumption |
| --- | --- |
| Booking ledger | Each financial mutation passes through the booking service. |
| Payment credentials | Processor tokens are held by the credential service. |
| Guest address | Private trip details are available only to authorized parties. |

## Data flow diagram (DFD) and trust boundaries

### Definition

What data crosses each trust boundary, who sends and receives it, and where are access or integrity checks performed?

### Content

```mermaid
flowchart LR
  Host[Host browser] -->|Session and booking ID| Edge
  Provider[Payment processor] -->|Signed event ID and amount| Verify
  subgraph Market[Marketplace trust boundary]
    Edge[Authenticate session] -->|Host identity| Booking[Check listing ownership]
    Verify[Verify provider signature] -->|Verified receipt| Booking
    Booking -->|Scoped booking read or deduplicated posting| DB[(Ledger)]
  end
```

## Threats and mitigations

### Definition

Which assets does each threat affect, and which controls mitigate it?

### Content

| Threat | Asset | Control |
| --- | --- | --- |
| Unauthorized cancellation | Guest funds and stay | Verify listing ownership and current booking state in transaction. |
| Duplicate settlement | Ledger balance | Deduplicate provider event ID and reconcile amount and currency. |
| Excessive case visibility | Guest data | Scope staff reads to assigned case and review access logs. |

## Residual risks

### Definition

Who owns the remaining risks, and how has each been addressed?

### Content

| Risk | Owner | Status |
| --- | --- | --- |
| Delayed provider evidence | Finance | Open until the statement and ledger match. |
| Support export retention | Privacy lead | Monthly access and expiry review. |

## Verification

### Definition

What evidence demonstrates that the controls work?

### Content

[Permissions](<Identity and Access Management (IAM).md>) · [Regression and replay tests](<../engineering/Test Plan.md>)
