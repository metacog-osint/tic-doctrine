"""Every live program has a well-formed method card, and docs/method-cards.md is built from them."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_cards  # noqa: E402


class Cards(unittest.TestCase):
    def setUp(self):
        self.registry, self.cards = build_cards.load()
        self.live = [p["id"] for p in self.registry if p.get("status") == "live"]

    def test_every_live_program_has_a_card_and_no_other_does(self):
        self.assertEqual(sorted(self.cards), sorted(self.live))

    def test_every_card_is_well_formed(self):
        problems = [m for stem, card in self.cards.items() for m in build_cards.card_problems(stem, card, self.registry)]
        self.assertEqual(problems, [])

    def test_a_malformed_card_is_caught(self):
        good = self.cards["vis"]
        for change in ({"failure_modes": ["only one failure mode, however long it is"]}, {"measures": "short"},
                       {"method_page": "http://example.org/method"}, {"read_on": "9 Dec 2026"}, {"program": "cop"}):
            self.assertTrue(build_cards.card_problems("vis", {**good, **change}, self.registry), change)
        reordered = dict(reversed(list(good.items())))
        self.assertTrue(build_cards.card_problems("vis", reordered, self.registry))
        self.assertTrue(build_cards.card_problems("tempo", {**good, "program": "tempo"}, self.registry),
                        "a planned program has no card")

    def test_the_page_is_in_step(self):
        page = (ROOT / "docs" / "method-cards.md").read_text(encoding="utf-8")
        self.assertEqual(page, build_cards.render())

    def test_the_page_carries_each_program_and_its_registry_terms(self):
        page = build_cards.render()
        for p in self.registry:
            if p.get("status") != "live":
                self.assertNotIn(f"\n## {p['name']}\n", page)
                continue
            self.assertIn(f"\n## {p['name']}\n", page)
            self.assertIn(f"**Licence and terms.** {p['terms']}\n", page)
            self.assertIn(f"[{p['name']}](#{p['name'].lower()})", page)

    def test_method_pages_point_at_the_suite_s_own_repositories_or_the_program_s_site(self):
        sites = {p["id"]: p["site"] for p in self.registry if p.get("status") == "live"}
        for stem, card in self.cards.items():
            if card["method_page"]:
                own = ("https://github.com/metacog-osint/", sites[stem].rstrip("/") + "/")
                self.assertTrue(card["method_page"].startswith(own), stem)

    def test_the_page_is_not_copied_into_programs(self):
        import sync
        self.assertIn("docs/method-cards.md", sync.NOT_VENDORED)
        self.assertNotIn("cards", sync.PARTS)


if __name__ == "__main__":
    unittest.main()
