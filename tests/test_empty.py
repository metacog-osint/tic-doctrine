"""Empty results: the state and sentence from a feed's health record, and the check on built files."""

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from tic_doctrine import empty, history, lint, vocab  # noqa: E402

CASES = json.loads((ROOT / "tests" / "fixtures" / "empty_cases.json").read_text(encoding="utf-8"))["cases"]
AT = "2026-12-30T05:46:00Z"
CAUTION = "An empty list here does not mean that nothing happened."


def lane(state="fresh", last_ok=AT, checked=AT):
    return {"state": state, "checked_at": checked, "last_ok": last_ok}


def feed(*features, **header):
    return {"type": "FeatureCollection", "contract": "tic-feed/2", "features": list(features), **header}


def severities(found):
    return [sev for sev, _ in found]


class Wording(unittest.TestCase):
    def test_every_shared_case(self):               # tests/test_js.mjs runs the same cases on the browser module
        for c in CASES:
            with self.subTest(c["name"]):
                got = empty.result(c["health"], c["lanes"], c["what"], c["now"], c.get("max_age_hours"))
                self.assertEqual(got, c["want"])

    def test_the_cases_cover_every_state(self):
        self.assertEqual({c["want"]["state"] for c in CASES}, set(empty.states()))

    def test_each_sentence_names_what_was_looked_for_and_its_sources(self):
        for sid, s in empty.states().items():
            self.assertIn("{what}", s["sentence"], sid)
            if sid != "not_covered":
                self.assertTrue("{read}" in s["sentence"] or "{not_read}" in s["sentence"], sid)

    def test_only_nothing_found_goes_without_the_caution(self):
        for sid, s in empty.states().items():
            self.assertEqual(s["sentence"].endswith(CAUTION), sid != "nothing_found", sid)

    def test_a_source_counts_as_read_by_the_states_the_history_log_uses(self):
        read = vocab.load("empty_results")["read_states"]
        self.assertEqual(tuple(read), history.READ_STATES)
        self.assertLessEqual(set(read), vocab.enum("health_state"))


class Result(unittest.TestCase):
    def test_the_time_may_be_a_datetime(self):
        a = empty.result({"faa": lane()}, ["faa"], "ground stops", datetime(2026, 12, 30, 7, tzinfo=timezone.utc))
        self.assertEqual(a["state"], "nothing_found")

    def test_one_lane_may_be_given_as_text(self):
        self.assertEqual(empty.result({"faa": lane()}, "faa", "ground stops", AT)["read"], {"faa": AT})

    def test_the_limit_is_on_the_last_check(self):
        old = {"faa": lane(checked="2026-12-28T05:45:59Z", last_ok="2026-12-28T05:45:59Z")}
        self.assertEqual(empty.result(old, ["faa"], "ground stops", AT)["state"], "not_read")
        weekly = {"wikidata": lane("up", last_ok="2026-12-24T17:34:49Z")}
        self.assertEqual(empty.result(weekly, ["wikidata"], "new names", AT)["state"], "nothing_found")

    def test_a_missing_phrase_or_a_bad_time_is_refused(self):
        with self.assertRaises(ValueError):
            empty.result({}, ["faa"], " ", AT)
        with self.assertRaises(ValueError):
            empty.result({}, ["faa"], "ground stops", "this morning")


class JsonFiles(unittest.TestCase):
    def test_an_empty_list_with_no_health_record_fails(self):
        for doc in (feed(), feed(health={}), {"items": []}, []):
            self.assertEqual(severities(empty.check_json(doc)), ["error"], doc)

    def test_an_empty_list_with_a_health_record_passes(self):
        self.assertEqual(empty.check_json(feed(health={"faa": lane()})), [])
        self.assertEqual(empty.check_json(feed(health={"faa": lane("failing", None)})), [], "the file says it did not see")

    def test_a_source_with_no_state_fails_and_is_named(self):
        found = empty.check_json(feed(health={"faa": lane(), "nga": {"checked_at": AT}}))
        self.assertEqual(severities(found), ["error"])
        self.assertIn("nga", found[0][1])
        self.assertNotIn("faa", found[0][1])

    def test_lists_that_are_not_the_items_are_left_alone(self):
        self.assertEqual(empty.check_json({"dropped": [], "changes": [], "count": 0}), [])
        self.assertEqual(empty.check_json(feed({"type": "Feature"})), [], "a feed with items is the linter's business")

    def test_formats_with_no_place_for_a_health_record_are_skipped(self):
        self.assertEqual(empty.check_json({"version": "https://jsonfeed.org/version/1.1", "items": []}), [])
        self.assertEqual(empty.check_json({"type": "FeatureCollection", "format": history.FORMAT, "features": []}), [])

    def test_a_file_may_state_its_own_empty_result(self):
        down, up = {"faa": lane("failing")}, {"faa": lane()}
        for health in (down, up):
            self.assertEqual(empty.check_json({"items": [], "empty_state": empty.result(health, ["faa"], "stops", AT)}), [])
        self.assertIn("error", severities(empty.check_json({"items": [], "empty_state": {"state": "nothing_found"}})))

    def test_nothing_found_beside_a_source_that_was_not_read_fails(self):
        for state in ("stale", "failing", "never"):
            doc = feed(health={"faa": lane(state), "nga": lane()}, empty_state={"state": "nothing_found", "read": {"faa": AT}})
            found = empty.check_json(doc)
            self.assertEqual(severities(found), ["error"], state)
            self.assertIn(f"faa ({state})", found[0][1])

    def test_only_the_named_sources_count(self):
        doc = {"health": {"faa": lane("failing"), "nga": lane()},
               "lists": {"warnings": {"items": [], "empty": {"state": "nothing_found", "read": {"nga": AT}}}}}
        self.assertEqual(empty.check_json(doc), [])
        doc["lists"]["warnings"]["empty"] = {"state": "nothing_found"}
        self.assertEqual(severities(empty.check_json(doc)), ["error"], "with no source named, every source counts")

    def test_partly_read_needs_one_source_that_was_read(self):
        claim = {"state": "partly_read", "read": {"nga": AT}, "not_read": {"faa": None}}
        self.assertEqual(empty.check_json({"health": {"nga": lane(), "faa": lane("failing")}, "x": claim}), [])
        self.assertEqual(severities(empty.check_json({"health": {"nga": lane("stale"), "faa": lane("failing")}, "x": claim})),
                         ["error"])

    def test_the_nearest_health_record_is_used(self):
        inner = {"health": {"faa": lane()}, "empty": {"state": "nothing_found", "read": {"faa": AT}}}
        self.assertEqual(empty.check_json({"health": {"faa": lane("failing")}, "program": inner}), [])

    def test_a_claim_with_nothing_behind_it_is_a_warning(self):
        self.assertEqual(severities(empty.check_json({"x": {"state": "nothing_found"}})), ["warning"])
        self.assertEqual(empty.check_json({"x": {"state": "not_read"}}), [], "saying less is never a fault")


class Pages(unittest.TestCase):
    def found(self, body, opt_in=" data-empty-check"):
        return empty.check_html(f"<html{opt_in}><head><title>None</title></head><body>\n{body}\n</body></html>")[0]

    def test_a_page_that_does_not_opt_in_is_left_alone(self):
        self.assertEqual(self.found('<p class="empty">No stops.</p>', opt_in=""), [])

    def test_an_unknown_state_fails_on_any_page(self):
        found = self.found('<p data-empty-state="quiet">No stops.</p>', opt_in="")
        self.assertEqual(severities(found), ["error"])
        self.assertIn("line 2", found[0][1])

    def test_an_empty_state_without_the_attribute_fails(self):
        self.assertEqual(severities(self.found('<ul><li class="empty small">No stops are in force.</li></ul>')), ["error"])

    def test_the_kits_own_markup_passes(self):
        for c in CASES:
            self.assertEqual(self.found(c["want"]["html"]), [], c["name"])
            self.assertEqual(self.found(f'<div class="empty">{c["want"]["html"]}</div>'), [], c["name"])

    def test_a_state_speaks_for_its_own_element_only(self):
        ok = '<p class="empty" data-empty-state="not_read">There are no current data.</p>'
        self.assertEqual(self.found(f'<section data-empty-state="not_read"><p class="empty">None.</p></section>'), [])
        self.assertEqual(severities(self.found(f'<main>{ok}<p class="empty">No stops.</p></main>')), ["error"])

    def test_text_that_is_not_shown_is_left_alone(self):
        self.assertEqual(self.found('<p class="empty"></p><p class="empty" hidden>None</p>'
                                    '<template><p class="empty">None</p></template><script>"None"</script>'), [])

    def test_a_message_in_a_closed_tab_is_read(self):
        self.assertEqual(severities(self.found('<section hidden><p class="empty">No stops.</p></section>')), ["error"])

    def test_a_bare_none_is_a_warning(self):
        for body in ("<p>None.</p>", "<div><p>Nothing found</p></div>", "<li><em>None recorded</em></li>",
                     '<table><tr><td colspan="4">No results found</td></tr></table>', "<p>None<p>Next"):
            self.assertEqual(severities(self.found(body)), ["warning"], body)

    def test_a_value_or_a_sentence_is_left_alone(self):
        self.assertEqual(self.found("<table><tr><td>Sanctions</td><td>None</td></tr></table><p>None of these is a warning.</p>"
                                    "<p>No data are sold.</p>"), [])


class CommandLine(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def write(self, name, content):
        p = self.dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")
        return p

    def run_on(self, *paths):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = empty.main([str(p) for p in paths])
        return code, out.getvalue()

    def test_a_folder_is_read_in_full(self):
        self.write("data/feed.geojson", feed(health={"faa": lane()}))
        self.write("index.html", "<html data-empty-check><p>None</p></html>")
        code, said = self.run_on(self.dir)
        self.assertEqual(code, 0, "a warning does not fail")
        self.assertIn("1 JSON files and 1 pages read (1 pages opted in): 0 errors, 1 warnings", said)
        self.write("data/other.json", {"items": []})
        self.assertEqual(self.run_on(self.dir)[0], 1)

    def test_a_check_that_saw_nothing_fails(self):
        for path in (self.dir, self.dir / "missing.geojson"):
            code, said = self.run_on(path)
            self.assertEqual(code, 1)
            self.assertIn("nothing was checked", said)

    def test_a_file_that_cannot_be_parsed_fails(self):
        self.assertEqual(self.run_on(self.write("feed.geojson", '{"features": ['))[0], 1)

    def test_the_command_runs_from_tic_py(self):
        done = subprocess.run([sys.executable, str(ROOT / "tic.py"), "empty", str(ROOT / "tests" / "fixtures" / "good-2.1.geojson")],
                              capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stderr), (0, ""))

    def test_a_console_that_cannot_print_the_text_does_not_stop_the_check(self):
        page = self.write("page.html", '<html data-empty-check><p class="empty">\u6e21\u822a\u60c5\u5831</p></html>')
        done = subprocess.run([sys.executable, str(ROOT / "tic.py"), "empty", str(page)], capture_output=True, text=True,
                              env={**os.environ, "PYTHONIOENCODING": "ascii"})
        self.assertEqual((done.returncode, done.stderr), (1, ""))
        self.assertIn("1 errors", done.stdout)

    def test_the_linter_does_not_apply_the_rule(self):
        rep = lint.lint_files([self.write("feed.geojson", feed(
            program="x", generated_at=AT, licence="x", attribution="x"))])
        self.assertEqual(sum(r["error"] for r in rep["standards"].values()), 0, "a program's build must not break on a sync")


if __name__ == "__main__":
    unittest.main()
