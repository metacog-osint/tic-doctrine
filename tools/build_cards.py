"""Build docs/method-cards.md from cards/*.json and vocab/programs.json.

    python tools/build_cards.py            write the page
    python tools/build_cards.py --check    exit 1 when the page on disk is out of step

A card (`tic-method-card/1`) holds what only the program's own method page can say: what it measures, which
judgments it makes, its baseline, its known failure modes and what it shows when a source fails. Name, site,
refresh hours and licence come from the registry, so they are written once.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "cards"
PAGE = ROOT / "docs" / "method-cards.md"
FORMAT = "tic-method-card/1"
KEYS = ["card", "program", "read_on", "method_page", "measures", "judgments", "baseline", "failure_modes", "no_data"]

HEAD = """# Method cards: one per program

<!-- Built by tools/build_cards.py from cards/*.json and vocab/programs.json. Edit those, not this page. -->

A method card says, for one program: what it measures, which judgments it makes, the baseline it compares
against, how it is known to fail, what it shows when a source fails, and the licence its content carries. Each
card restates the program's own method page, read on the date the card gives; the method page is the authority
and the card is the short form. Licence and refresh hours come from the suite registry (`vocab/programs.json`).

A card lists failure modes the program has written down. It is not a list of every way a measure can mislead.

"""


def load():
    registry = json.loads((ROOT / "vocab" / "programs.json").read_text(encoding="utf-8"))["programs"]
    cards = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(CARDS.glob("*.json"))}
    return registry, cards


def card_problems(stem, card, registry):
    """Why a card is not well formed, as a list of sentences; empty when it is."""
    out = []
    if list(card) != KEYS:
        return [f"{stem}: keys must be {KEYS}, in that order"]
    row = {p["id"]: p for p in registry}.get(stem)
    if card["card"] != FORMAT or card["program"] != stem:
        out.append(f"{stem}: wrong card format or program id")
    if row is None or row.get("status") != "live":
        out.append(f"{stem}: not a live program in vocab/programs.json")
    if not (isinstance(card["read_on"], str) and len(card["read_on"]) == 10 and card["read_on"][4] == "-"):
        out.append(f"{stem}: read_on must be YYYY-MM-DD")
    page = card["method_page"]
    if page is not None and not (isinstance(page, str) and page.startswith("https://")):
        out.append(f"{stem}: method_page must be an https address or null")
    for key in ("measures", "judgments", "baseline", "no_data"):
        if not (isinstance(card[key], str) and len(card[key].strip()) >= 40):
            out.append(f"{stem}: {key} must be a sentence")
    modes = card["failure_modes"]
    if not (isinstance(modes, list) and len(modes) >= 2 and all(isinstance(m, str) and len(m) >= 30 for m in modes)):
        out.append(f"{stem}: failure_modes needs at least two sentences")
    return out


def render():
    registry, cards = load()
    live = [p for p in registry if p.get("status") == "live"]
    out = [HEAD]
    out.append("| Program | Family | Judgments | Refreshed within |\n|---|---|---|---|\n")
    for p in live:
        card = cards.get(p["id"])
        first = card["judgments"].split(". ")[0].rstrip(".") + "." if card else "No card yet."
        out.append(f"| [{p['name']}](#{p['name'].lower()}) | {p['family']} | {first} | {p['fresh_hours']} h |\n")
    for p in live:
        card = cards.get(p["id"])
        if card is None:
            continue
        out.append(f"\n## {p['name']}\n\n")
        out.append(f"**Measures.** {card['measures']}\n\n")
        out.append(f"**Judgments.** {card['judgments']}\n\n")
        out.append(f"**Baseline.** {card['baseline']}\n\n")
        out.append("**Known failure modes.**\n\n" + "".join(f"- {m}\n" for m in card["failure_modes"]) + "\n")
        out.append(f"**When a source fails.** {card['no_data']}\n\n")
        out.append(f"**Refreshed.** Expected within {p['fresh_hours']} hours; COP marks the feed stale after "
                   f"{p['stale_hours']}.\n\n")
        out.append(f"**Licence and terms.** {p['terms']}\n\n")
        page = f"method page <{card['method_page']}>" if card["method_page"] else "its method page is not public"
        out.append(f"**Where.** Site <{p['site']}>; {page}. Card read on {card['read_on']}.\n")
    return "".join(out)


def main(argv):
    text = render()
    if "--check" in argv:
        if not PAGE.exists() or PAGE.read_text(encoding="utf-8") != text:
            print("docs/method-cards.md is out of step: run python tools/build_cards.py")
            return 1
        print("docs/method-cards.md is in step")
        return 0
    PAGE.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {PAGE.relative_to(ROOT)} ({len(text)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
