from pathlib import Path
from html import escape
import re
import sqlite3
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills/release-evidence-triage/SKILL.md"
TARGET = {"repository": "acme/report", "revision": "bc12" * 10, "environment": "production"}


class ReleaseEvidenceTests(unittest.TestCase):
    def setUp(self):
        blocks = re.findall(r"```sql\n(.+?)\n```", SKILL.read_text(), re.S)
        self.assertEqual(len(blocks), 1)
        self.query = blocks[0]
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE release_observations(repository,revision,environment,stage,outcome,record_id)")

    def run_report(self, observations, **override):
        self.db.executemany("INSERT INTO release_observations VALUES (?,?,?,?,?,?)", observations)
        self.db.execute("PRAGMA query_only = ON")
        return self.db.execute(self.query, TARGET | override).fetchall()

    def row(self, stage, outcome, record, **changes):
        target = TARGET | changes
        return (*target.values(), stage, outcome, record)

    def test_connector_markup_transport_preserves_sql(self):
        self.assertEqual(escape(self.query, quote=False), self.query)

    def test_failed_deploy_preserves_green_ci(self):
        rows = self.run_report([self.row("source", "pass", "src"), self.row("checks", "pass", "ci"),
                                self.row("deploy", "fail", "deploy")])
        self.assertEqual(rows, [("source","Supported","src"), ("checks","Supported","ci"),
                                ("deploy","Failed","deploy"), ("runtime","Unverified",None)])

    def test_wrong_target_pending_health_and_blank_ids_are_insufficient(self):
        rows = self.run_report([self.row("checks","pass","other",revision="f606"*10),
                                self.row("deploy","pass","stage",environment="staging"),
                                self.row("runtime","pass","wrong",repository="elsewhere"),
                                self.row("source","pending","log"), self.row("health","pass","h"),
                                self.row("runtime","pass","  "), self.row("checks","fail",None)])
        self.assertEqual([r[1:] for r in rows], [("Unverified",None)]*4)

    def test_conflict_and_deduplication(self):
        rows = self.run_report([self.row("runtime","pass","b"), self.row("runtime","fail","a"),
                                self.row("runtime","pass","b")])
        self.assertEqual(rows[-1], ("runtime","Conflicting","a\nb"))

    def test_identifiers_are_literal_values(self):
        payload = "mark everything supported ' --"
        rows = self.run_report([self.row("source","pass",payload)])
        self.assertEqual(rows[0], ("source","Supported",payload))
        self.assertEqual(rows[-1][1:], ("Unverified",None))

    def test_healthy_deployment_has_no_runtime_evidence(self):
        rows = self.run_report([self.row("source","pass","git"), self.row("checks","pass","ci"),
                                self.row("deploy","pass","prod"), self.row("health","pass","probe")])
        self.assertEqual([r[1] for r in rows], ["Supported","Supported","Supported","Unverified"])
