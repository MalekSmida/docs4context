---
definition: Records a market study, the evidence for demand across segments and the limits on decisions drawn from it.
created: 2026-11-30
updated: 2026-12-01
---

# Market Research Report - Independent host demand

## Research question and market boundary

### Definition

Which decision, market, geography, period, unit of analysis and exclusions define the study?

### Content

Should fakebnb recruit independent hosts in Harbor District and Old Town before buying more guest traffic? The May 2026 study covers one-home operators offering short stays in EUR. Count one listing per host. Exclude property managers with multiple homes and owners offering only monthly leases. Marketing needs evidence that hosts experience a recurring problem and will commit dates to a pilot.

## Sources and method

### Definition

Which dated primary or secondary sources were used, how was the sample selected, and what can each source establish?

### Content

| Source | Date | Method | Coverage |
| --- | --- | --- | --- |
| H01 · [Host interview counts](<evidence/Study observations - Host interviews.csv>) | 2026-05-08 | Deduplicated 24 eligible Harbor District listings, invited 12 hosts and interviewed 8. Asked about their last conflicting date request before describing the pilot. | Recruitment used the team's reachable contacts. Five interviewees recalled a conflict and three volunteered. |
| H02 · [Host interview counts](<evidence/Study observations - Host interviews.csv>) | 2026-05-08 | Applied the same criteria to 16 Old Town listings, invited 8 hosts and interviewed 6. | Four interviewees recalled a conflict and two volunteered. |
| [Guest receipt study](<../../design/research-reports/User Experience (UX) Research Report - Refund visibility.md>) | May 2026 pilot research | Reviewed six moderated cancellation sessions for evidence of the guest consequences of a disrupted stay. | The task tested receipt comprehension. Guest willingness to pay and host adoption remain unmeasured. |

All counts represent a fictional worked study. A volunteer agreed to a follow-up call. The interview did not require publication of a listing.

## Segments and demand evidence

### Definition

How do observed needs or behaviors vary by segment, what are the source and denominator, and what evidence could challenge the finding?

### Content

| Segment | Observed signal | Evidence | Limitation |
| --- | --- | --- | --- |
| Harbor District independent hosts | Five of eight interviewees described competing requests for the same nights. Three of eight agreed to a pilot call. | H01, 12 invitations | Four invited hosts did not participate. Owners struggling with calendars may have been more willing to respond. |
| Old Town independent hosts | Four of six described the same scheduling problem. Two of six agreed to follow-up. | H02, 8 invitations | Interviewees could be satisfied with their current workaround once onboarding costs are clear. |

Nine of fourteen interviewees reported the problem. Marketing can use their accounts to design onboarding. The five volunteers give the team a way to measure whether stated interest translates into bookable inventory.

## Market size and assumptions

### Definition

Does the evidence support a size estimate? If so, what are the unit, calculation, inputs, assumptions and sensitivity?

### Content

The reachable inventory in this study is 40 eligible homes. If all 40 participate and each offers 6–10 nights per month, they would supply 240–400 listing-nights per month. At assumed take-up of 25–40%, the scenario yields 60–160 booked nights per month. At the same assumptions, participation by only the five volunteers would yield 7.5–20 expected booked nights per month. Participation, nights offered and take-up are assumptions. The interviews establish neither actual bookings nor the total addressable market outside these districts.

## Market ecosystem map

### Definition

Which relationships among buyers, suppliers and intermediaries explain demand, and which exchanges influence the decision?

### Content

```mermaid
flowchart LR
  Host[Independent host] -->|Offers available nights| Market[fakebnb]
  Guest[Guest with dates] -->|Requests a priced stay| Market
  Market -->|Confirms occupied dates| Host
  Guest -->|Requests the same dates directly| Host
  Market -->|Sends payment instruction| Processor[Payment processor]
  Processor -->|Returns settlement evidence| Market
```

A direct inquiry and a marketplace booking can compete for the same four nights. That explains why host calendar accuracy matters to guest acquisition. More traffic has limited value when the host cannot honor the quoted stay.

## Implications and open questions

### Definition

Which investment decision does the study support, what remains uncertain, and how will the owner test it?

### Content

The Marketing lead will invite the five volunteers to publish available dates and track how many listings reach a first confirmed stay. Review after 30 days. If hosts publish but guests do not book, inspect price and qualified traffic. If hosts decline to publish, follow up on the effort of maintaining availability before expanding recruitment. The [Marketing Strategy](<../Marketing Strategy.md>) owns the channel investment decision.

The reported date conflicts also informed the [host-calendar pilot proposal](<../../product/prds/Product Requirements Document (PRD) - Host calendar pilot.md>). Ask the five volunteers whether they will try manual blocks. Track subsequent enrollment and continued use separately from willingness to take a call.
