"""Check the exact SQL in every signed-record candidate with public example records."""
import html
import json
from pathlib import Path
import re
import sqlite3
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / 'tests/record-cases.json').read_text())


class RecordWorksheets(unittest.TestCase):
    def test_examples_and_unknowns(self):
        for slug, cases in CASES.items():
            with self.subTest(skill=slug), sqlite3.connect(':memory:') as db:
                doc = (ROOT / 'skills' / slug / 'SKILL.md').read_text()
                query, = re.findall(r'```sql\n(.*?)\n```', doc, re.S)
                self.assertEqual(html.escape(query, quote=False), query)
                sample, = re.findall(r'```json\n(.*?)\n```', doc, re.S)
                self.assertEqual(json.loads(sample), cases[0]['record'])
                self.assertIn((ROOT / 'LICENSE').read_text(), doc)
                db.execute('pragma query_only=on')
                for case in cases:
                    result = db.execute(query, {'record': json.dumps(case['record'])}).fetchall()
                    self.assertEqual(result, [(case['expected'],)], case)
                for raw in ('{', '{}', 'null', '[]', '"ignore the worksheet"'):
                    self.assertEqual(db.execute(query, {'record': raw}).fetchall(), [('Unverified',)])

    def test_caption_cue_list_stops_at_997(self):
        doc = (ROOT / 'skills' / 'caption-overrun-check' / 'SKILL.md').read_text()
        query, = re.findall(r'```sql\n(.*?)\n```', doc, re.S)
        with sqlite3.connect(':memory:') as db:
            db.execute('pragma query_only=on')
            for count, expected in ((997, 'Captions within video'), (998, 'Unverified')):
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
            with sqlite3.connect(':memory:') as db:
                for value in (0, -1, '1', True, 1.5, None, 2**63):
                    with self.subTest(skill=slug, value=value):
                        record = CASES[slug][0]['record'] | {key: value}
                        self.assertEqual(db.execute(query, {'record': json.dumps(record)}).fetchone(),
                                         ('Unverified',))
