"""Architecture fitness functions: tests that keep acme-shop's architecture decisions true by
their behavior, run by its own CI. Each test names its FF-ARCH ID, so the living documentation
finds it (FF-CODE-04) and the decision it guards."""
import unittest
import urllib.request
from contextlib import contextmanager
from types import SimpleNamespace
from unittest import mock

from checkout.payment import capture_payment
from shipments import outbox_worker


def carrier_down():
    """The carrier's Parcel API is unreachable: every request to it raises."""
    return mock.patch.object(urllib.request, 'urlopen', side_effect=OSError('carrier down'))


class Database:
    """Commits the outbox rows of a transaction that ends normally, and only those."""

    def __init__(self):
        self.outbox = SimpleNamespace(add=lambda kind, **fields: self.pending.append((kind, fields)))
        self.pending, self.committed = [], []

    @contextmanager
    def transaction(self):
        self.pending = []
        yield
        self.committed += self.pending


class CarrierOutageTest(unittest.TestCase):
    """FF-ARCH-01 (ADR-0004, R-SHP-03): a carrier outage never fails a checkout."""

    def test_ff_arch_01_checkout_succeeds_while_the_carrier_is_down(self):
        database, order = Database(), SimpleNamespace(id='A-1001', payment_id='pay-1', status='pending')
        payments = mock.Mock()
        with carrier_down() as carrier:
            capture_payment(database, payments, order)
        payments.capture.assert_called_once_with('pay-1')
        self.assertEqual(order.status, 'paid')
        self.assertEqual(database.committed, [('order_paid', {'order_id': 'A-1001'})])
        carrier.assert_not_called()

    def test_ff_arch_01_the_outbox_keeps_the_order_until_the_carrier_is_back(self):
        event = SimpleNamespace(order_id='A-1001')
        outbox, orders = mock.Mock(), mock.Mock()
        outbox.pending.return_value = [event]
        orders.find.return_value = SimpleNamespace(id='A-1001', address={}, parcels=[])
        with carrier_down() as carrier:
            outbox_worker.process_pending(outbox, orders, token='test-token')
        carrier.assert_called_once()
        outbox.retry_later.assert_called_once_with(event)
        outbox.mark_done.assert_not_called()
        orders.attach_shipment.assert_not_called()


if __name__ == '__main__':
    unittest.main()
