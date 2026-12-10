---
definition: Explains how to prepare, run and verify the local development environment.
created: 2026-11-28
updated: 2026-12-10
---

# Development Guide

## Prerequisites

### Definition

Which tools and versions are required for local development?

### Content

| Tool | Version |
| --- | --- |
| Python | 3.12 for the fictional booking service. |
| PostgreSQL | 16 with a local disposable database. |
| Processor simulator | v1 receipts and idempotent lookup fixtures. |

## Layout

### Definition

Where are the main components of the repository?

### Content

```text
booking/       listing, hold and booking commands
payments/      refund outbox and receipt handling
fixtures/      LST-17 and paid booking BKG-1042
ops/           reconciliation commands
```

## Setup

### Definition

Which steps prepare a working development environment?

### Content

1. Start the local database and processor simulator.
2. Load a published listing and a paid booking before check-in in the fixture clock.
3. Use test processor credentials and run the booking and payments suites.

## Run and verify

### Definition

Which command runs the project locally, and what result confirms it works? For a web application, which local URL should a contributor open and what should appear there?

### Content

In the fictional fakebnb checkout, start the booking service from the repository root after loading the fixtures.

```sh
python -m booking.web --host 127.0.0.1 --port 8000
```

Open `http://localhost:8000/` in a browser. The listing page should show the published listing `LST-17`.

In a second terminal, verify the booking and payment fixtures.

```sh
python -m unittest booking.tests payments.tests
refundctl inspect --booking BKG-1042
# Before cancellation: confirmed, captured EUR 594.00, payout unreleased.
```

## Troubleshooting

### Definition

What causes each common symptom, and how can a contributor resolve it?

### Content

| Symptom | Cause | Remedy |
| --- | --- | --- |
| Cancellation rejected in fixture | Fixture clock passed check-in | Reset the fixture clock before the stay. |
| Refund remains pending | Simulator has not emitted settlement | Deliver one sandbox receipt and inspect again. |

## Change and review workflow

### Definition

Who proposes, reviews, authorizes and integrates changes, and how do contributors verify completion?

### Content

```mermaid
flowchart LR
    change[Engineer opens a change with a synthetic cancellation case] --> verify[Attach the verification result]
    verify --> money{Changes refund or payout eligibility?}
    money -->|Yes| payments[Payments reviewer approves]
    money -->|No| review[Team reviewer approves]
    payments --> accept[Release owner confirms operational acceptance]
    review --> accept
    accept --> expose[Expose the change and record the decision in the Release Plan]
```

Booking or Payments Engineering opens a reviewed change with a synthetic cancellation case and its verification result. Changes to refund or payout eligibility require a Payments reviewer. The release owner confirms operational acceptance before exposing the change and records the decision in the [Release Plan](<../product/release-plans/Release Plan - Refund visibility.md>).
