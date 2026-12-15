"""The significance case file (docs/cases.jsonl): check it and report recall.

Each line is one event the suite should rank notable or significant (docs/significance.md, section 8). A case holds
its dated sources, the footprints that should have caught it, the tier expected, and one `replays` entry for each
method version replayed against it. The replay itself runs in the program that owns the rules (Cordon for FAA TFRs);
its result is recorded here, with the count of routine footprints the same rules lifted, so the tier is checked both
ways.

    python tools/recall.py          # problems, then recall by method version
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "docs" / "cases.jsonl"
FORMAT = "tic-case/1"
TIERS = ("routine", "notable", "significant")
GROUPS = ("hazard_to_people", "disaster_response", "military_and_test", "security_and_law_enforcement",
          "scheduled_and_routine", "unknown")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID = re.compile(r"^SIG-\d{4}-\d{3}$")
NEEDED = ("id", "date", "place", "lat", "lon", "event", "cause", "cause_group", "expected_tier", "footprints",
          "sources", "replays")


def load(path=CASES):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def problems(cases):
    """Every way the file breaks its own rules, as sentences; empty when it is well formed."""
    out, seen = [], set()
    for n, c in enumerate(cases, 1):
        name = c.get("id") or f"line {n}"
        if c.get("case") != FORMAT:
            out.append(f"{name}: format is not {FORMAT}")
        out += [f"{name}: {k} missing" for k in NEEDED if c.get(k) in (None, "", [])]
        if c.get("id") and not ID.match(c["id"]):
            out.append(f"{name}: id is not SIG-YYYY-NNN")
        if c.get("id") in seen:
            out.append(f"{name}: id used twice")
        seen.add(c.get("id"))
        for k in ("date", "expected_from"):
            if c.get(k) and not DATE.match(c[k]):
                out.append(f"{name}: {k} is not a date")
        if c.get("expected_tier") not in TIERS[1:]:
            out.append(f"{name}: expected tier must be notable or significant")
        if c.get("cause_group") not in GROUPS:
            out.append(f"{name}: unknown cause group {c.get('cause_group')!r}")
        for s in c.get("sources") or []:
            if not (str(s.get("url", "")).startswith("https://") and DATE.match(str(s.get("date", "")))
                    and s.get("publisher")):
                out.append(f"{name}: a source needs an https url, a publisher and a date")
        for f in c.get("footprints") or []:
            if not (f.get("program") and f.get("id")):
                out.append(f"{name}: a footprint needs a program and an id")
        for r in c.get("replays") or []:
            if r.get("tier") not in TIERS or not DATE.match(str(r.get("on", ""))) or not r.get("method"):
                out.append(f"{name}: a replay needs a date, a method and a tier")
            lifted = r.get("lifted")
            if lifted and not (0 <= lifted.get("n", -1) <= lifted.get("of", -1)):
                out.append(f"{name}: lifted must be n of a larger count")
    return out


def recall(cases):
    """{method: {"cases", "at_expected", "notable_or_above", "lifted"}}, from each case's latest replay per method."""
    out = {}
    for c in cases:
        latest = {}
        for r in c["replays"]:
            if r["method"] == "none":
                continue
            if r["method"] not in latest or r["on"] > latest[r["method"]]["on"]:
                latest[r["method"]] = r
        for m, r in latest.items():
            row = out.setdefault(m, {"cases": 0, "at_expected": 0, "notable_or_above": 0, "lifted": []})
            row["cases"] += 1
            row["at_expected"] += TIERS.index(r["tier"]) >= TIERS.index(c["expected_tier"])
            row["notable_or_above"] += r["tier"] != "routine"
            if r.get("lifted"):
                row["lifted"].append(r["lifted"])
    return out


def main():
    cases = load()
    bad = problems(cases)
    for p in bad:
        print("problem:", p)
    for m, row in sorted(recall(cases).items()):
        lifted = "; ".join(f"{x['n']} of {x['of']} routine footprints lifted, {x['from']} to {x['to']}"
                           for x in row["lifted"]) or "lifted count not recorded"
        print(f"{m}: {row['at_expected']} of {row['cases']} cases at their expected tier, "
              f"{row['notable_or_above']} notable or above; {lifted}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
