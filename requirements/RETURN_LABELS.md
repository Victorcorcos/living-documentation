---
owner: "@Victorcorcos"
status: blocked
ticket: SHOP-142
summary: "Blocked on the carrier's answer about labels after delivery (Q-003)"
last_reviewed: 2026-11-28
review_every_days: 30
---
# Return labels

**Status:** **Proposed**, and blocked: whether the carrier creates a return label for a
delivered shipment, and for how long, is open (Q-003). Until then, refunds stay manual
(DEC-004).

## Acceptance criteria

1. A customer can request a return label for a delivered order from the order page.
2. The label belongs to the same shipment, so its tracking reaches the same order.
3. A `returned` parcel sets the order to `returned` (R-TRK-03) and starts the refund.
4. A label is refused after the carrier's limit, with the reason shown to the customer.

## Open

- Q-003: the carrier's rules for labels after delivery.
