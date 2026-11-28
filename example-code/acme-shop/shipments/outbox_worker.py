"""Turns `order_paid` outbox events into carrier shipments, after the payment committed."""
from shipments import parcel_client


def process_pending(outbox, orders, token):
    for event in outbox.pending("order_paid"):
        order = orders.find(event.order_id)
        try:
            shipment = parcel_client.create_shipment(order.id, order.address, order.parcels, token)
        except OSError:
            outbox.retry_later(event)  # the carrier is down; the order stays paid
            continue
        orders.attach_shipment(order.id, shipment["shipmentId"])
        outbox.mark_done(event)
