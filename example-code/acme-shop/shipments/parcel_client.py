"""Client of the carrier's Parcel API."""
import json
import urllib.request

BASE_URL = "https://parcel-api.example.com/v1"


def create_shipment(order_id, address, parcels, token):
    """Create the shipment of a paid order. The order ID is the idempotency key, so
    sending the same order twice returns the shipment the carrier already holds."""
    body = json.dumps({"orderId": order_id, "address": address, "parcels": parcels}).encode()
    request = urllib.request.Request(
        f"{BASE_URL}/shipments",
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Idempotency-Key": order_id,
        },
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.load(response)


def cancel_shipment(shipment_id, token):
    """Cancel a shipment. The carrier refuses once the parcel was picked up."""
    request = urllib.request.Request(
        f"{BASE_URL}/shipments/{shipment_id}/cancel",
        method="POST",
        headers={"Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.load(response)
