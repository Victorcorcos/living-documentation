"""Captures a payment and records that the order must ship."""


def capture_payment(database, payments, order):
    with database.transaction():
        payments.capture(order.payment_id)
        order.status = "paid"
        database.outbox.add("order_paid", order_id=order.id)
    # The carrier is called by the outbox worker, after this transaction commits.
