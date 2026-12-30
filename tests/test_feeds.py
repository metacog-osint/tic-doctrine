"""Offline tests for the subscribable feeds (python/tic_doctrine/feeds.py). Run as a plain script or with unittest.

The items are the kit's own good fixture (tests/fixtures/good.geojson) with ids, tiers and times varied here."""

import copy
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from tic_doctrine import feeds  # noqa: E402

GOOD = json.loads((ROOT / "tests" / "fixtures" / "good.geojson").read_text(encoding="utf-8"))
SITE = "https://test.theintelligence.company"


def item(iid, tier="routine", at="2026-12-01T00:00:00Z", **props):
    f = copy.deepcopy(GOOD["features"][0])
    p = f["properties"]
    for k in ("probability", "likelihood_term", "confidence", "subject_id", "response_stage"):
        p.pop(k, None)
    p.update({"id": iid, "tier": tier, "program": "testprog", "last_change_at": at}, **props)
    return f


def feed(*items):
    return {"type": "FeatureCollection", "contract": "tic-feed/2", "program": "testprog",
            "generated_at": "2026-12-10T00:00:00Z", "licence": "CC BY 4.0", "features": list(items)}


class Entries(unittest.TestCase):
    def test_entry_id_holds_subject_and_status_so_a_level_move_is_a_new_entry(self):
        a = feeds.entry(item("p:zone:north", tier="routine"), SITE)
        b = feeds.entry(item("p:zone:north", tier="anomaly"), SITE)
        c = feeds.entry(item("p:zone:north", tier="routine", title="Edited title"), SITE)
        self.assertNotEqual(a["id"], b["id"])
        self.assertEqual(a["id"], c["id"])
        self.assertTrue(a["id"].startswith("tag:test.theintelligence.company,2026:p:zone:north/"))

    def test_subject_id_wins_over_a_dated_id(self):
        a = feeds.entry(item("p:x:1:2026-12-01", subject_id="p:x:1"), SITE)
        b = feeds.entry(item("p:x:1:2026-12-02", subject_id="p:x:1"), SITE)
        self.assertEqual(a["id"], b["id"])

    def test_time_falls_back_from_last_change_to_event_start_to_published(self):
        f = item("p:a:1", at=None, event_start="2026-11-30T12:00:00Z")
        f["properties"].pop("last_change_at")
        self.assertEqual(feeds._stamp(feeds.entry(f, SITE)["updated"]), "2026-11-30T12:00:00Z")
        f["properties"].pop("event_start")
        f["properties"]["published_at"] = "2026-11-29T00:00:00Z"
        self.assertEqual(feeds._stamp(feeds.entry(f, SITE)["updated"]), "2026-11-29T00:00:00Z")

    def test_a_judgment_is_quoted_exactly(self):
        e = feeds.entry(item("p:a:1", kind="assessment", probability=0.7, likelihood_term="likely",
                             confidence="moderate"), SITE)
        self.assertIn("Probability 0.7 (likely); confidence moderate.", e["content_html"])

    def test_anomaly_is_explained_as_not_a_warning(self):
        e = feeds.entry(item("p:a:1", tier="anomaly"), SITE)
        self.assertIn("not a warning", e["content_html"])

    def test_an_entry_links_to_the_item_then_its_source_then_the_home_page(self):
        page, notice, home = "https://example.org/chart.png", "https://example.org/notice/7", SITE + "/"
        src = [{"publisher": "A"}, {"publisher": "B", "url": "https://example.org/b"}, {"publisher": "C", "url": page}]
        for want, props in ((page, {"visual": {"type": "image", "url": page}, "link": notice, "sources": src}),
                            (notice, {"visual": None, "link": notice, "sources": src}),
                            ("https://example.org/b", {"visual": None, "sources": src}),
                            (home, {"visual": None, "sources": src[:1]}),
                            (home, {"visual": None, "link": "javascript:alert(1)", "sources": []})):
            f = item("p:a:1")
            for k in ("visual", "link", "sources"):
                f["properties"].pop(k, None)
            f["properties"].update(props)
            e = feeds.entry(f, SITE)
            self.assertEqual(e["url"], want)
            self.assertIn(f'<a href="{want}">', e["content_html"])

    def test_newest_first_and_min_tier(self):
        es = feeds.entries(feed(item("p:a:1", at="2026-12-01T00:00:00Z"),
                                item("p:a:2", tier="anomaly", at="2026-12-03T00:00:00Z")), SITE)
        self.assertEqual([e["key"] for e in es], ["p:a:2", "p:a:1"])
        es = feeds.entries(feed(item("p:a:1"), item("p:a:2", tier="anomaly")), SITE, min_tier="anomaly")
        self.assertEqual([e["key"] for e in es], ["p:a:2"])

    def test_values_by_property_list_and_id_part(self):
        f = item("orbit:relocation:41745:2026-08-31", countries=["RU", "CN"], measures={"zone": "z1"})
        self.assertEqual(feeds.values(f, "id:2"), ["relocation"])
        self.assertEqual(feeds.values(f, "countries"), ["RU", "CN"])
        self.assertEqual(feeds.values(f, "measures.zone"), ["z1"])
        self.assertEqual(feeds.values(f, "id:9"), [])


class Build(unittest.TestCase):
    def test_build_writes_valid_atom_and_json_feed_with_groups_views_and_known_values(self):
        fc = feed(item("p:relocation:1", countries=["RU"]), item("p:launch:2", countries=["US"]),
                  item("p:zone:3", title="Ampersand & <tag>\x01", countries=["US"]))
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "feeds"
            index = feeds.build(fc, out, site=SITE, title="Test", by=[("kind", "id:2"), ("countries", "countries")],
                                views=[("changes", "id:2", ["relocation", "breakup"])], known={"kind": ["breakup"]})
            paths = {f["path"] for f in index["feeds"]}
            for p in ("feeds/feed.xml", "feeds/feed.json", "feeds/changes.xml", "feeds/kind/relocation.xml",
                      "feeds/kind/breakup.xml", "feeds/countries/us.json"):
                self.assertIn(p, paths)
            self.assertEqual(feeds.check_dir(out), [])
            atom = (out / "feed.xml").read_text(encoding="utf-8")
            self.assertIn("Ampersand &amp; &lt;tag&gt;", atom)
            self.assertNotIn("\x01", atom)
            self.assertIn('<link rel="self" type="application/atom+xml" href="https://test.theintelligence.company/feeds/feed.xml"/>', atom)
            n = {f["path"]: f["entries"] for f in index["feeds"]}
            self.assertEqual((n["feeds/changes.xml"], n["feeds/kind/breakup.xml"], n["feeds/countries/us.xml"]), (1, 0, 2))
            jf = json.loads((out / "feed.json").read_text(encoding="utf-8"))
            self.assertEqual(jf["version"], "https://jsonfeed.org/version/1.1")
            self.assertEqual(len(jf["items"]), 3)
            links = feeds.alternate_links(index, SITE)
            self.assertIn('type="application/atom+xml"', links)
            self.assertNotIn("countries/", links)
            self.assertIn("JSON Feed", feeds.subscribe_html(index, SITE))

    def test_an_empty_feed_is_still_a_valid_feed(self):
        with tempfile.TemporaryDirectory() as d:
            feeds.build(feed(), Path(d) / "feeds", site=SITE)
            self.assertEqual(feeds.check_dir(Path(d) / "feeds"), [])

    def test_cli_builds_and_checks(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "feed.geojson"
            src.write_text(json.dumps(feed(item("p:a:1"))), encoding="utf-8")
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = feeds.main([str(src), "--site", SITE, "--out", str(Path(d) / "feeds"), "--by", "kind=id:2"])
                rc2 = feeds.main(["--check", str(Path(d) / "feeds")])
            self.assertEqual((rc, rc2), (0, 0), buf.getvalue())


class Checks(unittest.TestCase):
    def test_check_atom_finds_missing_parts(self):
        bad = feeds.check_atom('<feed xmlns="http://www.w3.org/2005/Atom"><title>t</title>'
                               '<entry><id>a</id><title>x</title><updated>yesterday</updated></entry></feed>')
        text = " ".join(bad)
        for want in ("feed: no id", "feed: no updated", "no link rel=self", "not an RFC 3339 time", "no author"):
            self.assertIn(want, text)
        self.assertTrue(feeds.check_atom("<feed")[0].startswith("not well-formed"))

    def test_check_jsonfeed_finds_repeats_and_missing_content(self):
        bad = feeds.check_jsonfeed({"version": feeds.JSONFEED_VERSION, "title": "t",
                                    "items": [{"id": "a", "content_text": "x"}, {"id": "a"}]})
        self.assertEqual(len(bad), 2)


if __name__ == "__main__":
    unittest.main()
