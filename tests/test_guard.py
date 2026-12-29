"""The guard blocks a term it holds only as a hash, in added lines and in file names."""

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from tic_doctrine import guard  # noqa: E402

# Built in two parts so this file does not itself trip the guard.
CANARY = "tic-guard-" + "canary"


class GuardTest(unittest.TestCase):
    def test_canary_is_in_the_shipped_list(self):
        self.assertIn(guard.digest(CANARY), guard.BLOCKED)

    def test_a_term_allowed_in_one_repository_stays_blocked_elsewhere(self):
        line, allowed = f"see {CANARY} here", {"owner/one": frozenset({guard.digest(CANARY)})}
        with mock.patch.object(guard, "ALLOWED_IN_REPO", allowed):
            self.assertFalse(guard.flagged("notes.md", line, "owner/one"))
            self.assertTrue(guard.flagged("notes.md", line, "owner/two"))
            self.assertTrue(guard.flagged("notes.md", line))

    def test_each_allowed_term_is_a_term_the_guard_blocks(self):
        for repo, terms in guard.ALLOWED_IN_REPO.items():
            self.assertEqual(repo, repo.lower())
            self.assertLessEqual(terms, guard.BLOCKED | guard.BLOCKED_IN_TEXT)

    def test_repository_name_comes_from_actions_or_the_clone(self):
        with mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "Owner/One"}):
            self.assertEqual(guard.repository(), "owner/one")
        for url in ("https://github.com/Owner/One.git", "git@github.com:owner/one.git", "https://github.com/owner/one"):
            done = subprocess.CompletedProcess([], 0, stdout=url + "\n", stderr="")
            with mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": ""}), \
                    mock.patch.object(guard.subprocess, "run", return_value=done):
                self.assertEqual(guard.repository(), "owner/one", url)

    def test_added_line_with_blocked_term_fails(self):
        diff = f"+++ b/notes.md\n@@ -0,0 +7,2 @@\n+a clean line\n+see {CANARY} here\n"
        hits = [(p, n) for p, n, text in guard.added_lines(diff) if guard.blocked(text)]
        self.assertEqual(hits, [("notes.md", 8)])

    def test_removed_line_is_ignored(self):
        diff = f"--- a/notes.md\n+++ b/notes.md\n@@ -3 +3 @@\n-see {CANARY} here\n+clean now\n"
        self.assertFalse([1 for _, _, text in guard.added_lines(diff) if guard.blocked(text)])

    def test_file_name_is_checked(self):
        diff = f"+++ b/docs/{CANARY}.md\n@@ -0,0 +1 @@\n+clean\n"
        hits = [(p, n) for p, n, text in guard.added_lines(diff) if guard.blocked(text)]
        self.assertEqual(hits, [(f"docs/{CANARY}.md", 0)])

    def test_drive_paths_normalise_across_forms(self):
        want = frozenset({guard.digest("q:/canaryfolder")})
        for line in ("q:\\canaryfolder\\x", "Q:/CanaryFolder/x", "q:\\\\canaryfolder", "cd /q/canaryfolder/x"):
            self.assertTrue(guard.blocked(line, want), line)

    def test_wsl_encoded_and_unicode_forms_are_read(self):
        path = frozenset({guard.digest("q:/canaryfolder")})
        for line in ("cd /mnt/q/canaryfolder/x", "file:///q%3A%5Ccanaryfolder"):
            self.assertTrue(guard.blocked(line, path), line)
        word = frozenset({guard.digest("canary-host")})
        self.assertTrue(guard.blocked("see canary‑host", word))

    def test_pieces_of_joined_words_are_read(self):
        one = frozenset({guard.digest("canaryword")})
        for line in ("see canaryword-cafe", "x_canaryword_y", "/srv/CANARYWORD.mil/", "Ｃａｎａｒｙｗｏｒｄ-x"):
            self.assertTrue(guard.blocked(line, one), line)
        two = frozenset({guard.digest("canary word")})
        for line in ("Canary Word", "canary-word-team", "a_canary_word", "canary~word"):
            self.assertTrue(guard.blocked(line, two), line)
        for line in ("canarywords", "notcanaryword-x", "canary, then word"):
            self.assertFalse(guard.blocked(line, one), line)

    def test_three_pieces_in_a_row_are_read(self):
        three = frozenset({guard.digest("canary word here")})
        for line in ("the Canary Word Here", "canary-word-here.md"):
            self.assertTrue(guard.blocked(line, three), line)
        self.assertFalse(guard.blocked("canary word, not here", three))

    def test_the_text_list_leaves_data_files_alone(self):
        with mock.patch.object(guard, "BLOCKED_IN_TEXT", frozenset({guard.digest("canaryplace")})):
            for path in ("README.md", "site/index.html", "commit message", "config/data.json"):
                self.assertTrue(guard.flagged(path, "in Canaryplace"), path)
            for path in ("data/a.json", "site/data/today.json", "x/y.geojson", "site/veterans/veterans-day/app.js"):
                self.assertFalse(guard.flagged(path, "in Canaryplace"), path)
                self.assertTrue(guard.flagged(path, CANARY), path)

    def test_added_line_that_looks_like_a_header_is_read(self):
        diff = ("diff --git a/notes.md b/notes.md\n--- a/notes.md\n+++ b/notes.md\n@@ -0,0 +4,2 @@\n"
                f"+++ {CANARY}\n+clean\n"
                "diff --git a/other.md b/other.md\n--- a/other.md\n+++ b/other.md\n@@ -0,0 +1 @@\n+clean\n")
        got = list(guard.added_lines(diff))
        self.assertIn(("notes.md", 4, f"++ {CANARY}"), got)
        self.assertIn(("notes.md", 5, "clean"), got)
        self.assertIn(("other.md", 0, "other.md"), got)
        self.assertEqual([(p, n) for p, n, text in got if guard.blocked(text)], [("notes.md", 4)])

    def test_clean_text_passes(self):
        self.assertFalse(guard.blocked("https://example.com/a/b and ordinary words, 12:30 UTC"))


class BaseTest(unittest.TestCase):
    """guard --base in a scratch repository: two commits, the second one adds the blocked term."""

    def setUp(self):
        self.old = os.getcwd()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.addCleanup(os.chdir, self.old)
        os.chdir(self.tmp.name)
        self.sh("init", "-q")
        Path("a.md").write_text("clean\n", encoding="utf-8")
        self.first = self.commit("first")

    def sh(self, *args):
        done = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c",
                               "commit.gpgsign=false", *args], capture_output=True, check=True)
        return done.stdout.decode().strip()

    def commit(self, message):
        self.sh("add", "-A")
        self.sh("commit", "-q", "-m", message)
        return self.sh("rev-parse", "HEAD")

    def run_guard(self, base):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = guard.main(["--base", base])
        return code, out.getvalue()

    def test_real_base_is_used(self):
        Path("b.md").write_text(f"see {CANARY}\n", encoding="utf-8")
        self.commit("second")
        code, out = self.run_guard(self.first)
        self.assertEqual(code, 1)
        self.assertIn("b.md:1", out)
        self.assertNotIn("no usable base", out)

    def test_empty_zero_and_unknown_bases_check_the_last_commit(self):
        Path("b.md").write_text(f"see {CANARY}\n", encoding="utf-8")
        self.commit("second")
        for base in ("", "0" * 40, "1234567890" * 4, "--output=x"):
            code, out = self.run_guard(base)
            self.assertEqual(code, 1, base)
            self.assertIn("b.md:1", out)
            self.assertIn("checking the last commit only", out)
        self.assertFalse(Path("x").exists())

    def test_last_commit_only_leaves_older_lines_alone(self):
        Path("b.md").write_text(f"see {CANARY}\n", encoding="utf-8")
        self.commit("second")
        Path("c.md").write_text("clean\n", encoding="utf-8")
        self.commit("third")
        code, out = self.run_guard("")
        self.assertEqual(code, 0, out)

    def test_no_base_and_no_parent_checks_every_file_and_message(self):
        code, out = self.run_guard("")
        self.assertEqual(code, 0, out)
        self.assertIn("checking every file", out)
        self.sh("commit", "-q", "--amend", "-m", f"first, from {CANARY}")
        code, out = self.run_guard("")
        self.assertEqual(code, 1)
        self.assertIn("commit message:1", out)


class Output(unittest.TestCase):
    """--output, with made-up words in place of the held ones."""

    def run_on(self, files, word="Zzyzx", first="Qwerty"):
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in files.items():
                p = Path(tmp) / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text, encoding="utf-8")
            out = io.StringIO()
            with mock.patch.object(guard, "IN_OUTPUT", {guard.digest(word.lower()), guard.digest("a@b.example")}), \
                    mock.patch.object(guard, "CREDITED", {guard.digest(first.lower())}), \
                    contextlib.redirect_stdout(out):
                code = guard.main(["--output", tmp])
        return code, out.getvalue()

    def test_a_held_word_is_found_and_never_printed(self):
        for text in ('{"approved_by": "A Zzyzx"}', "<p>Signed by zzyzx</p>", "a@b.example", "/img/a-zzyzx.webp"):
            code, out = self.run_on({"data/f.json": "{}\n" + text})
            self.assertEqual(code, 1, text)
            self.assertIn("f.json:2", out)
            self.assertNotIn("zzyzx", out.lower())

    def test_a_first_name_counts_only_where_the_text_credits_it(self):
        for text in ("count as No (Qwerty, 20 Nov 2026).", "(chosen by Qwerty, 20 Nov 2026)", '"approved_by": "Qwerty"'):
            self.assertEqual(self.run_on({"a.json": text})[0], 1, text)
        for text in ("Second Qwerty Shoal", "Qwerty Smith spoke", "written by Qwerty", "(Reuters, 20 Nov 2026)"):
            self.assertEqual(self.run_on({"a.json": text})[0], 0, text)

    def test_a_copyright_notice_passes_and_the_rest_of_its_line_is_read(self):
        self.assertEqual(self.run_on({"a.html": "&copy; 2026 A Zzyzx"})[0], 0)
        self.assertEqual(self.run_on({"a.html": "&copy; 2026 A Zzyzx" + " x" * 60 + " Zzyzx"})[0], 1)

    def test_nothing_read_is_not_a_pass(self):
        self.assertEqual(self.run_on({})[0], 2)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(guard.main(["--output", "no/such/folder"]), 2)


if __name__ == "__main__":
    unittest.main()
