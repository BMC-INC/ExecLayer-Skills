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
