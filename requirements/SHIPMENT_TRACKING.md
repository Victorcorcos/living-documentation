---
owner: "@Victorcorcos"
status: released
ticket: SHOP-101
summary: "Tracking statuses polled every 15 minutes; released 2026-03-20"
last_reviewed: 2026-11-28
review_every_days: 90
---
# Shipment tracking

> [!TIP]
> **📚 About this page.** A *feature page*: one ticket, its status, and the acceptance criteria
> that say when it is done. Its front matter feeds the feature tables in
> [STATUS.md](../STATUS.md) and the [requirements index](README.md#features). The rules it
> relies on stay in [requirements/README.md](README.md); this page cites them.

**Status:** **Implemented** and released on 2026-03-20: `acme-shop` polls the carrier every
15 minutes for every open shipment. A webhook alternative is proposed in
[ADR-0005](../decisions/adr/0005-receive-tracking-by-webhook.md).

## Acceptance criteria

1. Every open shipment's tracking is read at least every 15 minutes.
2. Each carrier status moves the order as the [tracking table](README.md#tracking-statuses)
   says (R-TRK-01).
3. An unknown status blocks the order's update and appears in the report (R-TRK-02); the order
   keeps its previous status.
4. A `returned` parcel sets the order to `returned` (R-TRK-03).

## Verification

Covered by the sandbox runs in [evidence](../evidence/VALIDATION.md). Production rollout is
recorded in SHOP-101; no production observation is recorded here.
