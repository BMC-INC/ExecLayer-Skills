from pathlib import Path
import re
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills/release-evidence-triage/SKILL.md"


def decision_table(text):
    rows = re.findall(r"^\| (yes|no) \| (yes|no) \| (\w+) \|$", text, re.M)
    if len(rows) != 4 or len({row[:2] for row in rows}) != 4:
        raise ValueError("Expected a complete and unambiguous decision table")
    return {(a == "yes", b == "yes"): value for a, b, value in rows}


class ReleaseEvidenceTests(unittest.TestCase):
    def test_all_combinations(self):
        table = decision_table(SKILL.read_text())
        self.assertEqual(table, {(False, False): "Unverified", (True, False): "Supported",
                                 (False, True): "Failed", (True, True): "Conflicting"})

    def test_incomplete_rule_is_rejected(self):
        text = SKILL.read_text().replace("| yes | yes | Conflicting |", "")
        with self.assertRaises(ValueError):
            decision_table(text)

    def test_changed_rule_fails_contract(self):
        text = SKILL.read_text().replace("| no | no | Unverified |", "| no | no | Supported |")
        self.assertNotEqual(decision_table(text)[False, False], "Unverified")
