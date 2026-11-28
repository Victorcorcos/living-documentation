---
status: superseded
date: 2026-01-20
decision-makers: "Shipping team"
consulted: "Carrier support"
informed: "Ana Lima (product owner)"
---
# ADR-0003: Create the carrier shipment inside the checkout request

## Context and problem statement

A paid order must reach the carrier (R-SHP-01). The first release needed the simplest path that
shows the customer a tracking number on the confirmation page. Where should the shipment be
created?

**Builds on:** R-SHP-01, DEC-003

**Architectural significance:** dependencies (the checkout depends on an external API at request time); quality attributes (availability, latency).

## Decision drivers

- The confirmation page shows the tracking number.
- One team, one release: as little infrastructure as possible.

## Considered options

1. Call the carrier inside the checkout request, in the payment transaction
2. Create shipments asynchronously from a queue

## Decision outcome

Chosen option: "Call the carrier inside the checkout request", because it needs no queue and
shows the tracking number immediately.

### Consequences

- Good, because the customer sees the tracking number at once.
- Bad, because a slow or failing carrier makes the checkout slow or failing.

### Enforcement

| Fitness function | Status |
| --- | --- |
| — | none: superseded before a guard existed |

## Pros and cons of the options

### Call the carrier inside the checkout request

- Good, because it is simple.
- Bad, because the carrier's availability becomes the checkout's availability.

### Create shipments asynchronously from a queue

- Good, because the checkout never waits for the carrier.
- Bad, because it needs a queue, and the tracking number arrives later.

## More information

- [Contract](../../contract/README.md#routes): `POST /shipments`, the call this decision makes during checkout.

Supersedes: —
Superseded by: ADR-0004
