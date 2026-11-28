"""Findings, the fitness-function registry, and the known-drift registry."""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Callable

from common import ROOT, PageShapeError

LEVELS = ('error', 'warn', 'info')


@dataclass
class Finding:
    check: str
    level: str          # error | warn | info | known
    key: str            # stable, so known drift can name it
    message: str
    drift: str | None = None


@dataclass
class FitnessFunction:
    id: str
    group: str          # docs | contract | code
    title: str
    guards: str         # what breaks when this fails
    run: Callable


REGISTRY: list[FitnessFunction] = []
GROUP_ORDER = ('docs', 'contract', 'code')


def ordered() -> list[FitnessFunction]:
    return sorted(REGISTRY, key=lambda fn: (GROUP_ORDER.index(fn.group), fn.id))


def fitness(id: str, group: str, title: str, guards: str):
    """Register a fitness function: `@fitness('FF-DOC-01', 'docs', title, guards)`."""
    def register(fn):
        REGISTRY.append(FitnessFunction(id, group, title, guards, fn))
        return fn
    return register


class SkipCheck(Exception):
    """Raised when a check cannot run here, for example without a code checkout."""


class Report:
    def __init__(self):
        self.findings: list[Finding] = []
        self.ran: set[str] = set()
        self.skipped: dict[str, str] = {}

    def add(self, check: str, level: str, key: str, message: str):
        self.findings.append(Finding(check, level, f'{check}:{key}', message))

    def error(self, check, key, message):
        self.add(check, 'error', key, message)

    def warn(self, check, key, message):
        self.add(check, 'warn', key, message)

    def info(self, check, key, message):
        self.add(check, 'info', key, message)

    def apply_known_drift(self, entries: list[dict]):
        """Registered drift is reported, not failed. A registered drift that a check
        which ran no longer observes is an error: the registry must shrink."""
        by_key = {entry['key']: entry for entry in entries}
        seen = set()
        for finding in self.findings:
            entry = by_key.get(finding.key)
            if entry and finding.level in ('error', 'warn'):
                finding.level, finding.drift = 'known', entry['id']
                seen.add(finding.key)
        for entry in entries:
            if entry['check'] in self.ran and entry['key'] not in seen:
                self.findings.append(Finding(
                    entry['check'], 'error', f"{entry['check']}:stale:{entry['id']}",
                    f"{entry['id']} is no longer observed ({entry['key']}). The drift is resolved: "
                    f"remove it from fitness/known_drift.json and close {entry.get('question') or 'its question'}."))

    def counts(self) -> dict[str, int]:
        result = {level: 0 for level in (*LEVELS, 'known')}
        for finding in self.findings:
            result[finding.level] += 1
        return result

    def render(self, verbose: bool = False) -> str:
        lines = []
        enforced = enforced_adrs()
        for fn in ordered():
            if fn.id not in self.ran and fn.id not in self.skipped:
                continue
            if fn.id in self.skipped:
                lines.append(f'○ {fn.id} {fn.title} — skipped: {self.skipped[fn.id]}')
                continue
            mine = [f for f in self.findings if f.check == fn.id]
            worst = 'error' if any(f.level == 'error' for f in mine) else \
                'warn' if any(f.level == 'warn' for f in mine) else 'ok'
            mark = {'error': '✗', 'warn': '!', 'ok': '✓'}[worst]
            known = sum(f.level == 'known' for f in mine)
            suffix = f' ({known} known drift)' if known else ''
            lines.append(f'{mark} {fn.id} {fn.title}{suffix}')
            for f in mine:
                if f.level == 'info' and not verbose:
                    continue
                tag = f'KNOWN {f.drift}' if f.level == 'known' else f.level.upper()
                lines.append(f'    {tag}: {f.message}')
            if worst != 'ok' and enforced.get(fn.id):
                lines.append(f"    Enforces {'; '.join(enforced[fn.id])}. To change a decision, supersede "
                             f"its ADR (decisions/adr/README.md#changing-a-decision).")
        c = self.counts()
        lines += ['', f"{c['error']} error(s), {c['warn']} warning(s), {c['known']} known drift, "
                      f"{len(self.ran)} fitness function(s) run, {len(self.skipped)} skipped"]
        return '\n'.join(lines)


def enforced_adrs() -> dict[str, list[str]]:
    """FF-… → titles of the current ADRs it enforces; empty when the ADRs cannot be read."""
    try:
        import checks_docs
        return {check: [adr['title'] for adr in adrs] for check, adrs in checks_docs.enforcement_map().items()}
    except Exception:  # a broken ADR is reported by FF-DOC-09, not here
        return {}


def known_drift() -> list[dict]:
    return json.loads((ROOT / 'fitness/known_drift.json').read_text(encoding='utf-8'))['entries']


def run(groups: set[str], report: Report | None = None) -> Report:
    report = report or Report()
    for fn in ordered():
        if fn.group not in groups:
            continue
        try:
            fn.run(report)
            report.ran.add(fn.id)
        except SkipCheck as reason:
            report.skipped[fn.id] = str(reason)
        except PageShapeError as error:
            report.ran.add(fn.id)
            report.error(fn.id, 'page-shape', f'a page lost the shape this check reads: {error}')
    report.apply_known_drift(known_drift())
    return report
