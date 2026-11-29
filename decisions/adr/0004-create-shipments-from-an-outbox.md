---
status: accepted
date: 2026-03-05
decision-makers: "Shipping team"
consulted: "Carrier support"
informed: "Ana Lima (product owner)"
affects:
  - acme-shop:checkout/payment.py
  - acme-shop:shipments/outbox_worker.py
  - acme-shop:shipments/parcel_client.py
---
# ADR-0004: Create shipments from an outbox, after the payment commits

## Context and problem statement

[ADR-0003](0003-create-shipments-inside-checkout.md) called the carrier inside the checkout
request. On 2026-02-27 the carrier was down for 40 minutes, and every checkout failed with it:
customers could not pay because a parcel could not be booked. A paid order must still reach the
carrier exactly once (R-SHP-01, R-SHP-02), but a carrier outage must never fail a payment
(R-SHP-03). How should a paid order become a shipment?

**Builds on:** R-SHP-01, R-SHP-02, R-SHP-03, DEC-001, ADR-0003

**Architectural significance:** dependencies (removes the carrier from the payment path); quality attributes (availability of checkout, exactly-once shipping); structure (a new outbox and worker).

## Decision drivers

- A carrier outage never fails a checkout (R-SHP-03).
- Every paid order ships exactly once, even after retries (R-SHP-02, DEC-001).
- The tracking number may arrive by email instead of on the confirmation page.

## Considered options

1. Keep calling the carrier inside the checkout (ADR-0003), with a shorter timeout
2. Publish an event to a message broker after the commit
3. Write an outbox row in the payment transaction; a worker creates the shipment after the commit

## Decision outcome

Chosen option: "Write an outbox row in the payment transaction", because the row commits or rolls
back with the payment, so no paid order is lost and no unpaid order ships. The worker retries
while the carrier is down, and the carrier's idempotency key (the order ID, DEC-001) makes every
retry safe.

### Consequences

- Good, because checkout no longer depends on the carrier being up.
- Good, because a retry never creates a second shipment.
- Bad, because the tracking number arrives a few seconds to minutes later, by email.
- Bad, because the outbox needs monitoring: a stuck row is a paid order that does not ship.

### Enforcement

| Fitness function | Status |
| --- | --- |
| FF-CODE-03 | implemented: only the outbox worker calls `create_shipment` |
| FF-ARCH-01 | implemented: `acme-shop:tests/test_architecture.py` captures a payment while the carrier is down |

## Pros and cons of the options

### Keep calling the carrier inside the checkout, with a shorter timeout

- Good, because nothing new to build.
- Bad, because a shorter timeout fails checkouts sooner; it does not stop failing them.

### Publish an event to a message broker after the commit

- Good, because brokers are made for this.
- Bad, because the commit and the publish are two steps: a crash between them loses a paid order.

### Write an outbox row in the payment transaction

- Good, because the payment and the intent to ship commit together.
- Bad, because the team now runs a worker and watches the outbox.

## More information

- Chris Richardson, [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html).
- The idempotency evidence: [sandbox run of 2026-03-10](../../evidence/VALIDATION.md#idempotency-in-the-sandbox-2026-03-10).

Supersedes: ADR-0003
Superseded by: —
