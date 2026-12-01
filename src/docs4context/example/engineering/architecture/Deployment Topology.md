---
definition: Describes provisioned infrastructure, environments, and network topology.
created: 2026-11-28
updated: 2026-12-01
---

# Deployment Topology

## Environments

### Definition

Which environments are used to deliver the service?

### Content

| Environment | Purpose |
| --- | --- |
| Local | Disposable booking fixtures and a simulated processor. |
| Staging | Exercise the signed callback and timeout flows in the provider sandbox. |
| Production | Process live bookings using separately issued credentials. |

## Deployment diagram

### Definition

Where do workloads and data stores run, which failure boundaries contain them, and which connections survive a partial outage?

### Content

```mermaid
flowchart LR
  Guest --> CDN[CDN for published photos] --> Media[Public media origin]
  Guest --> Ingress
  subgraph EU[EU application region]
    subgraph K8s[Kubernetes cluster across two zones]
      Ingress --> Search[Search pods]
      Ingress --> Booking[Booking pods]
      Ingress --> Callback[Receipt handler]
      Events[Outbox relays] --> Topic[Calendar topic]
      Topic --> Project[Search projector pods]
      Workers[Placement-scoped payment workers]
    end
    Booking --> Directory[(Placement directory)]
    Booking --> Pool[(Pooled primary)]
    Booking --> Dedicated[(PM-07 primary)]
    Callback --> Dedicated
    Callback --> Pool
    Workers --> Dedicated
    Workers --> Pool
    Events --> Pool
    Events --> Dedicated
    Project --> Index[(Public search index)]
    Search --> Cache[(Query cache)]
    Search --> Index
  end
  Workers --> Provider[Payment processor]
  Provider --> Ingress
```

The two database arrows from a workload represent separate routes. A request selects one placement and uses its scoped identity. The managed primary in each placement has a standby in the other zone. Losing PM-07 stops new holds for its listings. Failover fences its old primary before promoting its standby. The pooled primary can continue accepting unrelated holds. A projector outage delays public results while both primaries still enforce inventory ownership.

## Resources

### Definition

Who provisions each resource and owns its state?

### Content

| Resource | Provisioner | State owner |
| --- | --- | --- |
| Web API and workers | Release pipeline | Marketplace Engineering |
| Database and backups | Platform provisioning | Platform on-call |
| Processor credentials | Restricted secrets store | Payments on-call |
| Search and Booking deployments | Platform configures independent pod and database connection limits | Discovery owns search load. Booking owns hold admission. |
| PM-07 database, EU backup vault and encryption key | Platform provisions the dedicated placement before its first listing is published | Platform verifies the placement and key on restore. |
| CDN and public media origin | Media pipeline publishes approved, versioned photos | Discovery owns cache keys and purge acknowledgments. |

## Network paths

### Definition

Which connections are permitted between network locations?

### Content

| Source | Destination | Purpose |
| --- | --- | --- |
| Edge | API | Authenticated booking requests and verified provider callbacks. |
| Worker | Processor | Submit refunds and look up receipts by stable reference. |
| Public edge | Media origin | Cache approved versioned photos for up to 24 hours. Purge withdrawn objects at the origin and CDN. |
| Guest app | Search API or authenticated Booking API | Search uses a five-second internal query cache. The CDN bypasses API traffic. Hold, receipt and support responses use `Cache-Control: no-store`. |
| Booking or case reader | Assigned tenant primary | Resolve placement server-side. Deny access when the placement or resource authorization cannot be verified. |

## Environment differences

### Definition

Which differences between deployment environments affect the service?

### Content

| Environment | Difference |
| --- | --- |
| Staging | Deterministic simulated settlement delays, synthetic guests and test tokens. |
| Production | Real deadlines and reconciliation against the daily processor statement. |
