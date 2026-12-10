"""The corrections log is well-formed and append-only, docs/corrections.md is built from it, and the standards page
names every part it lists."""

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_corrections as bc  # noqa: E402

GOOD = {"correction": "tic-correction/1", "id": "C-2026-001", "program": "vis", "kind": "data",
        "published_on": "2026-12-01", "found_on": "2026-12-02", "fixed_on": "2026-12-03",
        "where": "https://github.com/metacog-osint/vis/commit/abc",
        "published": "A forecast zone drawn over the wrong airport.",
        "wrong": "The zone's centre came from a station list with two codes swapped.",
        "fix": "The station list was corrected and the zone redrawn on the next run.", "amends": None}


class Log(unittest.TestCase):
    def setUp(self):
        self.registry, self.entries = bc.load()

    def test_the_log_on_disk_is_well_formed(self):
        self.assertEqual(bc.problems(self.registry, self.entries), [])

    def test_the_page_is_in_step(self):
        self.assertEqual((ROOT / "docs" / "corrections.md").read_text(encoding="utf-8"), bc.render())

    def test_a_good_line_passes_and_renders(self):
        self.assertEqual(bc.problems(self.registry, [GOOD]), [])
        page = bc.render(self.registry, [GOOD])
        self.assertIn("## C-2026-001: Vis, data\n", page)
        self.assertIn("- **The fix.** The station list was corrected", page)

    def test_a_malformed_line_is_caught(self):
        for change in ({"id": "C-26-1"}, {"program": "tempo"}, {"kind": "typo"}, {"found_on": "2 Dec 2026"},
                       {"found_on": "2026-11-30"}, {"where": "http://example.org"}, {"wrong": "bad"},
                       {"amends": "C-2026-000"}, {"correction": "tic-correction/2"}, {"fixed_on": "2027-01-02"}):
            self.assertTrue(bc.problems(self.registry, [{**GOOD, **change}]), change)
        self.assertTrue(bc.problems(self.registry, [dict(reversed(list(GOOD.items())))]), "key order")

    def test_ids_rise_and_never_repeat(self):
        second = {**GOOD, "id": "C-2026-002", "amends": "C-2026-001"}
        self.assertEqual(bc.problems(self.registry, [GOOD, second]), [])
        self.assertTrue(bc.problems(self.registry, [GOOD, GOOD]))
        self.assertTrue(bc.problems(self.registry, [second, GOOD]))

    def test_the_page_is_not_copied_into_programs(self):
        import sync
        for page in ("docs/corrections.md", "docs/standards.md", "docs/oovs-mapping.md"):
            self.assertIn(page, sync.NOT_VENDORED)
        self.assertNotIn("corrections", sync.PARTS)


class Standards(unittest.TestCase):
    def test_every_linked_part_exists(self):
        page = (ROOT / "docs" / "standards.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\(([a-z0-9-]+\.md)\)", page)
        self.assertGreaterEqual(len(links), 9)
        for link in links:
            self.assertTrue((ROOT / "docs" / link).exists(), link)

    def test_the_oovs_mapping_covers_all_ten_requirements(self):
        page = (ROOT / "docs" / "oovs-mapping.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| \*\*(\d\d) [^|]+\| (Met by|Met by, mostly|Partly) \|", page, re.M)
        self.assertEqual([n for n, _ in rows], [f"{i:02d}" for i in range(1, 11)])
        self.assertIn("not an\nOOVS assessment", page)

    def test_the_version_and_the_change_log_agree(self):
        page = (ROOT / "docs" / "standards.md").read_text(encoding="utf-8")
        version = re.search(r"^# Analytic standards \(tic-standards-(\d+\.\d+)\)", page, re.M).group(1)
        rows = re.findall(r"^\| (\d+\.\d+) \| [^|]+ \| ([\d.]+) \|", page, re.M)
        self.assertTrue(rows, "the change log has rows")
        self.assertEqual(rows[-1][0], version, "the last change-log row is the current version")
        from tic_doctrine import __version__
        self.assertLessEqual(tuple(map(int, rows[-1][1].split("."))), tuple(map(int, __version__.split("."))))


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "python"))
    unittest.main()
