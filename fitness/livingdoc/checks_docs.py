"""FF-DOC: the pages agree with themselves. Offline and deterministic: the CI gate."""
from __future__ import annotations

import re
import urllib.parse
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import PurePosixPath

import common
from common import ROOT, THIS_REPO, PageShapeError, normalize, read
from report import REGISTRY, fitness

# Pages without front matter: entry points, the generated dashboard, the ADR template.
FRONT_MATTER_EXEMPT = {'README.md', 'AGENTS.md', 'STATUS.md', 'decisions/adr/TEMPLATE.md'}
# Folders whose Markdown is not a documentation page: GitHub forms, client originals, sample code.
EXEMPT_FOLDERS = ('.github/', 'evidence/sources/', 'example-code/')
DOC_STATUSES = {'current', 'draft', 'historical'}
FEATURE_STATUSES = {'proposed', 'blocked', 'in-progress', 'released', 'not-planned'}
ADR_STATUSES = {'proposed', 'accepted', 'rejected', 'deprecated', 'superseded'}
CURRENT_ADR = {'accepted', 'proposed'}
REQUIRED_KEYS = ('owner', 'status', 'last_reviewed', 'review_every_days')
ADR_FILE = re.compile(r'^decisions/adr/(\d{4})-[a-z0-9-]+\.md$')
GLOSSARY = 'GLOSSARY.md'
EXTERNAL = re.compile(r'^[a-z][a-z0-9+.-]*:', re.I)


def is_feature(path: str) -> bool:
    return path.startswith('requirements/') and path != 'requirements/README.md'


def is_adr(path: str) -> bool:
    return bool(ADR_FILE.match(path))


def needs_front_matter(path: str) -> bool:
    return path not in FRONT_MATTER_EXEMPT and not path.startswith(EXEMPT_FOLDERS)


def pages() -> list[str]:
    """The documentation pages: every Markdown file that carries front matter."""
    return [doc for doc in common.markdown_files() if needs_front_matter(doc)]


# --- FF-DOC-01 ---------------------------------------------------------------

PATH_MENTION = re.compile(
    r'(?<![\w/.-])(?:(?:contract|decisions|evidence|example-code|fitness|requirements|\.github)/[\w./-]+'
    r'\.(?:md|json|py|yml)|[A-Z][A-Z0-9_]*\.md)(?:#[\w-]+)?')


@fitness('FF-DOC-01', 'docs', 'Links, anchors and named paths resolve',
         'A reader or an agent who follows a link, or a path named in the text, reaches it.')
def links_resolve(report):
    files = set(common.tracked_files())
    cache: dict[str, set[str]] = {}

    def anchors_of(path: str) -> set[str]:
        if path not in cache:
            cache[path] = common.anchors(read(path))
        return cache[path]

    for doc in common.markdown_files():
        text = read(doc)
        for line, target in common.links(text):
            if EXTERNAL.match(target):
                continue
            path, _, fragment = target.partition('#')
            resolved = normalize(str(PurePosixPath(doc).parent / urllib.parse.unquote(path))) if path else doc
            if resolved not in files and not (ROOT / resolved).is_dir():
                report.error('FF-DOC-01', f'{doc}:{target}', f'{doc}:{line} links to missing {target}')
            elif fragment and resolved.endswith('.md') and urllib.parse.unquote(fragment) not in anchors_of(resolved):
                report.error('FF-DOC-01', f'{doc}:{target}', f'{doc}:{line} links to missing anchor #{fragment} in {resolved}')
        for token in re.findall(r'`([^`\n]+)`', common.without_fences(text)):
            if not PATH_MENTION.fullmatch(token):
                continue
            path, _, fragment = token.partition('#')
            options = [path, normalize(str(PurePosixPath(doc).parent / path))]
            found = next((o for o in options if o in files or (ROOT / o).is_dir()), None)
            if not found:
                report.error('FF-DOC-01', f'{doc}:{token}', f'{doc} names `{path}`, which does not exist')
            elif fragment and found.endswith('.md') and fragment not in anchors_of(found):
                report.error('FF-DOC-01', f'{doc}:{token}', f'{doc} names `{token}`: no such anchor')


# --- FF-DOC-02 / FF-DOC-03 ---------------------------------------------------

@fitness('FF-DOC-02', 'docs', 'Every page declares its owner, status and review cycle',
         'Each page has an accountable owner and a known state, so nobody guesses whether it is current.')
def front_matter_valid(report):
    for doc in pages():
        fm = common.front_matter(read(doc))
        if not fm.present:
            report.error('FF-DOC-02', doc, f'{doc} has no front matter (CONTRIBUTING.md#page-metadata)')
            continue
        for problem in fm.errors:
            report.error('FF-DOC-02', f'{doc}:syntax', f'{doc}: {problem}')
        data = fm.data
        if is_adr(doc):
            for key in ('status', 'date', 'decision-makers'):
                if key not in data:
                    report.error('FF-DOC-02', f'{doc}:{key}', f'{doc}: an ADR needs `{key}` (decisions/adr/TEMPLATE.md)')
            if data.get('status') not in ADR_STATUSES:
                report.error('FF-DOC-02', f'{doc}:status', f"{doc}: ADR status must be one of {', '.join(sorted(ADR_STATUSES))}")
            continue
        for key in REQUIRED_KEYS:
            if key not in data:
                report.error('FF-DOC-02', f'{doc}:{key}', f'{doc} front matter lacks `{key}`')
        allowed = FEATURE_STATUSES if is_feature(doc) else DOC_STATUSES
        if data.get('status') is not None and data['status'] not in allowed:
            report.error('FF-DOC-02', f'{doc}:status', f"{doc}: status `{data['status']}` is not one of {', '.join(sorted(allowed))}")
        if 'last_reviewed' in data and common.parse_date(data['last_reviewed']) is None:
            report.error('FF-DOC-02', f'{doc}:last_reviewed', f'{doc}: last_reviewed is not an ISO date')
        if 'review_every_days' in data and not isinstance(data['review_every_days'], int):
            report.error('FF-DOC-02', f'{doc}:review_every_days', f'{doc}: review_every_days is not a number')
        if not str(data.get('owner', '@')).startswith('@'):
            report.error('FF-DOC-02', f'{doc}:owner', f'{doc}: owner must be a GitHub @handle or @org/team')
        if is_feature(doc):
            for key in ('ticket', 'summary'):
                if key not in data:
                    report.error('FF-DOC-02', f'{doc}:{key}', f'{doc}: a feature page needs `{key}`')


def review_due(today: date | None = None) -> list[tuple[str, date, date]]:
    """(page, last reviewed, due date) of every page past its review date."""
    today = today or date.today()
    overdue = []
    for doc in pages():
        if is_adr(doc):
            continue        # an ADR is a record of its date, not a page to re-review
        data = common.front_matter(read(doc)).data
        reviewed = common.parse_date(data.get('last_reviewed', ''))
        every = data.get('review_every_days')
        if reviewed and isinstance(every, int) and reviewed + timedelta(days=every) < today:
            overdue.append((doc, reviewed, reviewed + timedelta(days=every)))
    return overdue


@fitness('FF-DOC-03', 'docs', 'No page is past its review date',
         'Knowledge nobody re-checks decays silently; overdue pages are surfaced, not hidden.')
def reviews_current(report):
    for doc, reviewed, due in review_due():
        report.warn('FF-DOC-03', doc, f'{doc} was due for review on {due} (last reviewed {reviewed})')


# --- Identifier scheme: GLOSSARY.md › Identifiers ------------------------------

ID_TEMPLATE = re.compile(r'([A-Z]+(?:-[A-Z]{2,5})?)-(N{2,4})')
ID_SHAPE = re.compile(r'\b([A-Z]+(?:-[A-Z]{2,5})?)-\d{2,4}\b')
DEFINITION = re.compile(r'<a id="([a-z]+(?:-[a-z]+)?-\d{2,4})"></a>\**([A-Z]+(?:-[A-Z]+)?-\d{2,4})')


@dataclass(frozen=True)
class IdFamily:
    prefix: str            # 'R-SHP' of R-SHP-NN
    pattern: str           # a regular expression matching one ID of the family
    home: str | None       # the file or folder that defines its IDs; None when they live outside
    example: str


def identifier_scheme(text: str | None = None) -> list[IdFamily]:
    """The ID families of the glossary's Identifiers table. `R-SHP-NN` is the prefix `R-SHP`
    with two digits; the first link of "Defined in" is the home, an external link none."""
    body = common.section(common.body_of(read(GLOSSARY) if text is None else text), 'Identifiers')
    families = []
    for table in common.tables(body):
        for row in table[1:]:
            tokens = common.code_tokens(row[0]) if row else []
            match = ID_TEMPLATE.fullmatch(tokens[0]) if tokens else None
            if not match or len(row) < 4:
                continue
            target = next((target for _, target in common.links(row[2])), '')
            home = None if EXTERNAL.match(target) else target.split('#')[0].rstrip('/') or None
            families.append(IdFamily(match.group(1), rf'{re.escape(match.group(1))}-\d{{{len(match.group(2))}}}',
                                     home, common.plain(row[3])))
    if not families:
        raise PageShapeError(f'{GLOSSARY} has no Identifiers table of `PREFIX-NN` rows')
    return families


def family_of(identifier: str, scheme: list[IdFamily]) -> IdFamily | None:
    return next((family for family in scheme if re.fullmatch(family.pattern, identifier)), None)


def id_sources() -> list[str]:
    """The tracked files whose text may cite IDs."""
    return [f for f in common.tracked_files()
            if f.endswith(('.md', '.json', '.yml')) and not f.endswith('.openapi.json')
            and not (ROOT / f).is_symlink()]


def reference_pattern(scheme: list[IdFamily]) -> re.Pattern:
    """Citations of the families this repository defines; external IDs (tickets) are not resolved here."""
    return re.compile(r'\b(' + '|'.join(family.pattern for family in scheme if family.home) + r')\b')


# --- FF-DOC-04 ---------------------------------------------------------------

def defined_ids(report=None) -> dict[str, str]:
    """ID → the file that defines it."""
    defined: dict[str, str] = {}

    def define(identifier, home):
        if identifier in defined and report:
            report.error('FF-DOC-04', f'duplicate:{identifier}',
                         f'{identifier} is defined twice ({defined[identifier]}, {home})')
        defined[identifier] = home

    registered = {fn.id for fn in REGISTRY}
    scheme = identifier_scheme()
    for doc in common.markdown_files():
        for anchor, text in DEFINITION.findall(common.strip_code(read(doc))):
            if text in registered and doc == 'fitness/README.md':
                continue        # the generated catalog anchors the registry's own IDs
            if anchor != text.lower() and report:
                report.error('FF-DOC-04', f'anchor:{text}', f'{doc}: anchor `{anchor}` must equal `{text.lower()}`')
            family = family_of(text, scheme)
            home = family.home if family and family.home and family.home.endswith('.md') else None
            if home and home != doc and report:
                report.error('FF-DOC-04', f'home:{text}', f'{text} must be defined in {home}, not {doc}')
            define(text, doc)
    for fn in REGISTRY:
        define(fn.id, 'fitness/livingdoc')
    for entry in common.load_json('fitness/known_drift.json')['entries']:
        define(entry['id'], 'fitness/known_drift.json')
    for doc in common.markdown_files():
        match = ADR_FILE.match(doc)
        if match:
            define(f'ADR-{match.group(1)}', doc)
    return defined


@fitness('FF-DOC-04', 'docs', 'Identifiers are unique and every citation resolves',
         'Questions, decisions, rules, drift and fitness functions can be cited from pages, tickets '
         'and reviews without dangling.')
def identifiers_resolve(report):
    defined = defined_ids(report)
    reference = reference_pattern(identifier_scheme())
    for doc in id_sources():
        for number, line in enumerate(read(doc).split('\n'), start=1):
            for identifier in reference.findall(line):
                if identifier not in defined:
                    report.error('FF-DOC-04', f'{doc}:{identifier}',
                                 f'{doc}:{number} cites {identifier}, which is not defined')


# --- FF-DOC-05 ---------------------------------------------------------------

@fitness('FF-DOC-05', 'docs', 'Every page is reachable from README.md',
         'No orphan page holds knowledge that readers and agents never find.')
def no_orphans(report):
    docs = set(common.markdown_files())
    seen, queue = {'README.md'}, ['README.md']
    while queue:
        doc = queue.pop()
        for _, target in common.links(read(doc)):
            if EXTERNAL.match(target):
                continue
            path = urllib.parse.unquote(target.partition('#')[0])
            if not path:
                continue
            resolved = normalize(str(PurePosixPath(doc).parent / path))
            if (ROOT / resolved).is_dir():
                resolved = normalize(resolved + '/README.md')
            if resolved in docs and resolved not in seen:
                seen.add(resolved)
                queue.append(resolved)
    for doc in sorted(docs - seen):
        if not doc.startswith('.github/'):
            report.error('FF-DOC-05', doc, f'{doc} is not reachable from README.md by links')


# --- FF-DOC-06 ---------------------------------------------------------------

@fitness('FF-DOC-06', 'docs', 'Generated pages and blocks are up to date',
         'Dashboards and indexes derived from the pages never disagree with them.')
def generated_current(report):
    import status
    for path, content in status.generate().items():
        current = (ROOT / path).read_text(encoding='utf-8') if (ROOT / path).exists() else ''
        if current != content:
            report.error('FF-DOC-06', path, f'{path} is out of date: run `make status`')


# --- FF-DOC-07 ---------------------------------------------------------------

SECRET_PATTERNS = {
    'private key': re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    'JWT': re.compile(r'\beyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]{5,}'),
    'client secret': re.compile(r'(?i)client[_-]?secret\s*[=:]\s*["\']?[\w~.-]{12,}'),
    'AWS access key': re.compile(r'\bAKIA[0-9A-Z]{16}\b'),
    'GitHub token': re.compile(r'\bgh[pousr]_[A-Za-z0-9]{30,}'),
    'Slack token': re.compile(r'\bxox[abposr]-[\w-]{10,}'),
}
LOCAL_PATH = re.compile(r'(?<![\w.])(?:/Users/[^/\s]+|/home/[^/\s]+|[A-Z]:\\\\?Users)')


@fitness('FF-DOC-07', 'docs', 'No credentials, tracked .env or machine-specific paths',
         'Credentials stay out of Git, and every path works on every machine and in CI.')
def hygiene(report):
    files = common.tracked_files()
    if any(PurePosixPath(f).name.startswith('.env') for f in files):
        report.error('FF-DOC-07', '.env', 'a .env file is tracked; credentials belong in a secret store')
    for doc in files:
        if doc.startswith('fitness/livingdoc/') or PurePosixPath(doc).suffix not in common.TEXT_SUFFIXES:
            continue
        try:
            text = read(doc)
        except (UnicodeDecodeError, IsADirectoryError):
            continue
        for kind, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                report.error('FF-DOC-07', f'{doc}:{kind}', f'{doc} appears to contain a {kind}')
        for number, line in enumerate(text.split('\n'), start=1):
            if LOCAL_PATH.search(line):
                report.error('FF-DOC-07', f'{doc}:{number}', f'{doc}:{number} names a machine-specific path')


# --- FF-DOC-08 ---------------------------------------------------------------

ABBREVIATION = re.compile(r'(?<![\w/.-])[A-Z]{2,}(?![\w-]|\.[a-z])')
ID_LIKE = re.compile(r'\b[A-Z][A-Z0-9]*(?:-[A-Z]{2,5})*-(?:\d{1,4}|N{2,4}|…)')
ABBREVIATION_PAGES = 2
# Client originals and sample code use their own vocabulary; it is not this repository's.
ABBREVIATION_EXEMPT = ('evidence/sources/', 'example-code/')


def glossary_terms(text: str | None = None) -> set[str]:
    """Every term the glossary defines: the first column of its tables, aliases split on `/`."""
    terms: set[str] = set()
    for table in common.tables(common.body_of(read(GLOSSARY) if text is None else text)):
        for row in table[1:]:
            if row:
                aliases = common.code_tokens(row[0]) + re.split(r'\s*/\s*', common.plain(row[0]))
                terms.update(alias.strip().lower() for alias in aliases if alias.strip())
    return terms


def abbreviation_uses(texts: dict[str, str] | None = None) -> dict[str, set[str]]:
    """Capitalized abbreviations in the prose of each page → the pages that use them.
    Code, links, HTML, identifiers and hyphenated compounds (`FF-DOC`) are not prose."""
    if texts is None:
        texts = {doc: read(doc) for doc in common.markdown_files() if not doc.startswith(ABBREVIATION_EXEMPT)}
    uses: dict[str, set[str]] = {}
    for doc, text in texts.items():
        prose = common.strip_code(common.body_of(text))
        prose = re.sub(r'<!--.*?-->', '', prose, flags=re.S)
        prose = re.sub(r'\[![A-Z]+\]', '', prose)          # GitHub alerts: > [!TIP]
        prose = re.sub(r'<[^>]+>', '', prose)
        prose = re.sub(r'\]\([^)]*\)', ']', prose)
        prose = re.sub(r'https?://\S+', '', prose)
        for token in ABBREVIATION.findall(ID_LIKE.sub('', prose)):
            uses.setdefault(token, set()).add(doc)
    return uses


def well_known_abbreviations(text: str | None = None) -> set[str]:
    """The abbreviations the glossary names as used without a definition."""
    body = common.section(common.body_of(read(GLOSSARY) if text is None else text), 'Abbreviations')
    for paragraph in body.split('\n\n'):
        if paragraph.strip().startswith('**Used without a definition'):
            return set(common.code_tokens(paragraph))
    return set()


def undefined_abbreviations(uses: dict[str, set[str]], terms: set[str], exempt: set[str]) -> dict[str, set[str]]:
    return {token: docs for token, docs in uses.items()
            if len(docs) >= ABBREVIATION_PAGES and token.lower() not in terms and token not in exempt}


@fitness('FF-DOC-08', 'docs', 'The glossary defines every identifier family and abbreviation in use',
         'A new developer or agent can read any ID or abbreviation, and FF-DOC-04 resolves exactly the '
         'identifier scheme the glossary documents.')
def nomenclature_defined(report):
    scheme = identifier_scheme()
    defined = defined_ids()
    for family in scheme:
        if not re.fullmatch(family.pattern, family.example):
            report.error('FF-DOC-08', f'example:{family.prefix}',
                         f'{GLOSSARY}: the example `{family.example}` is not a `{family.prefix}` ID')
        elif family.home and family.example not in defined:
            report.error('FF-DOC-08', f'example:{family.prefix}',
                         f'{GLOSSARY}: the example {family.example} of `{family.prefix}` is not defined')
        if family.home and not (ROOT / family.home).exists():
            report.error('FF-DOC-08', f'home:{family.prefix}',
                         f'{GLOSSARY}: `{family.prefix}` IDs are defined in {family.home}, which does not exist')
    known = {family.prefix for family in scheme}
    unknown: dict[str, str] = {}
    for doc in id_sources():
        for number, line in enumerate(read(doc).split('\n'), start=1):
            for prefix in ID_SHAPE.findall(line):
                if prefix not in known:
                    unknown.setdefault(prefix, f'{doc}:{number}')
    for prefix, where in sorted(unknown.items()):
        report.error('FF-DOC-08', f'family:{prefix}',
                     f'{where} cites a `{prefix}-…` ID, a family the glossary does not define: '
                     f'add a row to {GLOSSARY} › Identifiers')
    stems = {PurePosixPath(f).stem for f in common.tracked_files()}
    exempt = well_known_abbreviations() | {stem for stem in stems if stem.isupper()}
    for token, docs in sorted(undefined_abbreviations(abbreviation_uses(), glossary_terms(), exempt).items()):
        shown = ', '.join(sorted(docs)[:3]) + (', …' if len(docs) > 3 else '')
        report.error('FF-DOC-08', f'abbreviation:{token}',
                     f'`{token}` appears on {len(docs)} pages ({shown}) but {GLOSSARY} does not define it: '
                     f'add it to Abbreviations, or to its well-known list')


# --- FF-DOC-09 ---------------------------------------------------------------

ADR_FF = re.compile(r'\bFF-[A-Z]{2,5}-\d{2}\b')
AFFECTS = re.compile(r'^([\w.-]+):(\S+)$')


def adr_records() -> list[dict]:
    """Every ADR: number, title, status, date, `affects`, and the fitness functions its
    Enforcement section names."""
    records = []
    for doc in sorted(common.markdown_files()):
        match = ADR_FILE.match(doc)
        if not match:
            continue
        text = read(doc)
        data = common.front_matter(text).data
        body = common.body_of(text)
        title = next((line[2:].strip() for line in body.split('\n') if line.startswith('# ')), doc)
        affects = data.get('affects') or []
        records.append({'path': doc, 'number': match.group(1), 'title': title,
                        'status': data.get('status'), 'date': data.get('date'),
                        'affects': affects if isinstance(affects, list) else [affects],
                        'guards': sorted(set(ADR_FF.findall(common.section(body, 'Enforcement')))),
                        'body': body})
    return records


ARCH_PAGE = 'fitness/README.md'
ARCH_SECTION = 'Architecture fitness functions'
ARCH_ID = re.compile(r'\bFF-ARCH-\d{2}\b')


def architecture_functions() -> dict[str, dict]:
    """FF-ARCH-… → its status (`proposed` or `implemented`) and the test in a code repository
    that runs it (`repository:path`, or None), read from the table in fitness/README.md."""
    result, found = {}, False
    for table in common.tables(common.section(read(ARCH_PAGE), ARCH_SECTION)):
        header = [common.plain(cell).lower() for cell in table[0]]
        if not {'id', 'status', 'test'} <= set(header):
            continue
        found = True
        for row in table[1:]:
            identifier = ARCH_ID.search(row[header.index('id')])
            if identifier:
                tests = common.code_tokens(row[header.index('test')])
                result[identifier.group(0)] = {'status': common.plain(row[header.index('status')]).lower(),
                                               'test': tests[0] if tests else None}
    if not found:
        raise PageShapeError(f'{ARCH_PAGE}: an "{ARCH_SECTION}" table with ID, Status and Test columns')
    return result


def implemented_arch() -> set[str]:
    return {identifier for identifier, arch in architecture_functions().items() if arch['status'] == 'implemented'}


def enforcement_map(records: list[dict] | None = None) -> dict[str, list[dict]]:
    """FF-… → the current (accepted or proposed) ADRs whose Enforcement table names it."""
    result: dict[str, list[dict]] = {}
    for adr in adr_records() if records is None else records:
        if adr['status'] in CURRENT_ADR:
            for guard in adr['guards']:
                result.setdefault(guard, []).append(adr)
    return result


def snake(name: str) -> str:
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])', '_', name).lower()


def adrs_for(query: str, records: list[dict] | None = None) -> list[tuple[dict, str]]:
    """(ADR, affects entry) of every current ADR that governs `query`: `repository:path`,
    a path, or a class or module name (`OutboxWorker` finds `outbox_worker.py`)."""
    repo, _, path = query.partition(':') if AFFECTS.match(query) else ('', '', query)
    needles = {path.lower(), snake(path)}
    hits = []
    for adr in adr_records() if records is None else records:
        if adr['status'] not in CURRENT_ADR:
            continue
        for entry in adr['affects']:
            match = AFFECTS.match(str(entry))
            if not match:
                continue
            entry_repo, entry_path = match.groups()
            if repo:
                inside = path == entry_path or path.startswith(entry_path + '/') or entry_path.startswith(path + '/')
                found = repo == entry_repo and inside
            else:
                found = any(needle and needle in str(entry).lower() for needle in needles)
            if found:
                hits.append((adr, str(entry)))
    return hits


@fitness('FF-DOC-09', 'docs', 'ADRs are significant, in decision order, enforced and linked',
         'Each ADR states its significance and the code it governs, numbers follow decision dates, '
         'each accepted ADR names the fitness functions that guard it, and a superseded ADR names '
         'its successor.')
def adrs_enforced(report):
    records = adr_records()
    by_number = {adr['number']: adr for adr in records}
    previous = None
    for adr in records:
        doc, number = adr['path'], adr['number']
        if '**Architectural significance:**' not in adr['body']:
            report.error('FF-DOC-09', f'{doc}:significance',
                         f'{doc} does not state its **Architectural significance:** (decisions/README.md#what-belongs-in-an-adr)')
        decided = common.parse_date(adr['date'])
        if not decided:
            report.error('FF-DOC-09', f'{doc}:date', f'{doc}: `date` must be YYYY-MM-DD')
        elif previous and decided < previous[1]:
            report.error('FF-DOC-09', f'{doc}:order',
                         f'ADR-{number} is dated {decided}, before ADR-{previous[0]} ({previous[1]}): '
                         f'numbers follow decision dates, and a new ADR takes the next number')
        if decided:
            previous = (number, decided)
        if not adr['title'].startswith(f'ADR-{number}: '):
            report.error('FF-DOC-09', f'{doc}:title', f'{doc}: the title must start with `ADR-{number}: `')
        if adr['status'] in CURRENT_ADR:
            if not adr['affects']:
                report.error('FF-DOC-09', f'{doc}:affects', f'{doc} declares no `affects` (repository:path of the code it governs)')
            for entry in adr['affects']:
                match = AFFECTS.match(str(entry))
                if not match or match.group(1) not in common.known_repos():
                    report.error('FF-DOC-09', f'{doc}:affects:{entry}',
                                 f'{doc}: `affects` entry `{entry}` is not repository:path with a repository of fitness/repos.json')
                elif match.group(1) == THIS_REPO and not (ROOT / match.group(2)).exists():
                    report.error('FF-DOC-09', f'{doc}:affects:{entry}', f'{doc} affects `{entry}`, which does not exist here')
        if adr['status'] == 'accepted':
            if not adr['guards']:
                report.error('FF-DOC-09', f'{doc}:guards',
                             f'{doc} is accepted but its Enforcement section names no fitness function')
            elif all(guard.startswith('FF-ARCH-') and guard not in implemented_arch() for guard in adr['guards']):
                report.info('FF-DOC-09', f'{doc}:proposed-only', f'{doc} is guarded only by proposed FF-ARCH checks')
        successor = re.search(r'Superseded by:\s*ADR-(\d{4})', adr['body'])
        if adr['status'] == 'superseded' and not successor:
            report.error('FF-DOC-09', f'{doc}:successor', f'{doc} is superseded but names no `Superseded by: ADR-NNNN`')
        for old in re.findall(r'Supersedes:\s*ADR-(\d{4})', adr['body']):
            target = by_number.get(old)
            back = re.search(r'Superseded by:\s*ADR-(\d{4})', target['body']) if target else None
            if not target or target['status'] != 'superseded' or not back or back.group(1) != number:
                report.error('FF-DOC-09', f'{doc}:supersedes:{old}',
                             f'ADR-{number} supersedes ADR-{old}, which must be `superseded` and say `Superseded by: ADR-{number}`')
