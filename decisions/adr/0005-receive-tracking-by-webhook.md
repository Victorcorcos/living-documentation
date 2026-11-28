---
status: proposed
date: 2026-11-20
decision-makers: "Shipping team"
consulted: "Carrier support"
informed: "Ana Lima (product owner)"
affects:
  - acme-shop:shipments/tracking_poller.py
---
# ADR-0005: Receive tracking statuses by webhook instead of polling

## Context and problem statement

`acme-shop` polls the carrier every 15 minutes for every open shipment
([shipment tracking](../../requirements/SHIPMENT_TRACKING.md)). Orders now reach thousands a
day: most calls return nothing new, and customers see a delivery up to 15 minutes late. The
carrier offers signed webhooks, but how they are signed is still open (Q-004). Should Acme
receive tracking by webhook?

**Builds on:** R-TRK-01, R-TRK-02, Q-004

**Architectural significance:** interfaces (a new inbound endpoint exposed to the carrier); quality attributes (freshness, cost, security of an unauthenticated entry point).

## Decision drivers

- A status reaches the customer within a minute.
- An inbound request is trusted only after its signature is verified.
- An unknown status still blocks the update instead of guessing (R-TRK-02).

## Considered options

1. Keep polling every 15 minutes
2. Receive signed webhooks, and keep a daily poll as a safety net

## Decision outcome

Proposed option: "Receive signed webhooks, and keep a daily poll as a safety net", pending the
carrier's answer on signatures (Q-004).

### Consequences

- Good, because statuses arrive within seconds and most polling calls disappear.
- Bad, because Acme exposes an endpoint on the internet, which must reject unsigned requests.

### Enforcement

| Fitness function | Status |
| --- | --- |
| FF-ARCH-02 | proposed: a webhook whose signature fails verification changes no order |

## Pros and cons of the options

### Keep polling every 15 minutes

- Good, because it already works.
- Bad, because cost grows with orders, and statuses stay up to 15 minutes late.

### Receive signed webhooks, and keep a daily poll as a safety net

- Good, because fresh statuses at a fraction of the calls.
- Bad, because it depends on an answer the carrier has not given yet.

## More information

- [Contract](../../contract/README.md): the snapshot does not describe webhooks yet.

Supersedes: —
Superseded by: —
