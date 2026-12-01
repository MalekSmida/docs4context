---
definition: Records a market study, the evidence for demand across segments and the limits on decisions drawn from it.
created: 2026-12-01
updated: 2026-12-01
---

# Market Research Report

## Research question and market boundary

### Definition

Which decision, market, geography, period, unit of analysis and exclusions define the study?

### Content

Which team should Docs4Context serve first? This desk study examines maintainers who already keep engineering or company knowledge in Git. The unit of analysis is a documented workflow in one organization. The evidence was reviewed on 1 December 2026 and has no geographic sampling frame. The decision is whether to prioritize keeping repository documentation useful after a code change. Pricing, procurement and the size of the developer-tools market fall outside the sample.

## Sources and method

### Definition

Which dated primary or secondary sources were used, how was the sample selected, and what can each source establish?

### Content

| Source | Date | Method | Coverage |
| --- | --- | --- | --- |
| [GitLab’s handbook practice](https://handbook.gitlab.com/handbook/about/) | Reviewed 1 Dec 2026 | Read how contributors propose changes and how colleagues find current processes. | One organization describing its own cross-function documentation. |
| [Spotify’s TechDocs practice](https://backstage.io/docs/features/techdocs/) | Reviewed 1 Dec 2026 | Examined the published authoring and discovery workflow for engineering documentation. | One platform team describing a service-documentation system it already uses. |

The external cases were selected because they publish their own practices. Each describes a working alternative. Neither organization was interviewed or asked to evaluate Docs4Context.

## Segments and demand evidence

### Definition

How do observed needs or behaviors vary by segment, what are the source and denominator, and what evidence could challenge the finding?

### Content

| Segment | Observed signal | Evidence | Limitation |
| --- | --- | --- | --- |
| Cross-function documentation maintainers | Contributors can review a change to an operating process as a merge request and link colleagues to its diff. | One self-report from GitLab. | Establishes a use for versioned knowledge. Their existing documentation may already meet the need. |
| Internal platform teams | Engineers author service documentation beside code and readers discover it through a service catalog. | One self-report from Spotify through TechDocs. | Publishing and discovery have value here. The source gives no evidence that these teams want prescribed Marketing or Legal pages. |

## Implications and open questions

### Definition

Which investment decision does the study support, what remains uncertain, and how will the owner test it?

### Content

The two published workflows support testing repository-based documentation with maintainers. Demand for this specific catalog remains unmeasured. A prospective trial should ask maintainers to adopt three pages, update those pages on the next relevant change and ask a second reader to trace the outcome. Record time spent, which pages they omit and whether they come back for that second edit. If regular maintainers can already answer the question from their existing docs, the case for imposing a catalog weakens. Independent adoption, repeat use and willingness to pay remain open questions. [Proposed research plan](<../../design/research-plans/User Experience (UX) Research Plan - Documentation adoption.md>)
