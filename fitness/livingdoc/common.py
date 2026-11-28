"""Shared helpers: repository files, Markdown, front matter and JSON.

Standard library only, so the checks run anywhere Python 3.10+ runs.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import unicodedata
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
# The name ADRs use for this repository in `affects` (for example `living-documentation:fitness`).
THIS_REPO = 'living-documentation'
TEXT_SUFFIXES = {'.md', '.json', '.yml', '.yaml', '.py', '.txt', '.toml', ''}


class PageShapeError(Exception):
    """A page lost the structure a fitness function reads: a heading, a table or a marker."""


# --- Files -----------------------------------------------------------------------

def tracked_files() -> list[str]:
    """Paths relative to ROOT: tracked files plus new, unignored ones."""
    try:
        out = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
        names = [name for name in out.split('\0') if name]
        return sorted({name for name in names if (ROOT / name).is_file()})
    except (subprocess.CalledProcessError, FileNotFoundError):
        return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
                      if p.is_file() and '.git' not in p.parts)


def markdown_files() -> list[str]:
    """Every Markdown page. A symlink (CLAUDE.md → AGENTS.md) is an alias, not another page."""
    return [f for f in tracked_files() if f.endswith('.md') and not (ROOT / f).is_symlink()]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding='utf-8')


def normalize(path: str) -> str:
    """`a/b/../c` → `a/c`, without touching the file system."""
    parts: list[str] = []
    for part in PurePosixPath(path).parts:
        if part == '..':
            if parts:
                parts.pop()
        elif part != '.':
            parts.append(part)
    return '/'.join(parts)


# --- Markdown --------------------------------------------------------------------

FENCE = re.compile(r'^(```|~~~)')


def strip_code(text: str) -> str:
    """Blank fenced blocks and inline code, keeping line numbers."""
    lines, inside = [], False
    for line in text.split('\n'):
        if FENCE.match(line.strip()):
            inside = not inside
            lines.append('')
        elif inside:
            lines.append('')
        else:
            lines.append(re.sub(r'`[^`\n]*`', lambda m: ' ' * len(m.group(0)), line))
    return '\n'.join(lines)


def without_fences(text: str) -> str:
    """Blank fenced blocks only, keeping inline code and line numbers."""
    lines, inside = [], False
    for line in text.split('\n'):
        if FENCE.match(line.strip()):
            inside = not inside
            lines.append('')
        else:
            lines.append('' if inside else line)
    return '\n'.join(lines)


def rendered_heading(text: str) -> str:
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)      # links → their text
    text = re.sub(r'<[^>]+>', '', text)                         # inline HTML
    return text.replace('`', '')


def github_slug(heading: str) -> str:
    """GitHub drops punctuation and emoji, but keeps Unicode marks and joiners."""
    slug = rendered_heading(heading).strip().lower()
    slug = ''.join(char for char in slug
                   if re.match(r'[\w\- ]', char)
                   or unicodedata.category(char).startswith('M')
                   or char in '\u200c\u200d')
    return slug.replace(' ', '-')


def anchors(text: str) -> set[str]:
    """GitHub heading anchors and explicit <a id/name> anchors of a page."""
    found: set[str] = set()
    counts: dict[str, int] = {}
    for line in without_fences(text).split('\n'):
        match = re.match(r'^#{1,6}\s+(.*?)\s*#*\s*$', line)
        if match:
            slug = github_slug(match.group(1))
            n = counts.get(slug, 0)
            found.add(slug if n == 0 else f'{slug}-{n}')
            counts[slug] = n + 1
    found.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', text))
    return found


LINK = re.compile(r'\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)')
HTML_LINK = re.compile(r'<a\s+[^>]*href="([^"]+)"')


def links(text: str) -> list[tuple[int, str]]:
    """(line number, target) of every Markdown or HTML link outside code."""
    result = []
    for number, line in enumerate(strip_code(text).split('\n'), start=1):
        for match in LINK.finditer(line):
            result.append((number, match.group(1)))
        for match in HTML_LINK.finditer(line):
            result.append((number, match.group(1)))
    return result


def section(text: str, heading: str) -> str:
    """The body under the first heading whose text equals `heading`, up to the next
    heading of the same or a higher level."""
    lines = text.split('\n')
    start, level = None, 0
    for i, line in enumerate(lines):
        match = re.match(r'^(#{1,6})\s+(.*?)\s*$', line)
        if not match:
            continue
        if start is None and rendered_heading(match.group(2)).strip() == heading:
            start, level = i + 1, len(match.group(1))
        elif start is not None and len(match.group(1)) <= level:
            return '\n'.join(lines[start:i])
    return '\n'.join(lines[start:]) if start is not None else ''


def split_row(line: str) -> list[str]:
    body = line.strip()
    if body.startswith('|'):
        body = body[1:]
    if body.endswith('|'):
        body = body[:-1]
    cells = re.split(r'(?<!\\)\|', body)
    return [c.strip().replace('\\|', '|') for c in cells]


def tables(text: str) -> list[list[list[str]]]:
    """Every Markdown table as rows of cells; the header row first, separator dropped."""
    blocks, current = [], []
    for line in without_fences(text).split('\n'):
        if line.strip().startswith('|'):
            current.append(line)
            continue
        if current:
            blocks.append(current)
            current = []
    if current:
        blocks.append(current)
    parsed = []
    for block in blocks:
        rows = [split_row(line) for line in block]
        if len(rows) >= 2 and all(re.fullmatch(r':?-{3,}:?', c) for c in rows[1] if c):
            rows = [rows[0]] + rows[2:]
        parsed.append(rows)
    return parsed


def code_tokens(cell: str) -> list[str]:
    return re.findall(r'`([^`]+)`', cell)


def plain(cell: str) -> str:
    cell = re.sub(r'<a\s+[^>]*></a>', '', cell)
    cell = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', cell)
    return cell.replace('`', '').replace('**', '').strip()


# --- Front matter ----------------------------------------------------------------

@dataclass
class FrontMatter:
    data: dict = field(default_factory=dict)
    present: bool = False
    errors: list[str] = field(default_factory=list)


def front_matter(text: str) -> FrontMatter:
    """A deliberately small YAML subset: `key: value`, `key:` followed by `  - item`
    lines, and `#` comment lines. Anything else is reported, so every tool reads it alike."""
    if not text.startswith('---\n'):
        return FrontMatter()
    end = text.find('\n---\n', 4)
    if end < 0:
        return FrontMatter(present=True, errors=['front matter is not closed with ---'])
    fm = FrontMatter(present=True)
    current = None
    for number, raw in enumerate(text[4:end].split('\n'), start=2):
        line = raw.rstrip()
        if not line or line.lstrip().startswith('#'):
            continue
        item = re.match(r'^\s+-\s+(.*)$', line)
        pair = re.match(r'^([A-Za-z_][\w-]*):(?:\s+(.*))?$', line)
        if item and current is not None:
            fm.data[current].append(_scalar(item.group(1)))
        elif pair and pair.group(2) not in (None, ''):
            fm.data[pair.group(1)] = _scalar(pair.group(2))
            current = None
        elif pair:
            current = pair.group(1)
            fm.data[current] = []
        else:
            fm.errors.append(f'line {number}: unsupported front matter syntax: {line!r}')
    return fm


def _scalar(value: str):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
        return value[1:-1]
    if re.fullmatch(r'-?\d+', value):
        return int(value)
    return value


def body_of(text: str) -> str:
    if text.startswith('---\n'):
        end = text.find('\n---\n', 4)
        if end >= 0:
            return text[end + 5:]
    return text


def parse_date(value) -> date | None:
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        return None


# --- JSON and code repositories --------------------------------------------------

def load_json(rel: str):
    return json.loads(read(rel))


def repos_config() -> dict:
    return load_json('fitness/repos.json')['repositories']


def known_repos() -> set[str]:
    return set(repos_config()) | {THIS_REPO}


def find_repo(name: str) -> Path | None:
    """A code repository: its `path` in fitness/repos.json (relative to this repository),
    else $LIVINGDOC_REPOS_DIR/<name>, else a sibling checkout <any ancestor>/<name>."""
    config = repos_config().get(name, {})
    candidates = [ROOT / config['path']] if config.get('path') else []
    base = os.environ.get('LIVINGDOC_REPOS_DIR')
    if base:
        candidates.append(Path(base) / name)
    candidates += [parent / name for parent in ROOT.parents]
    return next((path for path in candidates if path.is_dir()), None)
