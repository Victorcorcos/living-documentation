"""Tests of the fitness functions themselves. Each check is tested on its failure path too:
a check that never fails proves nothing."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import checks_code  # noqa: E402
import checks_docs  # noqa: E402
import common  # noqa: E402
import report  # noqa: E402


class MarkdownTest(unittest.TestCase):
    def test_github_slugs_drop_punctuation_and_emoji(self):
        self.assertEqual(common.github_slug('What is Living Documentation? 🌱'), 'what-is-living-documentation-')
        self.assertEqual(common.github_slug('1. One home per fact'), '1-one-home-per-fact')
        self.assertEqual(common.github_slug('`AGENTS.md` and CLAUDE.md'), 'agentsmd-and-claudemd')

    def test_repeated_headings_get_numbered_anchors(self):
        self.assertEqual(common.anchors('## Example\n## Example\n'), {'example', 'example-1'})

    def test_github_slugs_keep_emoji_variation_selectors_and_joiners(self):
        # These IDs were verified against the README rendered by GitHub.
        for heading, expected in [
            ('Anti-patterns ⚠️', 'anti-patterns-\ufe0f'),
            ('The repository structure 🗂️', 'the-repository-structure-\ufe0f'),
            ('How to create one, step by step 🛠️', 'how-to-create-one-step-by-step-\ufe0f'),
            ('Didactic Example 👨‍💻', 'didactic-example-\u200d'),
        ]:
            with self.subTest(heading=heading):
                self.assertEqual(common.github_slug(heading), expected)

    def test_links_require_the_github_anchor_including_invisible_characters(self):
        text = ('# Anti-patterns ⚠️\n'
                '[broken](#anti-patterns-)\n'
                '[encoded](#anti-patterns-%EF%B8%8F)\n'
                '<a href="#anti-patterns-️">literal</a>\n')
        with patch.object(common, 'tracked_files', return_value=['README.md']), \
                patch.object(common, 'markdown_files', return_value=['README.md']), \
                patch.object(checks_docs, 'read', return_value=text):
            result = report.Report()
            checks_docs.links_resolve(result)
        self.assertEqual([f.key for f in result.findings], ['FF-DOC-01:README.md:#anti-patterns-'])

    def test_links_ignore_code(self):
        text = 'See [a](a.md) and `[b](b.md)`.\n```\n[c](c.md)\n```\n<a href="d.md">d</a>'
        self.assertEqual([target for _, target in common.links(text)], ['a.md', 'd.md'])

    def test_tables_drop_the_separator(self):
        self.assertEqual(common.tables('| A | B |\n| --- | --- |\n| 1 | 2 |\n'), [[['A', 'B'], ['1', '2']]])

    def test_section_stops_at_the_next_heading_of_its_level(self):
        text = '## One\nfirst\n### Sub\nnested\n## Two\nsecond'
        self.assertEqual(common.section(text, 'One').strip(), 'first\n### Sub\nnested')


class FrontMatterTest(unittest.TestCase):
    def test_scalars_lists_and_comments(self):
        fm = common.front_matter('---\n# a comment\nowner: "@me"\nreview_every_days: 30\naffects:\n  - a:b\n---\nbody')
        self.assertEqual(fm.data, {'owner': '@me', 'review_every_days': 30, 'affects': ['a:b']})
        self.assertEqual(fm.errors, [])

    def test_unsupported_syntax_is_reported(self):
        self.assertTrue(common.front_matter('---\nowner: x\n  nested: y\n---\n').errors)


class KnownDriftTest(unittest.TestCase):
    def test_registered_drift_is_known_and_resolved_drift_is_an_error(self):
        result = report.Report()
        result.ran.update({'FF-X-01'})
        result.error('FF-X-01', 'seen', 'still there')
        result.apply_known_drift([
            {'id': 'DRIFT-901', 'check': 'FF-X-01', 'key': 'FF-X-01:seen'},
            {'id': 'DRIFT-902', 'check': 'FF-X-01', 'key': 'FF-X-01:gone', 'question': 'Q-901'},
            {'id': 'DRIFT-903', 'check': 'FF-Y-01', 'key': 'FF-Y-01:not-run'},
        ])
        levels = {f.key: f.level for f in result.findings}
        self.assertEqual(levels['FF-X-01:seen'], 'known')
        self.assertEqual(levels['FF-X-01:stale:DRIFT-902'], 'error')
        self.assertNotIn('FF-Y-01:stale:DRIFT-903', levels)


class NomenclatureTest(unittest.TestCase):
    GLOSSARY = """# Glossary

## Identifiers

| Identifier | Meaning | Defined in | Example |
| --- | --- | --- | --- |
| `Q-NNN` | Question | [QUESTIONS.md](QUESTIONS.md) | Q-002 |
| `R-SHP-NN` | Requirement | [Requirements](requirements/README.md#shipments) | R-SHP-01 |
| `ADR-NNNN` | ADR | [decisions/adr/](decisions/adr/) | ADR-0004 |
| `SHOP-NNN` | Ticket | [Tracker](https://tracker.example.com/) | SHOP-142 |

## Abbreviations

| Abbreviation | Stands for | See |
| --- | --- | --- |
| `ADR` | Architecture Decision Record | x |

**Used without a definition:** `HTTP` and `JSON`, and file names.
"""

    def test_the_scheme_is_read_from_the_identifiers_table(self):
        scheme = checks_docs.identifier_scheme(self.GLOSSARY)
        self.assertEqual([(f.prefix, f.home, f.example) for f in scheme],
                         [('Q', 'QUESTIONS.md', 'Q-002'), ('R-SHP', 'requirements/README.md', 'R-SHP-01'),
                          ('ADR', 'decisions/adr', 'ADR-0004'), ('SHOP', None, 'SHOP-142')])
        self.assertEqual(checks_docs.family_of('R-SHP-01', scheme).prefix, 'R-SHP')
        self.assertIsNone(checks_docs.family_of('R-SHP-001', scheme))

    def test_external_ids_are_known_but_not_resolved(self):
        pattern = checks_docs.reference_pattern(checks_docs.identifier_scheme(self.GLOSSARY))
        self.assertEqual(pattern.findall('Q-002, R-SHP-01, ADR-0004 and SHOP-142'), ['Q-002', 'R-SHP-01', 'ADR-0004'])

    def test_a_glossary_without_identifiers_is_a_page_shape_error(self):
        with self.assertRaises(common.PageShapeError):
            checks_docs.identifier_scheme('# Glossary\n')

    def test_abbreviations_ignore_code_links_ids_and_compounds(self):
        uses = checks_docs.abbreviation_uses({
            'a.md': 'DPMS sends `SQL`. See [README](README.md), FF-CODE-03, FF-CODE checks and ADR-NNNN.',
            'b.md': '> [!TIP]\n> DPMS and the XYZ team. <!-- SQL --> https://example.com/ABC',
        })
        self.assertEqual(uses, {'DPMS': {'a.md', 'b.md'}, 'README': {'a.md'}, 'XYZ': {'b.md'}})

    def test_an_abbreviation_on_two_pages_needs_a_row_or_an_exemption(self):
        uses = {'ADR': {'a.md', 'b.md'}, 'HTTP': {'a.md', 'b.md'}, 'TBD': {'a.md', 'b.md'}, 'XYZ': {'b.md'}}
        exempt = checks_docs.well_known_abbreviations(self.GLOSSARY)
        self.assertEqual(exempt, {'HTTP', 'JSON'})
        self.assertEqual(list(checks_docs.undefined_abbreviations(uses, checks_docs.glossary_terms(self.GLOSSARY), exempt)), ['TBD'])


class AdrTest(unittest.TestCase):
    SIGNIFICANT = '**Architectural significance:** structure.'

    def adr(self, number, date, status='accepted', guards=('FF-DOC-01',), body=SIGNIFICANT, affects=('living-documentation:fitness',)):
        return {'path': f'decisions/adr/{number}-x.md', 'number': number, 'title': f'ADR-{number}: X',
                'date': date, 'status': status, 'guards': list(guards), 'body': body, 'affects': list(affects)}

    def run_with(self, records):
        original = checks_docs.adr_records
        checks_docs.adr_records = lambda: records
        try:
            result = report.Report()
            checks_docs.adrs_enforced(result)
            return sorted(f.key for f in result.findings if f.level == 'error')
        finally:
            checks_docs.adr_records = original

    def test_a_valid_adr_passes(self):
        self.assertEqual(self.run_with([self.adr('0001', '2026-01-12')]), [])

    def test_numbers_follow_dates(self):
        keys = self.run_with([self.adr('0001', '2026-02-01'), self.adr('0002', '2026-01-01')])
        self.assertEqual(keys, ['FF-DOC-09:decisions/adr/0002-x.md:order'])

    def test_an_accepted_adr_needs_significance_guards_and_known_affects(self):
        keys = self.run_with([self.adr('0001', '2026-01-12', guards=(), body='', affects=('nowhere:x',))])
        self.assertEqual(keys, ['FF-DOC-09:decisions/adr/0001-x.md:affects:nowhere:x',
                                'FF-DOC-09:decisions/adr/0001-x.md:guards',
                                'FF-DOC-09:decisions/adr/0001-x.md:significance'])

    def test_supersession_links_both_ways(self):
        old = self.adr('0001', '2026-01-12', status='superseded', affects=())
        new = self.adr('0002', '2026-02-01', body=self.SIGNIFICANT + '\nSupersedes: ADR-0001')
        self.assertEqual(self.run_with([old, new]), ['FF-DOC-09:decisions/adr/0001-x.md:successor',
                                                     'FF-DOC-09:decisions/adr/0002-x.md:supersedes:0001'])
        old['body'] += '\nSuperseded by: ADR-0002'
        self.assertEqual(self.run_with([old, new]), [])

    def test_only_current_adrs_are_enforced_and_found(self):
        records = [self.adr('0001', '2026-01-12', status='superseded', affects=('acme-shop:shipments/outbox_worker.py',)),
                   self.adr('0002', '2026-02-01', affects=('acme-shop:shipments/outbox_worker.py',))]
        self.assertEqual([a['number'] for a in checks_docs.enforcement_map(records)['FF-DOC-01']], ['0002'])
        self.assertEqual([a['number'] for a, _ in checks_docs.adrs_for('OutboxWorker', records)], ['0002'])
        self.assertEqual([a['number'] for a, _ in checks_docs.adrs_for('acme-shop:shipments', records)], ['0002'])
        self.assertEqual(checks_docs.adrs_for('other-repo:shipments', records), [])

    def test_a_failing_check_names_the_decision_it_enforces(self):
        result = report.Report()
        result.ran.add('FF-CODE-03')
        result.error('FF-CODE-03', 'x', 'calls the carrier from checkout')
        self.assertIn('Enforces ADR-0004', result.render())


class CodeCheckTest(unittest.TestCase):
    def test_a_call_outside_the_outbox_fails(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            (repo / 'checkout').mkdir()
            (repo / 'checkout/payment.py').write_text('parcel_client.create_shipment(order.id)  # wrong\n')
            (repo / 'checkout/notes.py').write_text('# create_shipment( is only mentioned here\n')
            original = checks_code.checkout
            checks_code.checkout = lambda name: repo
            try:
                result = report.Report()
                checks_code.shipments_only_from_outbox(result)
            finally:
                checks_code.checkout = original
        self.assertEqual([f.key for f in result.findings], ['FF-CODE-03:checkout/payment.py:1'])


class ArchitectureFitnessTest(unittest.TestCase):
    PAGE = ('## Architecture fitness functions\n\n'
            '| ID | Rule | Status | Test | What it checks |\n| --- | --- | --- | --- | --- |\n'
            '| <a id="ff-arch-01"></a>FF-ARCH-01 | r | implemented | `acme-shop:tests/test_a.py` | x |\n'
            '| <a id="ff-arch-02"></a>FF-ARCH-02 | r | proposed | — | x |\n')

    def test_the_table_gives_each_status_and_test(self):
        with patch.object(checks_docs, 'read', return_value=self.PAGE):
            self.assertEqual(checks_docs.architecture_functions(), {
                'FF-ARCH-01': {'status': 'implemented', 'test': 'acme-shop:tests/test_a.py'},
                'FF-ARCH-02': {'status': 'proposed', 'test': None}})
        with patch.object(checks_docs, 'read', return_value='## Architecture fitness functions\n'), \
                self.assertRaises(common.PageShapeError):
            checks_docs.architecture_functions()

    def run_with(self, functions, files):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            for name, text in files.items():
                (repo / name).parent.mkdir(parents=True, exist_ok=True)
                (repo / name).write_text(text)
            with patch.object(checks_docs, 'architecture_functions', return_value=functions), \
                    patch.object(common, 'find_repo', return_value=repo):
                result = report.Report()
                checks_code.architecture_tests_exist(result)
        return [f.key for f in result.findings]

    def test_an_implemented_guard_is_a_test_that_names_it(self):
        functions = {'FF-ARCH-01': {'status': 'implemented', 'test': 'acme-shop:tests/test_a.py'},
                     'FF-ARCH-02': {'status': 'proposed', 'test': None}}
        self.assertEqual(self.run_with(functions, {'tests/test_a.py': '"""FF-ARCH-01: x"""'}), [])
        self.assertEqual(self.run_with(functions, {'tests/test_a.py': '"""no ID"""'}), ['FF-CODE-04:FF-ARCH-01'])
        self.assertEqual(self.run_with(functions, {}), ['FF-CODE-04:FF-ARCH-01'])

    def test_a_claim_without_a_test_or_with_an_unknown_status_fails(self):
        functions = {'FF-ARCH-01': {'status': 'implemented', 'test': None},
                     'FF-ARCH-02': {'status': 'done', 'test': None}}
        self.assertEqual(self.run_with(functions, {}), ['FF-CODE-04:FF-ARCH-01', 'FF-CODE-04:FF-ARCH-02'])


if __name__ == '__main__':
    unittest.main()
