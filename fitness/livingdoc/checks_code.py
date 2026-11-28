"""FF-CODE: the pages agree with the code, and the code keeps its architecture decisions.

Each check reads a code repository named in fitness/repos.json. Without a checkout the check
is skipped, never failed: `make check` stays offline, and `make drift` runs where code is.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import checks_contract
import checks_docs
import common
from common import THIS_REPO
from report import SkipCheck, fitness

APP = 'acme-shop'


def checkout(name: str) -> Path:
    repo = common.find_repo(name)
    if not repo:
        raise SkipCheck(f'no checkout of {name} (fitness/repos.json)')
    return repo


@fitness('FF-CODE-01', 'code', 'The tracking-status table equals the code',
         'R-TRK-01: the mapping people and agents read is the mapping the code runs.')
def tracking_matches_code(report):
    code = json.loads((checkout(APP) / 'shipments/status_map.json').read_text(encoding='utf-8'))
    docs = checks_contract.tracking_table()
    for status in sorted(set(code) | set(docs)):
        if status not in docs:
            report.error('FF-CODE-01', status, f'{APP} maps carrier status `{status}`, which requirements/README.md does not list')
        elif status not in code:
            report.error('FF-CODE-01', status, f'requirements/README.md maps `{status}`, which {APP} does not')
        elif code[status] != docs[status]:
            report.error('FF-CODE-01', status, f'`{status}` is `{docs[status]}` in requirements/README.md '
                                               f'but `{code[status]}` in {APP}')


@fitness('FF-CODE-02', 'code', 'The code each ADR declares in `affects` exists',
         'When governed code moves or disappears, its ADR follows, so a search by code location keeps '
         'finding the decisions that govern it.')
def affected_code_exists(report):
    ran = False
    for adr in checks_docs.adr_records():
        if adr['status'] not in checks_docs.CURRENT_ADR:
            continue
        for entry in adr['affects']:
            match = checks_docs.AFFECTS.match(str(entry))
            if not match or match.group(1) == THIS_REPO:
                continue
            repo = common.find_repo(match.group(1))
            if not repo:
                continue
            ran = True
            if not (repo / match.group(2)).exists():
                report.error('FF-CODE-02', f"{adr['path']}:{entry}",
                             f"{adr['path']} affects `{entry}`, which does not exist: update `affects`, "
                             f"or supersede the ADR if the design changed")
    if not ran:
        raise SkipCheck('no checkout of a repository named in `affects`')


CREATE_CALL = re.compile(r'\bcreate_shipment\s*\(')
# The client defines the call; the outbox worker is the one place allowed to make it.
CREATE_ALLOWED = {'shipments/parcel_client.py', 'shipments/outbox_worker.py'}


@fitness('FF-CODE-03', 'code', 'Only the outbox worker creates shipments',
         'ADR-0004: a carrier outage never fails a checkout, because no code that runs inside a payment '
         'calls the carrier.')
def shipments_only_from_outbox(report):
    repo = checkout(APP)
    for path in sorted(repo.rglob('*.py')):
        relative = path.relative_to(repo).as_posix()
        if relative in CREATE_ALLOWED:
            continue
        for number, line in enumerate(path.read_text(encoding='utf-8').split('\n'), start=1):
            code = line.split('#', 1)[0]
            if CREATE_CALL.search(code):
                report.error('FF-CODE-03', f'{relative}:{number}',
                             f'{APP} {relative}:{number} calls create_shipment outside the outbox worker')
