---
owner: "@Victorcorcos"
status: current
last_reviewed: 2026-11-28
review_every_days: 30
snapshot_sha256: 15f196cc1f6887f35831875f904e51dd2e7d1e896d7baea06001d68461f2cfa7
---
# Parcel API contract

> [!TIP]
> **📚 About this folder.** An *optional module*: for systems that depend on an external API.
> The provider's own specification is committed as a **snapshot**
> ([parcel-api.openapi.json](parcel-api.openapi.json)), so every change to it is a reviewed
> diff. This page explains what the snapshot cannot: how Acme uses each route, and what the
> provider told us beyond it. Fitness functions compare the two on every PR.

**Source of truth:** the snapshot for routes and shapes; the [decision log](../decisions/DECISION_LOG.md)
for answers from the carrier; [evidence](../evidence/README.md) for what we observed.

## Routes

FF-CON-02 keeps this table equal to the snapshot, in both directions.

| Method | Path | Purpose | Acme uses it for |
| --- | --- | --- | --- |
| POST | `/shipments` | Create a shipment | The outbox worker, once per paid order (R-SHP-02, ADR-0004) |
| GET | `/shipments/{shipmentId}` | Read a shipment | Support tools |
| POST | `/shipments/{shipmentId}/cancel` | Cancel before pickup | Order cancellation (R-SHP-04) |
| GET | `/shipments/{shipmentId}/tracking` | Read the tracking history | The tracking poller (R-TRK-01) |

## Tracking lifecycle

The carrier's statuses, from the `TrackingStatus` enum. How each one maps to an order is a
requirement: [tracking statuses](../requirements/README.md#tracking-statuses).

```mermaid
stateDiagram-v2
    [*] --> created
    created --> picked_up
    picked_up --> in_transit
    in_transit --> delivered
    in_transit --> returned
    delivered --> returned
    delivered --> [*]
    returned --> [*]
```

## Identity and idempotency

`POST /shipments` requires an `Idempotency-Key` header. **Confirmed** (DEC-001): a repeated key
within 30 days returns the existing shipment with `200` instead of creating one. Acme sends the
order ID. **Observed** in the sandbox, not yet in production
([evidence](../evidence/VALIDATION.md#idempotency-in-the-sandbox-2026-03-10)).

## Errors

| Status | When | Acme does |
| --- | --- | --- |
| `409` | Cancel after pickup (DEC-002) | Starts the return flow |
| `422` | Invalid address or parcels | Blocks the order and reports it |
| Timeout, `5xx` | The carrier is unavailable | The outbox worker retries later (ADR-0004) |

## Updating the snapshot

1. Download the provider's new specification over `contract/parcel-api.openapi.json`.
2. Read the diff: it is the list of what changed in the contract.
3. Update this page and the requirements it affects, in the same PR.
4. Replace `snapshot_sha256` in this page's front matter with the new file's hash, so
   FF-CON-01 passes: `python3 -c "import hashlib; print(hashlib.sha256(open('contract/parcel-api.openapi.json','rb').read()).hexdigest())"`.
