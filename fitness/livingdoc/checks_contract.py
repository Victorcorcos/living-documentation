"""FF-CON: the pages agree with the committed contract snapshot of the external API.
Offline and deterministic: part of the CI gate."""
from __future__ import annotations

import hashlib

import common
from common import ROOT, PageShapeError, read
from report import fitness

CONTRACT = 'contract/README.md'
SNAPSHOT = 'contract/parcel-api.openapi.json'
REQUIREMENTS = 'requirements/README.md'
METHODS = ('get', 'post', 'put', 'patch', 'delete')


def snapshot() -> dict:
    return common.load_json(SNAPSHOT)


def snapshot_sha256() -> str:
    return hashlib.sha256((ROOT / SNAPSHOT).read_bytes()).hexdigest()


def table_under(doc: str, heading: str, columns: tuple[str, ...]) -> tuple[list[list[str]], list[str]]:
    """(rows, lowercase header) of the first table under `heading` whose header holds `columns`."""
    for table in common.tables(common.section(common.body_of(read(doc)), heading)):
        header = [common.plain(cell).lower() for cell in table[0]]
        if all(column in header for column in columns):
            return [[common.plain(cell) for cell in row] for row in table[1:]], header
    raise PageShapeError(f'{doc}: no "{heading}" table with columns {", ".join(columns)}')


def documented_routes() -> set[tuple[str, str]]:
    rows, header = table_under(CONTRACT, 'Routes', ('method', 'path'))
    method, path = header.index('method'), header.index('path')
    return {(row[method].upper(), row[path]) for row in rows}


def tracking_table() -> dict[str, str]:
    """Carrier tracking status → Acme order status, from requirements/README.md (R-TRK-01)."""
    rows, header = table_under(REQUIREMENTS, 'Tracking statuses', ('carrier status', 'order status'))
    carrier, order = header.index('carrier status'), header.index('order status')
    return {row[carrier]: row[order] for row in rows}


@fitness('FF-CON-01', 'contract', 'The committed snapshot is the one the contract page describes',
         'Nobody replaces the external contract silently: a new snapshot changes the contract page in the same PR.')
def snapshot_recorded(report):
    recorded = common.front_matter(read(CONTRACT)).data.get('snapshot_sha256')
    if recorded != snapshot_sha256():
        report.error('FF-CON-01', 'sha256',
                     f'{SNAPSHOT} changed (sha256 {snapshot_sha256()[:12]}…) but {CONTRACT} records '
                     f'{str(recorded)[:12]}…: review the change, update the page, then its `snapshot_sha256`')


@fitness('FF-CON-02', 'contract', 'Every route of the snapshot is documented, and only those',
         'The contract page never promises a route the provider does not have, nor hides one it has.')
def routes_documented(report):
    spec = {(method.upper(), path) for path, operations in snapshot()['paths'].items()
            for method in operations if method in METHODS}
    docs = documented_routes()
    for method, path in sorted(spec - docs):
        report.error('FF-CON-02', f'missing:{method} {path}', f'{CONTRACT} does not document {method} {path}')
    for method, path in sorted(docs - spec):
        report.error('FF-CON-02', f'extra:{method} {path}', f'{CONTRACT} documents {method} {path}, which the snapshot lacks')


@fitness('FF-CON-03', 'contract', 'Every carrier tracking status is mapped, and only real ones',
         'R-TRK-01 and R-TRK-02: each status the carrier can send has exactly one meaning for Acme.')
def statuses_mapped(report):
    spec = set(snapshot()['components']['schemas']['TrackingStatus']['enum'])
    docs = set(tracking_table())
    for status in sorted(spec - docs):
        report.error('FF-CON-03', f'unmapped:{status}', f'{REQUIREMENTS} does not map carrier status `{status}`')
    for status in sorted(docs - spec):
        report.error('FF-CON-03', f'unknown:{status}', f'{REQUIREMENTS} maps `{status}`, which the contract does not define')
