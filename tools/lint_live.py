"""Lint every program's live feed with this kit, before a lint change reaches the programs.

    python tools/lint_live.py                    # every program in vocab/programs.json that lists a feed
    python tools/lint_live.py vigil orbit        # only these programs

A new lint error fails a program's build on its next sync. This fetches what each program publishes now and
runs this checkout's linter on it, so the kit's author sees which feeds a change would fail. Exit 1 if any
feed has an error or could not be read. It needs the network, so it is not part of CI.
"""

import json
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from tic_doctrine import lint  # noqa: E402


def programs() -> list[dict]:
    listed = json.loads((ROOT / "vocab" / "programs.json").read_text(encoding="utf-8"))["programs"]
    return [p for p in listed if p.get("feed")]


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "tic-doctrine-lint"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8-sig")


def check(name: str, text: str) -> tuple[int, int, int]:
    """(items, errors, warnings) for one feed's text."""
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / f"{name}.geojson"
        path.write_text(text, encoding="utf-8")
        report = lint.lint_files([path])
    found = report["standards"].values()
    return report["items"], sum(s["error"] for s in found), sum(s["warning"] for s in found)


def main(argv) -> int:
    only = set(argv)
    failed = 0
    for p in programs():
        if only and p["id"] not in only:
            continue
        try:
            items, errors, warnings = check(p["id"], fetch(p["feed"]))
        except OSError as e:
            print(f"{p['id']}: not read ({e})")
            failed += 1
            continue
        print(f"{p['id']}: {items} items, {errors} errors, {warnings} warnings")
        failed += bool(errors)
    print("live feeds:", "PASS" if not failed else f"{failed} FAILED")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
