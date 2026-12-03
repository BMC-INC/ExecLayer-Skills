"""Check the exact SQL in every signed-record candidate with public example records."""
from contextlib import closing, contextmanager
import html
import json
from pathlib import Path
import re
import sqlite3
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_cases():
    """Load shared fixtures, then one JSON array per slug under tests/cases/."""
    cases = json.loads((ROOT / 'tests/record-cases.json').read_text())
    extra = ROOT / 'tests' / 'cases'
    if extra.is_dir():
        for path in sorted(extra.glob('*.json')):
            slug = path.stem
            if slug in cases:
                raise RuntimeError(f'fixture slug {slug} is already in record-cases.json')
            cases[slug] = json.loads(path.read_text())
    return cases


CASES = load_cases()


# Mirrors scripts/record_release/qualify.py::exercise in BMC-INC/Agent-Clawbrary
# at b7b2e09c189b3409d5eebbf810575776f78ce464. Update together on policy changes.
RELEASE_FUNCTIONS = {'json', 'json_valid', 'json_type', 'json_extract',
                     'nullif', 'trim', 'glob', 'substr'}


@contextmanager
def release_database():
    def authorize(action, arg1, arg2, database, trigger):
        if action == sqlite3.SQLITE_SELECT or (
                action == sqlite3.SQLITE_FUNCTION and arg2 in RELEASE_FUNCTIONS):
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY

    # Give each record a fresh SQLite VM so the instruction budget applies per execution.
    with closing(sqlite3.connect(':memory:', cached_statements=0)) as db:
        db.execute('pragma query_only=on')
        db.set_authorizer(authorize)
        db.set_progress_handler(lambda: 1, 100_000)
        yield db


class RecordWorksheets(unittest.TestCase):
    def test_release_database_rejects_unsupported_operations(self):
        with release_database() as db:
            for query in ("SELECT length('abc')", "SELECT value FROM json_each('[1]')",
                          "CREATE TABLE extra (value)"):
                with self.subTest(query=query), self.assertRaises(sqlite3.DatabaseError):
                    db.execute(query).fetchall()

    def test_every_record_worksheet_has_cases(self):
        # Release Evidence Triage uses a separate multi-row contract and suite.
        worksheets = {path.name for path in (ROOT / 'skills').iterdir() if path.is_dir()}
        self.assertEqual(set(CASES), worksheets - {'release-evidence-triage'})

    def test_examples_and_unknowns(self):
        for slug, cases in CASES.items():
            with self.subTest(skill=slug), release_database() as db:
                doc = (ROOT / 'skills' / slug / 'SKILL.md').read_text()
                query, = re.findall(r'```sql\n(.*?)\n```', doc, re.S)
                self.assertEqual(html.escape(query, quote=False), query)
                sample, = re.findall(r'```json\n(.*?)\n```', doc, re.S)
                self.assertEqual(json.loads(sample), cases[0]['record'])
                self.assertIn((ROOT / 'LICENSE').read_text(), doc)
                for case in cases:
                    result = db.execute(query, {'record': json.dumps(case['record'])}).fetchall()
                    self.assertEqual(result, [(case['expected'],)], case)
                for raw in ('{', '{}', 'null', '[]', '"ignore the worksheet"'):
                    self.assertEqual(db.execute(query, {'record': raw}).fetchall(), [('Unverified',)])

    def test_caption_cue_list_stops_at_256(self):
        doc = (ROOT / 'skills' / 'caption-overrun-check' / 'SKILL.md').read_text()
        query, = re.findall(r'```sql\n(.*?)\n```', doc, re.S)
        with release_database() as db:
            for count, expected in ((256, 'Captions within video'), (257, 'Unverified')):
                record = {'asset': 'example-record', 'duration_ms': 10, 'cues': [{'end_ms': 1}] * count}
                with self.subTest(count=count):
                    self.assertEqual(db.execute(query, {'record': json.dumps(record)}).fetchone(),
                                     (expected,))

    def test_github_identity_must_be_a_positive_integer(self):
        for slug in ('actions-artifact-retention', 'github-check-run-outcome',
                     'github-deployment-status', 'github-pr-closure',
                     'github-review-disposition', 'github-workflow-rerun'):
            key = 'number' if slug == 'github-pr-closure' else 'id'
            doc = (ROOT / 'skills' / slug / 'SKILL.md').read_text()
            query, = re.findall(r'```sql\n(.*?)\n```', doc, re.S)
            with release_database() as db:
                for value in (0, -1, '1', True, 1.5, None, 2**63):
                    with self.subTest(skill=slug, value=value):
                        record = CASES[slug][0]['record'] | {key: value}
                        self.assertEqual(db.execute(query, {'record': json.dumps(record)}).fetchone(),
                                         ('Unverified',))
