"""The link preview tool: the head block, the sitemap, robots.txt, and that a second run changes nothing."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import link_preview as lp  # noqa: E402

PAGE = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Old name</title>\n'
        '<meta name="description" content="Old words.">\n</head>\n<body></body>\n</html>\n')
PNG = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" + (1200).to_bytes(4, "big") + (630).to_bytes(4, "big")


# Sites without an address on the company's domain.
OTHER_HOSTS = {"fieldcast": "https://metacog-osint.github.io/fieldcast"}


class TestLinkPreview(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        (self.dir / "calls").mkdir()
        (self.dir / "index.html").write_text(PAGE, encoding="utf-8")
        (self.dir / "calls" / "index.html").write_text(PAGE.replace("Old name", "Calls &amp; scores"), encoding="utf-8")
        (self.dir / "method.html").write_text(PAGE.replace("Old name", "Method"), encoding="utf-8")
        (self.dir / "404.html").write_text(PAGE.replace("</head>", '<meta name="robots" content="noindex">\n</head>'), encoding="utf-8")
        (self.dir / lp.CARD).write_bytes(PNG)
        self.site = {**lp.SITES["relief"], "clean_urls": False}

    def test_a_bare_site_fails_the_check_and_passes_after_apply(self):
        self.assertTrue(lp.check(self.site, self.dir))
        self.assertEqual(sorted(lp.apply(self.site, self.dir)), ["", "calls/", "method.html"])
        self.assertEqual(lp.check(self.site, self.dir), [])

    def test_the_home_page_takes_the_listed_words_and_other_pages_keep_theirs(self):
        lp.apply(self.site, self.dir)
        home = (self.dir / "index.html").read_text(encoding="utf-8")
        self.assertIn(f"<title>{self.site['title']}</title>", home)
        calls = (self.dir / "calls" / "index.html").read_text(encoding="utf-8")
        self.assertIn('<meta property="og:title" content="Calls &amp; scores">', calls)
        self.assertIn(f'<link rel="canonical" href="{self.site["url"]}/calls/">', calls)

    def test_a_second_run_changes_nothing(self):
        lp.apply(self.site, self.dir)
        first = {p: p.read_bytes() for p in self.dir.rglob("*") if p.is_file()}
        lp.apply(self.site, self.dir)
        self.assertEqual(first, {p: p.read_bytes() for p in self.dir.rglob("*") if p.is_file()})

    def test_a_noindex_page_is_left_alone_and_out_of_the_sitemap(self):
        before = (self.dir / "404.html").read_bytes()
        lp.apply(self.site, self.dir)
        self.assertEqual(before, (self.dir / "404.html").read_bytes())
        self.assertNotIn("404", (self.dir / "sitemap.xml").read_text(encoding="utf-8"))

    def test_a_404_page_is_left_alone_without_a_robots_tag(self):
        (self.dir / "404.html").write_text(PAGE, encoding="utf-8")
        self.assertNotIn("404.html", lp.apply(self.site, self.dir))
        self.assertNotIn("og:title", (self.dir / "404.html").read_text(encoding="utf-8"))

    def test_a_page_with_no_address_of_its_own_names_none(self):
        site = {**self.site, "no_address": ["method.html"]}
        lp.apply(site, self.dir)
        page = (self.dir / "method.html").read_text(encoding="utf-8")
        self.assertIn('property="og:image"', page)
        self.assertNotIn("canonical", page)
        self.assertNotIn("og:url", page)
        self.assertNotIn("method.html", (self.dir / "sitemap.xml").read_text(encoding="utf-8"))
        self.assertEqual(lp.check(site, self.dir), [])

    def test_a_site_that_builds_its_own_sitemap_gets_none(self):
        site = {**self.site, "own_sitemap": True}
        lp.apply(site, self.dir)
        self.assertFalse((self.dir / "sitemap.xml").exists())
        self.assertEqual(lp.check(site, self.dir), [])

    def test_clean_addresses_drop_the_file_ending(self):
        self.assertEqual(lp.address("method.html", True), "method")
        self.assertEqual(lp.address("method.html", False), "method.html")
        self.assertEqual(lp.address("calls/index.html", True), "calls/")

    def test_every_site_has_words_that_fit_a_search_result(self):
        for key, site in lp.SITES.items():
            self.assertEqual(site["url"], OTHER_HOSTS.get(key, f"https://{key}.theintelligence.company"))
            self.assertLessEqual(len(site["title"]), 60, key)
            self.assertLessEqual(len(site["description"]), 165, key)
            self.assertTrue(site["title"].startswith(site["name"] + ":"), key)


if __name__ == "__main__":
    unittest.main()
