---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 90
---
# Validation evidence

Dated runs, newest last. Each names its environment, the code it ran, what it observed, and
what it does not prove. Never rewrite an old run; a newer one supersedes it by saying so.

## Idempotency in the sandbox, 2026-03-10

**Environment:** carrier sandbox; `acme-shop` at the commit of SHOP-101's release candidate.
**Recorded by:** @Victorcorcos.

- Sent `POST /shipments` twice for test order `ord_test_0042` with the same `Idempotency-Key`.
- The first call returned `201` with shipment `shp_test_7f3a`; the second returned `200` with the
  same shipment. The sandbox held one shipment for the order.
- Backs R-SHP-02 and DEC-001 as **Observed in the sandbox**. It does not prove production
  behavior or the 30-day window.
- Cleanup: shipment `shp_test_7f3a` cancelled.

## Unknown tracking status in the sandbox, 2026-03-11

**Environment:** carrier sandbox; the tracking poller of `acme-shop`. **Recorded by:** @Victorcorcos.

- Test shipment `shp_test_81c0` returned the status `on_hold` once, between `picked_up` and
  `in_transit`. The snapshot's `TrackingStatus` enum does not list it.
- The poller blocked the order's update and reported it, as R-TRK-02 requires.
- A developer then added `on_hold → processing` to the code's status map. The documentation did
  not follow, because the carrier never confirmed the status: the disagreement is registered as
  DRIFT-001 until Q-002 is answered.
