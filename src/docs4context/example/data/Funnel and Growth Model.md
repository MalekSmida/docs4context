---
definition: Models how customers move from acquisition to revenue and referral, with the event that marks each stage, its conversion metric, the results measured in each period and the evidence for each drop-off.
created: 2026-12-10
updated: 2026-12-10
---

# Funnel and Growth Model

## North Star metric and inputs

### Definition

Which single metric expresses the value customers receive, which input metrics drive it, and why does each matter?

### Content

| Metric | Role | Why it matters |
| --- | --- | --- |
| Completed stays | North Star | A completed stay is the value that both the guest and the host came for. |
| Checkout conversion | Input | It shows whether a guest who finds an available home can finish booking it. |
| Timely refund submission | Input | A guest whose stay was cancelled can rebook only when the refund is under way. |
| Repeat booking rate | Input | It shows whether the promise of a confirmed stay was kept. |

The [Metrics Dictionary](<Metrics Dictionary.md>) owns the formula and exclusions of each metric.

## Funnel stages

### Definition

Which stages does a customer pass through, what marks entry to each, and how is conversion to the next measured?

### Content

```mermaid
flowchart TD
    visit[Search visit] -->|opens a listing with a quoted total| listing[Listing view]
    listing -->|starts checkout for available dates| checkout[Eligible checkout session]
    checkout -->|obtains a ten-minute hold| hold[Hold placed]
    hold -->|charge captured before the hold expires| paid[Confirmed stay]
    paid -->|reaches check-in without a host cancellation| stay[Completed stay]
    stay -->|books again within 180 days| repeat[Repeat booking]
    stay -->|shares a listing that brings a new visitor| visit
```

| Stage | AARRR category | Entry event | Conversion metric | Owner |
| --- | --- | --- | --- | --- |
| Search visit | Acquisition | A visitor runs a search for dates. | Visits that open a listing | Marketing |
| Eligible checkout session | Activation | A guest starts checkout for available dates with a quoted total. | Listing views that start checkout | Discovery Engineering |
| Confirmed stay | Revenue | The quoted total is captured while the hold is active. | Holds that end in a captured charge | Booking team |
| Completed stay | Retention | The guest checks in and the host payout is released. | Confirmed stays that reach check-in | Marketplace Operations |
| Repeat booking | Retention | A guest with a completed stay confirms another. | Guests who book again within 180 days | Product |
| Shared listing | Referral | A visitor arrives from a link shared by a guest. | Completed stays followed by a shared visit | Marketing |

## Measured results

### Definition

What did each funnel metric measure in each period, where does each figure come from, and how has it changed?

### Content

```mermaid
xychart-beta
    title "Checkout conversion by month, in percent"
    x-axis [Mar, Apr, May]
    y-axis "Percent" 0 --> 6
    line [3.1, 3.4, 4.0]
```

| Period | Metric | Value | Source |
| --- | --- | --- | --- |
| March 2026 | Checkout conversion | 3.1% | Monthly analytics export |
| March 2026 | Completed stays | 3,700 | Booking ledger |
| April 2026 | Checkout conversion | 3.4% | Monthly analytics export |
| April 2026 | Completed stays | 3,950 | Booking ledger |
| May 2026 | Checkout conversion | 4.0% | [Organic search pilot report](<../operations/progress-reports/Progress Report - Organic search pilot.md>) |
| May 2026 | Completed stays | 4,200 | Booking ledger |

These fictional figures show the form. Add rows for each period and keep the earlier ones, so the page carries the history. A dated progress report explains what changed within a period.

## Drop-off diagnostics

### Definition

Where do customers leave, what evidence explains it, and what action follows?

### Content

| Stage | Drop-off | Evidence | Action |
| --- | --- | --- | --- |
| Listing view to checkout | Guests leave when the checkout total differs from the price they saw in search. | [Organic search plan](<../marketing/plans/Marketing Plan - Organic search.md>) | Correct the quoted-price examples and label fee inclusion. |
| Hold to confirmed stay | Holds expire before payment completes. | [Guest booking exceptions](<../product/capabilities/Capability Specification - Guest booking.md#exceptions>) | Keep the ten-minute hold and measure expiry by payment method. |
| Confirmed to completed stay | A host cancels before check-in. | [Refund visibility experiment](<experiments/Experiment Report - Refund visibility.md>) | Show the refund state on the receipt so the guest can rebook. |

## Retention and referral loops

### Definition

Which loops bring customers back or bring new ones, and what keeps each loop turning?

### Content

```mermaid
flowchart LR
    stay[Completed stay] --> trust[Guest trusts the confirmed dates and price]
    trust --> repeat[Repeat booking]
    repeat --> stay
    stay --> payout[Host is paid on time]
    payout --> supply[Host keeps the calendar open]
    supply --> stay
```

The guest loop depends on the promise of a confirmed stay. The host loop depends on a payout that matches the booking ledger.
