---
definition: Explains system boundaries, building blocks, critical interactions and design constraints.
created: 2026-11-30
updated: 2026-12-01
---

# System Architecture Document (SAD)

## Purpose and boundary

### Definition

What does the system do, and where does its ownership end?

### Content

fakebnb owns availability, booking state, refund instructions and its accounting ledger. The payment processor owns rail-level settlement. Web and operator views read the same booking facts and can show different stages of the stay and the money movement.

## System context diagram in the C4 model

### Definition

Who uses the system, and which external systems interact with it?

### Content

```mermaid
flowchart LR
  Host[Host] -->|Publishes listings and manages stays| Market[fakebnb marketplace]
  Guest[Guest] -->|Books a stay and tracks refunds| Market
  Support[Support agent] -->|Reviews booking cases| Market
  Market -->|Requests charges and refunds| Processor[External payment processor]
  Processor -->|Confirms settlement| Market
```

## C4 container diagram

### Definition

Which applications and data stores are inside the system, what does each do, and how do they communicate?

### Content

Two guests can see the same night in Search. The Booking service resolves the listing to its owning store and decides the hold in one transaction. Search consumes public calendar changes asynchronously.

```mermaid
flowchart LR
  Web --> CDN[CDN for approved public photos]
  Web --> Search[Search API] --> Index[(Public search projection and query cache)]
  Web --> Booking[Booking API] --> Route[Listing placement directory]
  Booking -->|One authoritative write| DB[(Owning PostgreSQL primary)]
  DB -->|Committed outbox| Relay[Outbox relay] --> Bus[Public calendar topic]
  Bus --> Projector[Search projector] --> Index
  Jobs[Payments worker] --> DB
  Jobs --> Provider[Payment processor]
  Provider --> Callback[Receipt handler] --> DB
```

Each PostgreSQL placement contains the inventory, financial records and outbox for its listings. The placement directory maps globally unique listing IDs to a store and tenant. If the directory or the assigned primary is unavailable, booking fails closed. Search can continue to serve eligible public inventory. [Physical topology](<Deployment Topology.md>) · [Tenant routing](<Tenant Architecture.md>)

## Responsibilities

### Definition

Who owns each building block, and where is its source?

### Content

| Building block | Owner | Source |
| --- | --- | --- |
| Booking API | Marketplace Engineering | [Booking rules](<../../product/capabilities/Capability Specification - Guest booking.md>) |
| Payments worker | Payments Engineering | [Runtime](<Runtime Interactions.md>) |
| Receipt handler | Payments Engineering | [Events](<../interfaces/Events and Messaging.md>) |
| Search API and projector | Discovery Engineering | [Public calendar contract and replay](<../interfaces/Events and Messaging.md>) |
| Listing placement and database provisioning | Platform on-call | [Placement and restore boundary](<Tenant Architecture.md#isolation>) |

## Constraints and strategy

### Definition

Which constraints and decisions shape the architecture?

### Content

A processor outage must leave a valid cancelled booking and a durable refund obligation. Commit the payout block and refund instruction in the booking transaction. [Decision record](<decisions/Architecture Decision Record (ADR) - 001 - Refund outbox.md>)

## Package dependency diagram

### Definition

Which packages or modules depend on each other, in which direction, and what rule determines where a change belongs?

### Content

Arrows run from the importing module to the module it depends on. The cancellation handler records the refund obligation through the outbox contract in the booking transaction. The payments worker owns provider calls. A change to retry behavior belongs in the worker and can ship without modifying the booking policy.

```mermaid
flowchart LR
  Cancel[booking.cancellation] --> Policy[booking.policy]
  Cancel --> Outbox[payments.outbox]
  Worker[payments.worker] --> Outbox
  Worker --> Adapter[payments.processor]
  Ops[ops.reconcile] --> Ledger[payments.ledger]
```

[Refund outbox decision](<decisions/Architecture Decision Record (ADR) - 001 - Refund outbox.md>) · [Runtime messages](<Runtime Interactions.md>)

## C4 component diagram

### Definition

Which components make up the container, and how are their responsibilities divided?

### Content

Inside the Booking API, the command handler, policy, persistence adapter and receipt projection have separate responsibilities. The worker consumes the outbox outside this container.

```mermaid
flowchart LR
  subgraph API[Booking API]
    Handler[Cancellation handler] --> Policy[Ownership and check-in policy]
    Handler --> Repo[Booking transaction repository]
    Query[Receipt query] --> View[Guest and staff projection]
  end
  Repo -->|Booking and outbox writes| DB[(Primary store)]
  View -->|Read booking and refund| DB
```

## Runtime and deployment

### Definition

Where are the system’s interaction sequences and physical topology documented?

### Content

[Runtime interactions](<Runtime Interactions.md>) · [Deployment topology](<Deployment Topology.md>)
