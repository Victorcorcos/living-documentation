# acme-shop: a stand-in for your code repository

This folder is **not part of the recommended structure**. It is a tiny, fictional code base,
so the `FF-CODE` fitness functions have real code to read when you run `make drift`.

In a real project the code lives in its own repository, cloned next to the documentation
repository (`../acme-shop`). [fitness/repos.json](../../fitness/repos.json) points the checks at
this folder through `path`; delete that line and the checks look for the sibling checkout
instead.

| File | What the fitness functions check |
| --- | --- |
| [shipments/status_map.json](shipments/status_map.json) | FF-CODE-01: it maps the same carrier statuses as the [tracking table](../../requirements/README.md#tracking-statuses) |
| [shipments/outbox_worker.py](shipments/outbox_worker.py) | FF-CODE-03: the only caller of `create_shipment` |
| [checkout/payment.py](checkout/payment.py) | FF-CODE-03: never calls the carrier, it only writes to the outbox |
| Every file named in an ADR's `affects` | FF-CODE-02: it still exists |
| [tests/test_architecture.py](tests/test_architecture.py) | FF-CODE-04: it exists and names FF-ARCH-01 |

The tests are acme-shop's own: its architecture fitness functions, which check a decision by
what the code does. Its CI runs them ([workflow](../../.github/workflows/acme-shop.yml)); here, run
`python3 -m unittest` in this folder.

Try breaking one of them and run `make drift`: the [exercises](../../README.md#try-it-break-it-on-purpose-)
show what each failure teaches.
