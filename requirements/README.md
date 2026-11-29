---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 30
---
# Requirements

> [!TIP]
> **📚 About this folder.** *What the system must do*, as testable rules with permanent IDs
> (`R-SHP-01`). This page holds the rules that hold across features; each feature gets its own
> page with acceptance criteria. Every rule cites where it comes from (a `DEC-…`, an ADR, the
> contract) and says how sure we are, with a [knowledge state](../CONTRIBUTING.md#knowledge-states).

## Shipments

- <a id="r-shp-01"></a>**R-SHP-01** Only a paid order ships. An order whose payment fails is
  never sent to the carrier. **Confirmed** (DEC-003). **Implemented**:
  `checkout/payment.py` writes the outbox only after capturing the payment.
- <a id="r-shp-02"></a>**R-SHP-02** An order creates at most one shipment, however many times
  it is sent: the order ID is the carrier's idempotency key. **Confirmed** (DEC-001).
  **Observed** in the sandbox on 2026-03-10 ([evidence](../evidence/VALIDATION.md#idempotency-in-the-sandbox-2026-03-10)).
- <a id="r-shp-03"></a>**R-SHP-03** The carrier is called after the payment commits, never
  inside it: a carrier outage never fails a checkout. **Implemented**
  ([ADR-0004](../decisions/adr/0004-create-shipments-from-an-outbox.md), guarded by FF-CODE-03 and
  FF-ARCH-01).
- <a id="r-shp-04"></a>**R-SHP-04** A shipment is cancelled only before pickup; after pickup,
  the order follows the return flow. **Confirmed** (DEC-002).

## Tracking

- <a id="r-trk-01"></a>**R-TRK-01** Each carrier tracking status moves the order to exactly one
  order status, as the [table below](#tracking-statuses) says. FF-CON-03 keeps the table equal
  to the contract; FF-CODE-01 keeps it equal to the code.
- <a id="r-trk-02"></a>**R-TRK-02** An unknown carrier status blocks the order's update and is
  reported; it is never guessed. **Open** for `on_hold` (Q-002, DRIFT-001).
- <a id="r-trk-03"></a>**R-TRK-03** A returned parcel sets the order to `returned`; refunds stay
  manual. **Confirmed** (DEC-004).

### Tracking statuses

| Carrier status | Order status | Rule |
| --- | --- | --- |
| `created` | `processing` | R-TRK-01 |
| `picked_up` | `shipped` | R-TRK-01, R-SHP-04 |
| `in_transit` | `shipped` | R-TRK-01 |
| `delivered` | `delivered` | R-TRK-01 |
| `returned` | `returned` | R-TRK-03 |

## Features

One page per feature, with its ticket, status and acceptance criteria. Generated from each
page's front matter.

<!-- BEGIN GENERATED: features (make status) -->
| Feature | Ticket | Status | Summary |
| --- | --- | --- | --- |
| [Shipment tracking](SHIPMENT_TRACKING.md) | [SHOP-101](https://tracker.example.com/browse/SHOP-101) | `released` | Tracking statuses polled every 15 minutes; released 2026-03-20 |
| [Return labels](RETURN_LABELS.md) | [SHOP-142](https://tracker.example.com/browse/SHOP-142) | `blocked` | Blocked on the carrier's answer about labels after delivery (Q-003) |
<!-- END GENERATED: features -->
