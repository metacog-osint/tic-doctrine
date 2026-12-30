"""The crisis replay's tables rebuild from the published readings, and its method does what the note says."""

import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from datetime import date
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import crisis_replay as replay  # noqa: E402
import sync  # noqa: E402


class Published(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.windows, cls.rows = replay.load()
        cls.note = replay.NOTE.read_text(encoding="utf-8")
        cls.results = replay.results(cls.windows, cls.rows)

    def test_check_passes(self):
        done = subprocess.run([sys.executable, str(ROOT / "tools" / "crisis_replay.py"), "--check"],
                              capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_a_changed_number_or_a_lost_row_is_found(self):
        row = "| Satellite heat detections | Days | 10 | 35% | 26% | 0.31 | no |\n"
        self.assertIn(row, self.note)
        found = replay.differences(self.note.replace(row, row.replace("35%", "36%")), self.windows, self.rows)
        self.assertEqual(len(found), 1, found)
        lost = "| Share of world news up | 3 of 11 | 2 of 4 |\n"
        self.assertIn(lost, self.note)
        found = replay.differences(self.note.replace(lost, ""), self.windows, self.rows)
        self.assertEqual(found, ["Share of world news up: the note has no such row"])

    def test_a_changed_reading_is_found(self):
        rows = [dict(r) for r in self.rows]
        rows[0]["reading"] = "steady" if rows[0]["reading"] == "up" else "up"
        self.assertEqual(len(replay.problems(self.windows, rows)), 1)
        self.assertTrue(replay.problems(self.windows, self.rows[1:]), "a missing row is a problem")

    def test_the_numbers_in_the_text(self):
        text = " ".join(self.note.split())
        smallest = sorted(float(r["p"]) for r in self.results.values())[:2]
        self.assertIn("were {:.4f} and {:.4f}.".format(*smallest), text)
        tone = replay.results(self.windows, self.rows, by_size=True)["news-tone", "days"]
        self.assertIn(f"{replay.percent(tone['crisis_share'])} of crises and "
                      f"{replay.percent(tone['control_share'])} of controls", text)
        attention = self.results["wikipedia-views", "days"]
        self.assertEqual((attention["controls"], attention["control_share"]), (40, 0))

    def test_what_is_left_out_is_named(self):
        page = (replay.DATA / "README.md").read_text(encoding="utf-8")
        for words in ("OONI's licence", "Routed internet address blocks", "GPS interference"):
            self.assertIn(words, page)
        printed = replay.report(self.windows, self.rows)
        for label, why in replay.NOT_PUBLISHED.items():
            self.assertIn(f"| {label} | All three | not published here: {why} |", printed)

    def test_the_page_names_every_file_and_column(self):
        page = (replay.DATA / "README.md").read_text(encoding="utf-8")
        for f in replay.DATA.iterdir():
            if f.name != "README.md":
                self.assertIn(f"`{f.name}`", page)
            if f.suffix == ".csv":
                for column in replay.read_csv(f)[0]:
                    self.assertIn(f"`{column}`", page, f.name)

    def test_the_chart_is_current(self):
        drawn = replay.CHART.read_text(encoding="utf-8")
        self.assertEqual(drawn, replay.chart(self.results))
        svg = "{http://www.w3.org/2000/svg}"
        root = ET.fromstring(drawn)
        self.assertTrue(root.find(svg + "title").text)
        self.assertTrue(root.find(svg + "desc").text)
        self.assertEqual(len(root.findall(f"{svg}circle[@class='crisis']")), len(self.results) + 1)     # one in the key

    def test_it_stays_in_the_kit_repo(self):
        copied = sync.manifest(ROOT)
        self.assertIn("docs/confidence-rubric.md", copied)
        self.assertEqual([f for f in copied if "crisis" in f], [])


class Method(unittest.TestCase):
    def test_a_level_has_to_change_by_a_quarter_and_leave_the_middle_half(self):
        self.assertEqual(replay.level(13, 9, 10, 11), "up")
        self.assertEqual(replay.level(12, 9, 10, 11), "steady")     # a fifth higher
        self.assertEqual(replay.level(13, 9, 10, 14), "steady")     # inside the middle half
        self.assertEqual(replay.level(8, 9, 10, 11), "down")

    def test_below_zero_any_fall_passes_the_first_half_of_the_rule(self):
        self.assertEqual(replay.level(-4.4, -4.2, -4, -3.8), "down")
        self.assertEqual(replay.level(-4.1, -4.2, -4, -3.8), "steady")
        self.assertEqual(replay.level(-4.4, -4.2, -4, -3.8, by_size=True), "steady")
        self.assertEqual(replay.level(-5.1, -4.2, -4, -3.8, by_size=True), "down")

    def test_a_count_needs_a_rate_and_a_chance(self):
        self.assertEqual(replay.count(8, 7, 4, 14), "up")
        self.assertEqual(replay.count(2, 7, 1, 14), "steady")       # three events in all
        self.assertEqual(replay.count(3, 7, 3, 14), "steady")       # twice the rate, which chance can explain
        self.assertEqual(replay.count(0, 7, 20, 14), "down")
        third = Fraction(1, 3)
        exact = sum(comb(12, k) * third ** k * (1 - third) ** (12 - k) for k in range(8, 13))
        self.assertAlmostEqual(replay.tail(8, 12, 1 / 3, True), float(exact), places=12)

    def test_an_advisory_has_to_change_level(self):
        self.assertEqual([replay.advisory(*x) for x in ((2, 3, 1), (2, 2, 2), (2, 2, 1))], ["up", "steady", "down"])

    def test_a_window_needs_enough_days(self):
        self.assertTrue(replay.enough_days(5, 7, "days"))
        self.assertFalse(replay.enough_days(4, 14, "days"))
        self.assertFalse(replay.enough_days(7, 6, "days"))
        row = {"indicator": "wikipedia-views", "scale": "months", "read_days": "90", "base_days": "365",
               "read_median": "2", "base_q1": "1", "base_median": "1", "base_q3": "1"}
        self.assertEqual(replay.work_out(row, date(2017, 1, 1)), "up")
        self.assertEqual(replay.work_out(row, date(2016, 9, 3)), "not-read")    # the baseline starts before July 2015

    def test_the_chance_counts_every_way_to_deal_the_label(self):
        sets = [(Fraction(1), True, [False] * 5), (Fraction(1, 2), True, [True, False, False]), (Fraction(1), False, [False, True])]
        got = replay.gap_test(sets)

        def gap(chosen):
            """The weighted gap when this member of each set is called the crisis."""
            out = 0
            for (weight, moved, controls), n in zip(sets, chosen):
                members = [moved, *controls]
                others = members[:n] + members[n + 1:]
                out += weight * (members[n] - Fraction(sum(others), len(others)))
            return out

        deals = [gap(c) for c in product(*(range(len(controls) + 1) for _, _, controls in sets))]
        self.assertEqual(got["p"], Fraction(sum(g >= gap((0, 0, 0)) for g in deals), len(deals)))
        self.assertEqual((got["crises"], got["controls"], got["crisis_share"]), (3, 10, Fraction(3, 5)))

    def test_the_correction_steps_up(self):
        ps = {"a": 0.001, "b": 0.012, "c": 0.02, "d": 0.5}
        self.assertEqual(replay.passing(ps, 10, 0.10), {"a", "b", "c"})
        self.assertEqual(replay.passing(ps, 30, 0.10), {"a"})
        self.assertEqual(replay.passing({"a": 0.015, "b": 0.018}, 10, 0.10), {"a", "b"})
        self.assertEqual(replay.passing({"a": 0.5}, 10, 0.10), set())


if __name__ == "__main__":
    unittest.main()
