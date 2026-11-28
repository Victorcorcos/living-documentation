"""Living-documentation fitness functions.

    python3 fitness/livingdoc check        # the pages and the contract snapshot: the CI gate (offline)
    python3 fitness/livingdoc drift        # the pages and ADRs against the code repositories
    python3 fitness/livingdoc all          # both
    python3 fitness/livingdoc status       # regenerate STATUS.md and the generated blocks
    python3 fitness/livingdoc review-due   # pages past their review date
    python3 fitness/livingdoc weekly       # everything, as a Markdown report for the weekly ritual
    python3 fitness/livingdoc adrs-for X   # the current ADRs that govern repository:path, a path or a name
"""
from __future__ import annotations

import argparse
import sys
from datetime import date

sys.dont_write_bytecode = True

import checks_code  # noqa: E402,F401  (registers fitness functions)
import checks_contract  # noqa: E402,F401
import checks_docs  # noqa: E402
import status  # noqa: E402
from report import Report, enforced_adrs, run  # noqa: E402

GROUPS = {'check': {'docs', 'contract'}, 'drift': {'code'}, 'all': {'docs', 'contract', 'code'}}


def gate(groups: set[str], verbose: bool) -> int:
    report = run(groups)
    print(report.render(verbose))
    return 1 if report.counts()['error'] else 0


def review_due() -> int:
    overdue = checks_docs.review_due()
    for doc, reviewed, due in overdue:
        print(f'{doc}: due {due} (last reviewed {reviewed})')
    if not overdue:
        print('No page is past its review date.')
    return 0


def weekly() -> int:
    """One Markdown report of what needs a person this week."""
    report = run(GROUPS['all'], Report())
    overdue = checks_docs.review_due()
    attention = [f for f in report.findings if f.level in ('error', 'warn')]
    print(f'# Living documentation, week of {date.today().isoformat()}\n')
    if not attention and not overdue:
        print('All fitness functions pass and every page is reviewed. Nothing needs attention.')
    enforced = enforced_adrs()
    for f in attention:
        adrs = ', '.join(title.split(':')[0] for title in enforced.get(f.check, []))
        print(f'- **{f.level.upper()} {f.check}**: {f.message}' + (f' (enforces {adrs})' if adrs else ''))
    for doc, reviewed, due in overdue:
        print(f'- **REVIEW** {doc}: due {due} (last reviewed {reviewed})')
    known = [f for f in report.findings if f.level == 'known']
    if known:
        print('\n<details><summary>Known drift still observed</summary>\n')
        for f in known:
            print(f'- {f.drift} ({f.check}): {f.message}')
        print('\n</details>')
    print('\n```text\n' + report.render() + '\n```')
    return 1 if attention or overdue else 0


def adrs_for(query: str) -> int:
    if not query:
        print('Usage: make adrs-for WHERE=<repository:path | path | ClassName>')
        return 2
    hits = checks_docs.adrs_for(query)
    if not hits:
        print(f'No current ADR declares `{query}` in its `affects`.')
    for adr, entry in hits:
        print(f"{adr['title']} [{adr['status']}]\n    {adr['path']}  (affects {entry})")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=[*GROUPS, 'status', 'review-due', 'weekly', 'adrs-for'])
    parser.add_argument('query', nargs='?', default='', help='adrs-for: repository:path, a path or a name')
    parser.add_argument('-v', '--verbose', action='store_true', help='also print informational findings')
    args = parser.parse_args()
    if args.command in GROUPS:
        return gate(GROUPS[args.command], args.verbose)
    if args.command == 'status':
        changed = status.write()
        print('Regenerated: ' + ', '.join(changed) if changed else 'Generated content is up to date.')
        return 0
    if args.command == 'review-due':
        return review_due()
    if args.command == 'adrs-for':
        return adrs_for(args.query)
    return weekly()


if __name__ == '__main__':
    sys.exit(main())
