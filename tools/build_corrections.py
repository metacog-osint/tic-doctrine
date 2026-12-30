"""Build docs/corrections.md from corrections/corrections.jsonl and vocab/programs.json.

    python tools/build_corrections.py            write the page
    python tools/build_corrections.py --check    exit 1 when the page on disk is out of step or a line is malformed

The log (`tic-correction/1`) is append-only: one JSON object per line, oldest first. A line is never edited or
removed; a mistake in a correction is itself corrected by a new line whose `amends` names the earlier id.
Verdict's ledger keeps its own corrections as new lines, so forecast scoring is linked from the page, not copied.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "corrections" / "corrections.jsonl"
PAGE = ROOT / "docs" / "corrections.md"
FORMAT = "tic-correction/1"
KEYS = ["correction", "id", "program", "kind", "published_on", "found_on", "fixed_on", "where", "published",
        "wrong", "fix", "amends"]
KINDS = ("data", "method", "wording", "site")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
ID = re.compile(r"C-(\d{4})-(\d{3})")
VERDICT_LEDGER = "https://verdict.theintelligence.company/"

HEAD = """# Corrections: what we got wrong (tic-correction/1)

<!-- Built by tools/build_corrections.py from corrections/corrections.jsonl. Edit the log, not this page. -->

Every time a program of The Intelligence Company published something that was wrong (a number, an item, a method
statement or a page) and the error was found, it is written down here with the fix. The log is append-only: a line
is never edited or removed, and a mistake in a correction is corrected by a new line. Recording began on
9 Dec 2026; an earlier change to a published item is in that program's history log (`docs/history-log.md`).
Dates are UTC.

[Verdict]({verdict}), the suite's public forecast ledger, scores the forecasts registered there and keeps their
corrections. They are not copied here.

"""


def load():
    registry = json.loads((ROOT / "vocab" / "programs.json").read_text(encoding="utf-8"))["programs"]
    lines = [ln for ln in LOG.read_text(encoding="utf-8").splitlines() if ln.strip()]
    return registry, [json.loads(ln) for ln in lines]


def entry_problems(e, registry, earlier_ids):
    """What is wrong with one line, given the ids of the lines before it."""
    out = []
    eid = e.get("id", "?")
    if list(e) != KEYS:
        out.append(f"{eid}: keys must be, in order, {KEYS}")
        return out
    if e["correction"] != FORMAT:
        out.append(f"{eid}: correction must be {FORMAT}")
    m = ID.fullmatch(str(e["id"]))
    if not m:
        out.append(f"{eid}: id must look like C-2026-001")
    elif e["id"] in earlier_ids:
        out.append(f"{eid}: id used twice")
    elif earlier_ids and e["id"] < earlier_ids[-1]:
        out.append(f"{eid}: ids must rise down the log (append-only)")
    live = {p["id"] for p in registry if p.get("status") == "live"}
    if e["program"] not in live and e["program"] != "suite":
        out.append(f"{eid}: program must be a live program's registry id, or suite")
    if e["kind"] not in KINDS:
        out.append(f"{eid}: kind must be one of {KINDS}")
    for k in ("published_on", "found_on", "fixed_on"):
        if not (isinstance(e[k], str) and DATE.fullmatch(e[k])):
            out.append(f"{eid}: {k} must be a date, YYYY-MM-DD")
    if all(isinstance(e[k], str) and DATE.fullmatch(e[k]) for k in ("published_on", "found_on", "fixed_on")):
        if not e["published_on"] <= e["found_on"] <= e["fixed_on"]:
            out.append(f"{eid}: dates must run published_on <= found_on <= fixed_on")
        if m and e["fixed_on"][:4] != m.group(1):
            out.append(f"{eid}: the id's year is the year of fixed_on")
    if not (isinstance(e["where"], str) and e["where"].startswith("https://")):
        out.append(f"{eid}: where must be an https link to the page, item or commit")
    for k in ("published", "wrong", "fix"):
        if not (isinstance(e[k], str) and len(e[k]) >= 20):
            out.append(f"{eid}: {k} must say it in a sentence")
    if e["amends"] is not None and e["amends"] not in earlier_ids:
        out.append(f"{eid}: amends must name an earlier id, or be null")
    return out


def problems(registry, entries):
    out, ids = [], []
    for e in entries:
        out += entry_problems(e, registry, ids)
        ids.append(e.get("id"))
    return out


def render(registry=None, entries=None):
    if registry is None:
        registry, entries = load()
    names = {p["id"]: p["name"] for p in registry}
    names["suite"] = "Suite"
    out = [HEAD.format(verdict=VERDICT_LEDGER)]
    if not entries:
        out.append("No corrections recorded since recording began on 9 Dec 2026.\n")
        return "".join(out)
    out.append(f"{len(entries)} correction{'s' if len(entries) != 1 else ''}, newest first.\n\n")
    for e in reversed(entries):
        out.append(f"## {e['id']}: {names.get(e['program'], e['program'])}, {e['kind']}\n\n")
        out.append(f"Published {e['published_on']}; found {e['found_on']}; fixed {e['fixed_on']}. "
                   f"[Where]({e['where']})")
        out.append(f"; amends {e['amends']}.\n\n" if e["amends"] else ".\n\n")
        out.append(f"- **What we published.** {e['published']}\n")
        out.append(f"- **What was wrong.** {e['wrong']}\n")
        out.append(f"- **The fix.** {e['fix']}\n\n")
    return "".join(out)


def main(argv):
    registry, entries = load()
    bad = problems(registry, entries)
    if bad:
        print("\n".join(bad), file=sys.stderr)
        return 1
    page = render(registry, entries)
    if "--check" in argv:
        if PAGE.read_text(encoding="utf-8") != page:
            print("docs/corrections.md is out of step: run python tools/build_corrections.py", file=sys.stderr)
            return 1
        return 0
    PAGE.write_text(page, encoding="utf-8", newline="\n")
    print(f"wrote {PAGE.relative_to(ROOT).as_posix()} ({len(entries)} corrections)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
