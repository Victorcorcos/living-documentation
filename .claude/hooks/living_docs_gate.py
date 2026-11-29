"""The agent gate: a Claude Code Stop hook that runs what CI runs before an agent finishes.

When the agent's turn left changes behind (edits, or commits not on any remote), the gate runs
the CI steps in the checkout the agent works in. If one fails, it blocks the stop once and hands
the agent only the lines that explain the failure. If the retry still fails, it lets the agent
stop and tells the person: some failures only a person can resolve, and an agent must never
weaken a check or invent a decision to get past one.

Python 3.10+ standard library only, like the checks it runs. Configured in .claude/settings.json.
"""
from __future__ import annotations

import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

# What CI runs on every pull request, as (working directory, command). A test compares this list
# with .github/workflows, so the gate never predicts a different build than CI's.
CHECKS = [
    ('.', 'make test'),
    ('.', 'make check'),
    ('.', 'make drift'),
    # The stand-in for acme-shop's own CI (.github/workflows/acme-shop.yml): delete both with
    # example-code/. Your code repositories run their tests in their own gate.
    ('example-code/acme-shop', 'python3 -m unittest -v'),
]
TIMEOUT = 60            # seconds per command
MAX_LINES = 40          # per failing command, so the report stays short in the agent's context
HOME = Path(__file__).resolve().parents[2]
SUMMARY = re.compile(r'^\d+ error\(s\), ')
ADVICE = ('Fix the page, or the code, and finish again. Never weaken a check or invent a decision to make '
          'it pass (AGENTS.md). If only a person can resolve a failure, say so: the gate then lets you stop.')


def checkout(event: dict) -> Path:
    """The living-documentation checkout the agent works in: the one around its `cwd`, which
    follows it into a worktree or a subfolder, else the one that holds this script."""
    try:
        top = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=event.get('cwd') or HOME,
                             capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return HOME
    return Path(top) if (Path(top) / 'fitness/livingdoc').is_dir() else HOME


def changed(root: Path) -> bool:
    """True when the checkout has edits, or commits that no remote has yet. When Git cannot
    tell, the gate runs: a skipped check must never hide a failure."""
    def git(*args: str) -> str:
        return subprocess.run(['git', *args], cwd=root, capture_output=True, text=True, check=True).stdout
    try:
        edits = git('status', '--porcelain').strip()
        unpushed = git('rev-list', '--count', 'HEAD', '--not', '--remotes').strip()
    except (OSError, subprocess.CalledProcessError):
        return True
    return bool(edits) or unpushed != '0'


def run(root: Path, directory: str, command: str) -> tuple[int, str]:
    """(exit code, stdout and stderr) of one CI step. No bytecode is written, so the checkout
    stays exactly as the agent left it."""
    try:
        done = subprocess.run(shlex.split(command), cwd=root / directory, capture_output=True, text=True,
                              timeout=TIMEOUT, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
    except subprocess.TimeoutExpired:
        return 124, f'timed out after {TIMEOUT} seconds'
    except OSError as error:
        return 127, f'could not run in {directory}: {error}'
    return done.returncode, done.stdout + done.stderr


def failing_lines(output: str) -> list[str]:
    """The lines that explain a failure: the ✗ blocks and the summary of a fitness-function
    report, else unittest's failures, else the whole output. Capped at MAX_LINES."""
    lines = [line for line in output.rstrip('\n').split('\n') if not line.startswith('make: ***')]
    blocks, inside = [], False
    for line in lines:
        if line.startswith('✗'):
            inside = True
        elif not line.startswith('    '):
            inside = False
        if inside:
            blocks.append(line)
    if blocks:
        lines = blocks + [line for line in lines if SUMMARY.match(line)]
    else:
        separator = next((i for i, line in enumerate(lines) if line.startswith('=' * 20)), 0)
        lines = lines[separator:]
    if len(lines) > MAX_LINES:
        lines = lines[:MAX_LINES - 1] + [f'… {len(lines) - MAX_LINES + 1} more lines']
    return lines


def report(failures: list[tuple[str, str, list[str]]]) -> str:
    out = [f'The agent gate ran what CI runs, and {len(failures)} step(s) fail, so CI would fail:']
    for directory, command, lines in failures:
        where = '' if directory == '.' else f'(cd {directory}) '
        out += ['', f'$ {where}{command}', *lines]
    return '\n'.join(out)


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except ValueError:
        event = {}
    if event.get('background_tasks'):
        return 0  # the session is only paused for background work; the gate runs when the turn ends
    root = checkout(event)
    if not changed(root):
        return 0
    failures = []
    for directory, command in CHECKS:
        code, output = run(root, directory, command)
        if code:
            failures.append((directory, command, failing_lines(output)))
    if not failures:
        return 0
    if event.get('stop_hook_active'):
        message = f'{report(failures)}\n\nThe agent already tried once; a person decides what happens next.'
        print(json.dumps({'systemMessage': message}))
    else:
        print(json.dumps({'decision': 'block', 'reason': f'{report(failures)}\n\n{ADVICE}'}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
