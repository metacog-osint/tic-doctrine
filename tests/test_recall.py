"""The significance case file is well formed, kept out of program copies, and its recall is counted as stated."""

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import recall  # noqa: E402
import sync  # noqa: E402


class CaseFile(unittest.TestCase):
    def setUp(self):
        self.cases = recall.load()

    def test_the_file_on_disk_is_well_formed(self):
        self.assertEqual(recall.problems(self.cases), [])

    def test_case_one_is_iowa(self):
        self.assertEqual(self.cases[0]["id"], "SIG-2026-001")
        self.assertEqual(self.cases[0]["date"], "2026-11-25")
        self.assertEqual(self.cases[0]["expected_tier"], "significant")

    def test_it_stays_in_the_kit_repo(self):
        self.assertIn("docs/cases.jsonl", sync.NOT_VENDORED)

    def test_a_source_without_a_date_is_refused(self):
        bad = copy.deepcopy(self.cases[0])
        bad["sources"][0].pop("date")
        self.assertTrue(any("source" in p for p in recall.problems([bad])))

    def test_a_routine_expectation_is_refused(self):
        bad = dict(self.cases[0], expected_tier="routine")
        self.assertTrue(any("expected tier" in p for p in recall.problems([bad])))


class Recall(unittest.TestCase):
    def test_counts(self):
        case = {"expected_tier": "significant", "replays": [
            {"on": "2026-11-25", "method": "none", "tier": "routine"},
            {"on": "2026-12-01", "method": "m1", "tier": "routine"},
            {"on": "2026-12-14", "method": "m1", "tier": "notable", "lifted": {"n": 8, "of": 261, "from": "a", "to": "b"}},
            {"on": "2026-12-20", "method": "m2", "tier": "significant"}]}
        out = recall.recall([case])
        self.assertNotIn("none", out)
        self.assertEqual(out["m1"]["at_expected"], 0)
        self.assertEqual(out["m1"]["notable_or_above"], 1)
        self.assertEqual(out["m1"]["lifted"][0]["n"], 8)
        self.assertEqual(out["m2"]["at_expected"], 1)

    def test_the_published_state(self):
        row = recall.recall(recall.load())["tic-significance-0.1"]
        self.assertEqual((row["cases"], row["at_expected"], row["notable_or_above"]), (1, 0, 1))


if __name__ == "__main__":
    unittest.main()
