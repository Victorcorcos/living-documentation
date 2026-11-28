"""Polls the carrier for tracking statuses and moves each order to its status."""
import json
from pathlib import Path

STATUS_MAP = json.loads((Path(__file__).parent / "status_map.json").read_text())


def apply_tracking(order, carrier_status, report):
    order_status = STATUS_MAP.get(carrier_status)
    if order_status is None:
        report.blocked(order.id, f"unknown carrier status {carrier_status!r}")
        return
    order.status = order_status
