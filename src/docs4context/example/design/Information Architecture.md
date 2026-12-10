---
definition: Describes how the product’s pages and content are organized, labelled and addressed.
created: 2026-12-10
updated: 2026-12-10
---

# Information Architecture

## Site map

### Definition

Which pages or screens exist, and how are they arranged?

### Content

```mermaid
flowchart TD
    home[Home and search] --> results[Search results]
    results --> listing[Listing page]
    listing --> checkout[Checkout]
    checkout --> receipt[Booking receipt]
    home --> trips[Trips]
    trips --> receipt
    receipt --> case[Support case]
    home --> help[Help center]
    home --> host[Host dashboard]
    host --> calendar[Calendar]
    host --> listings[Listings and drafts]
    host --> payouts[Payouts]
```

Guests and hosts share the home page. Everything under the host dashboard requires a host account.

## Content types

### Definition

Which kinds of content exist, what is each for, who owns it, and where does it appear?

### Content

| Content type | Purpose | Owner | Location |
| --- | --- | --- | --- |
| Listing | Describe a home, its photos and its price breakdown | The host, after review approval | Search results and the listing page |
| Receipt | Record the accepted price, dates, currency and refund state | Booking team | Trips and the booking email |
| Help article | Explain a policy or a task | Support | Help center and case replies |

## Navigation and labels

### Definition

Which navigation components exist, and which label leads to each destination?

### Content

| Component | Label | Destination |
| --- | --- | --- |
| Guest header | Trips | List of the guest’s bookings |
| Guest header | Help | Help center |
| Booking receipt | Get help with this booking | Support case with the booking reference filled in |
| Host header | Calendar | Calendar of the host’s listings |
| Host header | Payouts | Payout list |

## URL scheme

### Definition

How are addresses formed, and which rule keeps each stable?

### Content

| Pattern | Content type | Rule |
| --- | --- | --- |
| `/homes/{listing-id}` | Listing | The identifier stays the same when the host changes the title. |
| `/trips/{booking-reference}` | Receipt | Only the guest and the host of the booking can open it. |
| `/help/{article-slug}` | Help article | A renamed article redirects from its previous address. |

## Taxonomy and metadata

### Definition

Which categories or metadata classify content, and where is each used?

### Content

| Facet | Values | Used for |
| --- | --- | --- |
| Home type | Entire home, private room | Search filter |
| Publication state | Draft, in review, published | Host listing list and search eligibility |
| Refund state | Pending, settled | Receipt and case view |
