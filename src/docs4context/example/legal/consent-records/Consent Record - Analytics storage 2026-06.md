---
definition: Records how consent is requested, what people were shown, what is stored for each decision and how the mechanism was verified, as it stood on a date.
created: 2026-12-10
updated: 2026-12-10
---

# Consent Record - Analytics storage 2026-06

## Scope and date

### Definition

Which service, audience and purposes does this record cover, and on which date was it captured?

### Content

This fictional record covers the consent banner for analytics storage on fakebnb’s guest web pages in the EU, as published on 2026-06-02. Storage that the service needs, such as the session and the booking hold, does not depend on consent. [Cookie Notice](<../Cookie Notice.md>)

## Consent workflow

### Definition

Which steps does a person go through to give, refuse or withdraw consent?

### Content

```mermaid
flowchart TD
    first[First visit without a stored choice] --> banner[Banner with Accept, Refuse and Choose purposes]
    banner -->|Accept| granted[Store the choice and load analytics]
    banner -->|Refuse| refused[Store the choice and load no analytics]
    banner -->|Choose purposes| panel[Purpose panel with analytics off by default]
    panel -->|turns analytics on| granted
    panel -->|leaves analytics off| refused
    granted -->|Privacy choices link in the footer| panel
    refused -->|Privacy choices link in the footer| panel
```

Refusing takes one action, the same as accepting. No analytics request leaves the page before a choice is stored. A person withdraws through the footer link, and the withdrawal takes effect on the next page view.

## Information presented

### Definition

Which text and choices were shown at the time, and where is a copy kept?

### Content

| Item | Version | Evidence |
| --- | --- | --- |
| Banner text and buttons | 2026-06-02 | Screenshot in the restricted privacy evidence folder |
| Purpose panel | 2026-06-02 | Screenshot in the restricted privacy evidence folder |
| Cookie Notice | Published 2026-06-02 | [Cookie Notice](<../Cookie Notice.md>) |

## Recorded proof

### Definition

What is stored for each decision, and how can one person’s decision be demonstrated?

### Content

| Field | Meaning | Source |
| --- | --- | --- |
| Choice | Accepted or refused, for each purpose | Consent cookie and consent log |
| Time | When the choice was stored, in UTC | Consent log |
| Notice version | The banner and notice version shown | Consent cookie |
| Visitor identifier | A random identifier that links a choice to a browser without naming the person | Consent cookie |

To demonstrate one decision, the privacy team looks up the visitor identifier in the consent log and reads the choice, time and notice version.

## Verification

### Definition

Which checks confirmed that refusal and withdrawal work, and what did each show?

### Content

| Check | Result | Evidence |
| --- | --- | --- |
| First visit before any choice | No analytics storage was set and no analytics request was sent. | Browser storage and network capture of 2026-06-02 |
| Refuse, then open three pages | No analytics request was sent. | Network capture of 2026-06-02 |
| Accept, then withdraw from the footer | Analytics stopped on the next page view. | Network capture of 2026-06-02 |
