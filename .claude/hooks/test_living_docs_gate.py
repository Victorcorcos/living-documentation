"""Tests of the agent gate. Each behavior is tested on its failure path too: a gate that never
blocks proves nothing."""
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import living_docs_gate as gate  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]

LIVINGDOC_FAILURE = '\n'.join([
    '✓ FF-DOC-01 Links, anchors and named paths resolve',
    '✗ FF-CODE-03 Only the outbox worker creates shipments',
    '    ERROR: acme-shop checkout/payment.py:9 calls the carrier outside the outbox worker',
    '    Enforces ADR-0004: Create shipments from an outbox. To change a decision, supersede its ADR.',
    '✓ FF-CODE-04 Every implemented FF-ARCH is a test in its code repository',
    '',
    '1 error(s), 0 warning(s), 1 known drift, 16 fitness function(s) run, 0 skipped',
    'make: *** [drift] Error 1',
])
UNITTEST_FAILURE = '\n'.join([
    'test_paid (tests.test_architecture.T) ... ok',
    'test_outage (tests.test_architecture.T) ... FAIL',
    '',
    '=' * 70,
    'FAIL: test_outage (tests.test_architecture.T)',
    '-' * 70,
    'AssertionError: the carrier was called',
    '',
    'FAILED (failures=1)',
])


def ci_steps() -> list[tuple[str, str]]:
    """(working directory, command) of every step the pull-request workflows run."""
    steps = []
    for workflow in sorted((ROOT / '.github/workflows').glob('*.yml')):
        text = workflow.read_text(encoding='utf-8')
        if not re.search(r'^\s*pull_request:', text, re.M):
            continue
        directory = re.search(r'working-directory:\s*(\S+)', text)
        for command in re.findall(r'^\s*- run:\s*(.+?)\s*$', text, re.M):
            steps.append((directory.group(1) if directory else '.', command))
    return steps


class CiTest(unittest.TestCase):
    def test_the_gate_runs_what_ci_runs(self):
        self.assertEqual(sorted(gate.CHECKS), sorted(ci_steps()),
                         'The agent gate and the pull-request workflows disagree: '
                         'update CHECKS in .claude/hooks/living_docs_gate.py')


class ReportTest(unittest.TestCase):
    def test_a_fitness_report_keeps_its_failing_blocks_and_summary(self):
        self.assertEqual(gate.failing_lines(LIVINGDOC_FAILURE), LIVINGDOC_FAILURE.split('\n')[1:4] + [
            '1 error(s), 0 warning(s), 1 known drift, 16 fitness function(s) run, 0 skipped'])

    def test_a_unittest_report_starts_at_its_first_failure(self):
        self.assertEqual(gate.failing_lines(UNITTEST_FAILURE), UNITTEST_FAILURE.split('\n')[3:])

    def test_a_long_report_is_cut(self):
        lines = gate.failing_lines('\n'.join(f'line {n}' for n in range(100)))
        self.assertEqual(len(lines), gate.MAX_LINES)
        self.assertEqual(lines[-1], f'… {100 - gate.MAX_LINES + 1} more lines')

    def test_a_step_that_cannot_start_fails(self):
        self.assertEqual(gate.run(ROOT, 'no-such-folder', 'make check')[0], 127)


class DecisionTest(unittest.TestCase):
    def gate_output(self, stdin, failing=True, changed=True):
        commands = []

        def run(root, directory, command):
            commands.append(command)
            return (1, LIVINGDOC_FAILURE) if failing and command == 'make drift' else (0, 'OK')

        with patch.object(gate, 'run', run), patch.object(gate, 'changed', return_value=changed), \
                patch.object(gate, 'checkout', return_value=ROOT), patch('sys.stdin', io.StringIO(stdin)), \
                redirect_stdout(io.StringIO()) as out:
            self.assertEqual(gate.main(), 0)
        return (json.loads(out.getvalue()) if out.getvalue() else None), commands

    def test_a_failure_blocks_the_stop_and_explains_it(self):
        output, commands = self.gate_output(json.dumps({'stop_hook_active': False}))
        self.assertEqual(commands, [command for _, command in gate.CHECKS])
        self.assertEqual(output['decision'], 'block')
        self.assertIn('$ make drift\n✗ FF-CODE-03', output['reason'])
        self.assertIn('Never weaken a check', output['reason'])

    def test_a_failure_after_the_retry_goes_to_the_person(self):
        output, _ = self.gate_output(json.dumps({'stop_hook_active': True}))
        self.assertNotIn('decision', output)
        self.assertIn('a person decides', output['systemMessage'])

    def test_passing_steps_let_the_agent_stop(self):
        self.assertEqual(self.gate_output('{}', failing=False)[0], None)

    def test_nothing_runs_without_changes_or_while_work_is_in_flight(self):
        self.assertEqual(self.gate_output('{}', changed=False), (None, []))
        self.assertEqual(self.gate_output(json.dumps({'background_tasks': [{'id': 't1'}]})), (None, []))

    def test_unreadable_input_still_runs_the_gate(self):
        self.assertEqual(self.gate_output('not json')[0]['decision'], 'block')


class GitTest(unittest.TestCase):
    def git(self, cwd, *args):
        subprocess.run(['git', '-c', 'user.name=Gate test', '-c', 'user.email=gate@example.com', *args],
                       cwd=cwd, check=True, capture_output=True)

    def test_edits_and_unpushed_commits_are_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            remote, repo = Path(directory, 'remote.git'), Path(directory, 'repo')
            self.git(directory, 'init', '--bare', str(remote))
            self.git(directory, 'init', str(repo))
            (repo / 'page.md').write_text('one\n')
            self.git(repo, 'add', 'page.md')
            self.git(repo, 'commit', '-m', 'one')
            self.assertTrue(gate.changed(repo), 'a commit that no remote has')
            self.git(repo, 'remote', 'add', 'origin', str(remote))
            self.git(repo, 'push', 'origin', 'HEAD:main')
            self.assertFalse(gate.changed(repo), 'clean and pushed')
            (repo / 'page.md').write_text('two\n')
            self.assertTrue(gate.changed(repo), 'an edit')

    def test_the_gate_checks_the_checkout_around_the_agent(self):
        with tempfile.TemporaryDirectory() as directory:
            docs, code = Path(directory, 'docs'), Path(directory, 'code')
            (docs / 'fitness/livingdoc').mkdir(parents=True)
            (docs / 'notes').mkdir()
            code.mkdir()
            self.git(docs, 'init')
            self.git(code, 'init')
            self.assertEqual(gate.checkout({'cwd': str(docs / 'notes')}).resolve(), docs.resolve())
            self.assertEqual(gate.checkout({'cwd': str(code)}), gate.HOME, 'a checkout without the checks')
            self.assertEqual(gate.checkout({'cwd': directory}), gate.HOME, 'not a checkout')


if __name__ == '__main__':
    unittest.main()
