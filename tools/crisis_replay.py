"""Rebuild the results of docs/crisis-leadup-replay.md from the readings in docs/crisis-leadup/.

    python tools/crisis_replay.py          # print the note's results tables
    python tools/crisis_replay.py --check  # exit 1 when a table in the note differs from the rebuilt one
    python tools/crisis_replay.py --chart  # write docs/crisis-leadup/crises-and-controls.svg

Each reading is worked out again from the statistics of its window, so the `reading` column in the files is checked
and never taken on trust. docs/crisis-leadup/README.md explains the files and the rules.
"""

import csv
import html
import math
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTE = ROOT / "docs" / "crisis-leadup-replay.md"
DATA = ROOT / "docs" / "crisis-leadup"
CHART = DATA / "crises-and-controls.svg"

# scale: first and last day read, then first and last day of the comparison period, as days before the event
SCALES = {"days": (10, 4, 24, 11), "weeks": (38, 11, 122, 39), "months": (128, 39, 493, 129)}
# indicator: its name in the note's table, its file, the direction expected before a crisis
INDICATORS = {
    "wikipedia-views": ("Wikipedia views of the country article", "wikipedia.csv", "up"),
    "protest-share": ("Protest events, share of the country's events", "gdelt.csv", "up"),
    "news-share": ("Country's share of world news articles", "gdelt.csv", "up"),
    "violent-share": ("Violent events, share of the country's events", "gdelt.csv", "up"),
    "news-tone": ("News tone (expected to fall)", "gdelt.csv", "down"),
    "heat-detections": ("Satellite heat detections", "heat-detections.csv", "up"),
    "uk-advice-updates": ("UK travel advice updates", "uk-travel-advice.csv", "up"),
    "us-advisory-level": ("US travel advisory level", "us-travel-advisories.csv", "up"),
}
NOT_PUBLISHED = {
    "Internet interference tests (OONI)": "OONI's licence, CC BY-NC-SA 4.0, asks that adapted data carry the same "
                                          "licence, and this repository carries another one",
    "Routed internet address blocks": "the note did not read this indicator, so it has no readings",
}
COMPARISONS = (len(INDICATORS) + len(NOT_PUBLISHED)) * len(SCALES)
MIN_CRISES = 6      # a comparison with fewer readable crises is not tested
RATE = 0.10         # false discovery rate of the correction
LEVEL_RATIO, COUNT_RATIO, COUNT_P, COUNT_MIN = 1.25, 1.5, 0.10, 4
WIKIPEDIA_FROM = date(2015, 7, 1)   # Wikimedia counted views another way before this day, and no window spans both
ALARMS = [("news-share", "Share of world news up"), ("news-tone", "News tone down"),
          ("violent-share", "Violent events share up"), ("protest-share", "Protest share up"),
          ("wikipedia-views", "Wikipedia views up")]


# ---------- one reading ----------
def enough_days(read_days, base_days, scale):
    """At least five sevenths of the days read and half of the comparison period have data."""
    first, last, base_first, base_last = SCALES[scale]
    return (7 * read_days >= 5 * (first - last + 1) and 2 * base_days >= base_first - base_last + 1 and base_days >= 4)


def level(read, q1, median, q3, by_size=False):
    """How the median of the days read stands against the median and the quartiles of the comparison period.

    The rule multiplies, so any fall from a level below zero meets its first half. `by_size` is a stricter rule that
    asks for a change of a quarter of the level's size, whatever its sign.
    """
    if by_size:
        rose = read - median >= (LEVEL_RATIO - 1) * abs(median)
        fell = median - read >= (LEVEL_RATIO - 1) * abs(median)
    else:
        rose, fell = read >= LEVEL_RATIO * median, read * LEVEL_RATIO <= median
    return "up" if rose and read > q3 else "down" if fell and read < q1 else "steady"


def tail(k, n, p, up):
    """The chance of k or more (up), or k or fewer, of n events when each has chance p.

    The sum starts at k and stops when a term is too small to count, so k has to lie on that side of the mean.
    """
    term = math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
                    + k * math.log(p) + (n - k) * math.log(1 - p))
    total = term
    while term > total * 1e-17 and k != (n if up else 0):
        term *= (n - k) / (k + 1) * p / (1 - p) if up else k / (n - k + 1) * (1 - p) / p
        k += 1 if up else -1
        total += term
    return min(total, 1.0)


def count(read_total, read_days, base_total, base_days):
    """Whether events came at a rate that differs by half or more, and by more than chance would explain."""
    n = read_total + base_total
    if n < COUNT_MIN:
        return "steady"
    read, base, p = read_total / read_days, base_total / base_days, read_days / (read_days + base_days)
    if read >= COUNT_RATIO * base and tail(read_total, n, p, True) <= COUNT_P:
        return "up"
    if read * COUNT_RATIO <= base and tail(read_total, n, p, False) <= COUNT_P:
        return "down"
    return "steady"


def advisory(before, highest, lowest):
    """Whether an advisory level seen in the days read differs from the last one seen before them."""
    return "up" if highest > before else "down" if lowest < before else "steady"


def work_out(row, day0, by_size=False):
    """The reading that a row's own statistics give."""
    scale, read_days, base_days = row["scale"], int(row["read_days"]), int(row["base_days"])
    if not enough_days(read_days, base_days, scale):
        return "not-read"
    if row["indicator"] == "wikipedia-views" and day0 - timedelta(days=SCALES[scale][2]) < WIKIPEDIA_FROM:
        return "not-read"
    if "read_median" in row:
        return level(*(float(row[k]) for k in ("read_median", "base_q1", "base_median", "base_q3")), by_size)
    if "read_total" in row:
        return count(int(row["read_total"]), read_days, int(row["base_total"]), base_days)
    return advisory(*(int(row[k]) for k in ("level_before", "read_highest", "read_lowest")))


# ---------- the published files ----------
def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load(folder=DATA):
    """The windows by (case, window), and the rows of every indicator file."""
    windows = {(w["case"], w["window"]): w for w in read_csv(folder / "windows.csv")}
    files = dict.fromkeys(f for _, f, _ in INDICATORS.values())
    return windows, [row for f in files for row in read_csv(folder / f)]


def problems(windows, rows):
    """Every way the files disagree with themselves, as sentences."""
    out, seen = [], Counter()
    for r in rows:
        key = (r["indicator"], r["scale"], r["case"], r["window"])
        seen[key] += 1
        if (r["case"], r["window"]) not in windows:
            out.append(f"{' '.join(key)}: the window is not in windows.csv")
        else:
            want = work_out(r, date.fromisoformat(windows[r["case"], r["window"]]["day0"]))
            if r["reading"] != want:
                out.append(f"{' '.join(key)}: the file says {r['reading']}, its numbers give {want}")
    for i in INDICATORS:
        for s in SCALES:
            for w in windows:
                if seen[(i, s, *w)] != 1:
                    out.append(f"{i} {s} {' '.join(w)}: {seen[(i, s, *w)]} rows instead of one")
    return out


def readings(windows, rows, by_size=False):
    """{(indicator, scale): {case: {window: reading}}}"""
    out = defaultdict(lambda: defaultdict(dict))
    for r in rows:
        day0 = date.fromisoformat(windows[r["case"], r["window"]]["day0"])
        out[r["indicator"], r["scale"]][r["case"]][r["window"]] = work_out(r, day0, by_size)
    return out


# ---------- the test ----------
def crises(windows):
    """{case: weight}. Two crises in one country count as half each."""
    place = {c: w["country_code"] for (c, kind), w in windows.items() if kind == "case" and w["group"].startswith("crisis")}
    shared = Counter(place.values())
    return {c: Fraction(1, shared[p]) for c, p in place.items()}


def matched_sets(cases, weights, expected):
    """[(weight, crisis moved, [each control moved])] for the crises that can be read, with a readable control."""
    out = []
    for case, weight in weights.items():
        moved = {w: r == expected for w, r in cases[case].items() if r != "not-read"}
        controls = [m for w, m in moved.items() if w != "case"]
        if "case" in moved and controls:
            out.append((weight, moved["case"], controls))
    return out


def gap_test(sets):
    """Weighted shares that moved, and the exact chance of a gap at least this large under random labels.

    Each set holds one crisis and its controls. The label is dealt at random to one member of each set, and the
    chance is counted over every way to deal it, without random draws.
    """
    total = sum(w for w, _, _ in sets)
    crisis = sum(w * c for w, c, _ in sets) / total
    control = sum(w * Fraction(sum(m), len(m)) for w, _, m in sets) / total
    gaps = {Fraction(0): Fraction(1)}
    for weight, moved, others in sets:
        k, size = moved + sum(others), len(others) + 1
        dealt = [(hit, Fraction(n, size)) for hit, n in ((1, k), (0, size - k)) if n]
        new = defaultdict(Fraction)
        for gap, chance in gaps.items():
            for hit, share in dealt:
                new[gap + weight * (hit - Fraction(k - hit, size - 1))] += chance * share
        gaps = new
    p = sum(chance for gap, chance in gaps.items() if gap >= (crisis - control) * total)
    return {"crises": len(sets), "controls": sum(len(m) for _, _, m in sets),
            "crisis_share": crisis, "control_share": control, "p": p}


def passing(ps, comparisons=COMPARISONS, rate=RATE):
    """The keys that pass the Benjamini-Hochberg correction; comparisons without a p count as not passing."""
    order = sorted(ps, key=ps.get)
    last = max((i for i, k in enumerate(order, 1) if ps[k] <= Fraction(str(rate)) * i / comparisons), default=0)
    return set(order[:last])


def results(windows, rows, by_size=False):
    """{(indicator, scale): the gap test and whether it passed}, for the comparisons with enough crises."""
    read, weights = readings(windows, rows, by_size), crises(windows)
    out = {}
    for i, (_, _, expected) in INDICATORS.items():
        for s in SCALES:
            sets = matched_sets(read[i, s], weights, expected)
            if len(sets) >= MIN_CRISES:
                out[i, s] = gap_test(sets)
    passed = passing({k: r["p"] for k, r in out.items()})
    for k, r in out.items():
        r["passed"] = k in passed
    return out


def beside_alarms(windows, rows, scale="days"):
    """[(label, crises that moved, crises read, alarms that moved, alarms read)], as plain counts."""
    read = readings(windows, rows)
    group = {c: w["group"] for (c, kind), w in windows.items() if kind == "case"}
    out = []
    for i, label in ALARMS:
        row = [label]
        for start in ("crisis", "alarm"):
            seen = [r["case"] for c, r in read[i, scale].items() if group[c].startswith(start) and r["case"] != "not-read"]
            row += [seen.count(INDICATORS[i][2]), len(seen)]
        out.append(tuple(row))
    return out


# ---------- the tables ----------
def percent(x):
    return f"{math.floor(x * 100 + Fraction(1, 2))}%"


def chance(p):
    return f"{float(p):.3f}" if p < Fraction(1, 100) else f"{float(p):.2f}"


def result_rows(res):
    """The cells of the results table, one row for each indicator and scale."""
    return [[INDICATORS[i][0], s.capitalize(), str(r["crises"]), percent(r["crisis_share"]), percent(r["control_share"]),
             chance(r["p"]), "yes" if r["passed"] else "no"] for (i, s), r in res.items()]


def alarm_rows(counts):
    return [[label, f"{a} of {b}", f"{c} of {d}"] for label, a, b, c, d in counts]


RESULT_HEAD = ["Indicator", "Scale", "Crises read", "Crises that moved", "Controls that moved", "p", "Passed"]
ALARM_HEAD = ["Indicator", "Crises", "Alarms with no war"]


def markdown(head, body):
    """A Markdown table, with a name in the first column only where it changes, as in the note."""
    names = [None, *(row[0] for row in body)]
    shown = [["" if row[0] == before else row[0], *row[1:]] for row, before in zip(body, names)]
    lines = ["|" + "|".join(f" {c} " if c else " " for c in cells) + "|" for cells in [head, *shown]]
    return "\n".join([lines[0], "|" + "---|" * len(head), *lines[1:]])


def report(windows, rows):
    """What the script prints: the results table, the limits for p, the stricter rule for tone, and the alarms."""
    res, stricter = results(windows, rows), results(windows, rows, by_size=True)
    missing = [[label, "All three", f"not published here: {why}", "", "", "", ""] for label, why in NOT_PUBLISHED.items()]
    first, second = sorted(float(r["p"]) for r in res.values())[:2]
    return "\n\n".join([
        "Crises beside their control periods",
        markdown(RESULT_HEAD, result_rows(res) + missing),
        f"The two smallest p are {first:.4f} and {second:.4f}. Over {COMPARISONS} comparisons they had to be at or below "
        f"{RATE / COMPARISONS:.4f} and {2 * RATE / COMPARISONS:.4f} to pass.",
        "News tone, if it had to change by a quarter of its size (docs/crisis-leadup/README.md)",
        markdown(RESULT_HEAD, result_rows({k: r for k, r in stricter.items() if k[0] == "news-tone"})),
        "Crises beside alarms with no war, days scale",
        markdown(ALARM_HEAD, alarm_rows(beside_alarms(windows, rows)))])


def note_table(text, head):
    """The rows of the note's table under this heading, with the first column filled in. [] when it is not there."""
    out, inside = [], False
    for raw in text.splitlines():
        cells = [c.strip() for c in raw.strip().strip("|").split("|")] if raw.startswith("|") else None
        if cells == head:
            inside = True
        elif inside and cells is None:
            break
        elif inside and set(raw) - set("|-: "):
            out.append([cells[0] or out[-1][0], *cells[1:]])
    return out


def differences(text, windows, rows):
    """Every way the note's two tables differ from the rebuilt ones, as sentences."""
    out = []
    for head, body, width in ((RESULT_HEAD, result_rows(results(windows, rows)), 2),
                              (ALARM_HEAD, alarm_rows(beside_alarms(windows, rows)), 1)):
        note = {tuple(r[:width]): r[width:] for r in note_table(text, head)}
        want = {tuple(r[:width]): r[width:] for r in body}
        if width == 2:
            want.update({(label, "All three"): None for label in NOT_PUBLISHED})
        for key in [*want, *(k for k in note if k not in want)]:
            name = ", ".join(key)
            if key not in note:
                out.append(f"{name}: the note has no such row")
            elif key not in want:
                out.append(f"{name}: the readings do not give this row")
            elif want[key] is not None and note[key] != want[key]:
                out.append(f"{name}: the note says {' | '.join(note[key])}, the readings give {' | '.join(want[key])}")
    return out


# ---------- the chart ----------
WIDTH, LEFT, TOP, ROW, PANEL, GAP, INSET, FULL = 800, 24, 292, 66, 224, 40, 12, 0.5
# The text is large enough to read on a phone, where the drawing shrinks, and smaller where the drawing is wide.
STYLE = """\
  svg { --page: #ffffff; --ink: #191919; --soft: #59636e; --grid: #e1e4e8; --axis: #b9bfc6; --edge: #d1d9e0;
        --crisis: #257de0; --control: #666666 }
  text { font-family: system-ui, -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 22px; fill: var(--soft) }
  .title { font-size: 31px; font-weight: 600; fill: var(--ink) }
  .name { fill: var(--ink); font-weight: 600 }
  .middle { text-anchor: middle }
  .grid { stroke: var(--grid) }
  .zero { stroke: var(--axis); stroke-width: 2 }
  .gap { stroke: var(--axis); stroke-width: 4 }
  .crisis { fill: var(--crisis); stroke: var(--page); stroke-width: 2 }
  .control { fill: var(--page); stroke: var(--control); stroke-width: 3 }
  .page { fill: var(--page); stroke: var(--edge) }
  @media (min-width: 560px) { text { font-size: 16px } .title { font-size: 25px } }
  @media (prefers-color-scheme: dark) {
    svg { --page: #0d1117; --ink: #efefef; --soft: #9da7b3; --grid: #2a3038; --axis: #565f69; --edge: #3d444d;
          --crisis: #338ced; --control: #a8a8a8 }
  }"""


def numbers(values, what):
    """'11 crises', or '10 to 11 crises' when the scales differ."""
    low, high = min(values), max(values)
    return f"{low if low == high else f'{low} to {high}'} {what}"


def chart(res):
    """The chart as SVG text: for each indicator and scale, the share of crises that moved beside that of controls."""
    names = list(dict.fromkeys(i for i, _ in res))
    bottom = TOP + ROW * len(names)
    height = bottom + 230
    said = [f"{INDICATORS[i][0]}, {s}: {percent(r['crisis_share'])} of crises and {percent(r['control_share'])} of controls."
            for (i, s), r in res.items()]
    passed = sum(r["passed"] for r in res.values())
    out = []

    def text(x, y, words, kind="", after=""):
        words, kind = html.escape(words, quote=False), f' class="{kind}"' if kind else ""
        if after:
            words, kind = f'<tspan{kind}>{words}</tspan><tspan dx="14">{after}</tspan>', ""
        out.append(f'<text x="{x}" y="{y}"{kind}>{words}</text>')

    def rule(kind, x1, y1, x2, y2):
        out.append(f'<line class="{kind}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')

    def dot(kind, x, y):
        out.append(f'<circle class="{kind}" cx="{x}" cy="{y}" r="{9 if kind == "control" else 7}"/>')

    out.append(f'<rect class="page" x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="8"/>')
    text(LEFT, 48, "How often each source moved before crises", "title")
    text(LEFT, 86, "and before control periods", "title")
    text(LEFT, 124, "Each crisis has five control periods: the same dates in two earlier")
    text(LEFT, 152, "years and in three other countries. "
         + (f"{passed} of {len(res)} differences passed the test." if passed else "No difference passed the test."))
    dot("crisis", LEFT + 9, 183)
    text(LEFT + 28, 190, "Crises")
    dot("control", LEFT + 135, 183)
    text(LEFT + 154, 190, "Control periods")
    for n, (s, days) in enumerate(SCALES.items()):
        left = LEFT + n * (PANEL + GAP)

        def at(share):
            return round(left + INSET + float(share) / FULL * (PANEL - 2 * INSET), 1)

        text(left + 2, 236, s.capitalize(), "name")
        text(left + 2, 264, f"{days[0]} to {days[1]} days before")
        for r, i in enumerate(names):
            y, crisis, control = TOP + r * ROW + 42, at(res[i, s]["crisis_share"]), at(res[i, s]["control_share"])
            rule("grid", at(0), y, at(FULL), y)
            for tick in (0, FULL / 2, FULL):
                rule("grid" if tick else "zero", at(tick), y - 12, at(tick), y + 12)
            rule("gap", min(crisis, control), y, max(crisis, control), y)
            dot("control", control, y)
            dot("crisis", crisis, y)
        for tick in (0, FULL / 2, FULL):
            text(at(tick), bottom + 22, f"{tick:.0%}", "middle")
    for r, i in enumerate(names):
        size = ", ".join(numbers([res[i, s][k] for s in SCALES], k) for k in ("crises", "controls"))
        text(LEFT + 2, TOP + r * ROW + 18, INDICATORS[i][0], "name", size)
    text(WIDTH // 2, bottom + 52, "Share of periods in which the source moved as expected", "middle")
    for n, words in enumerate((
            "Two crises in one country count as half each. Internet interference",
            "tests and routed address blocks had too few readable crises to show.",
            "Sources: GDELT Project, Wikimedia, NASA FIRMS, UK foreign travel",
            "advice (OGL v3.0), US State Department pages at the Internet Archive.",
            "Data pulled 21 Nov to 7 Dec 2026. Chart: The Intelligence Company.")):
        text(LEFT, bottom + 94 + 28 * n, words)
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" '
        'aria-labelledby="title desc">',
        '  <title id="title">How often each source moved before crises and before control periods</title>',
        f'  <desc id="desc">{html.escape(" ".join(said), quote=False)}</desc>',
        f"  <style>\n{STYLE}\n  </style>", *("  " + x for x in out), "</svg>"]) + "\n"


def main(args):
    unknown = set(args) - {"--check", "--chart"}
    if unknown:
        print(__doc__)
        return 2
    windows, rows = load()
    bad = problems(windows, rows)
    for p in bad:
        print("readings:", p)
    if bad:
        return 1
    if "--chart" in args:
        with open(CHART, "w", encoding="utf-8", newline="\n") as f:
            f.write(chart(results(windows, rows)))
        print(f"wrote {CHART.relative_to(ROOT).as_posix()}")
    if "--check" in args:
        found = differences(NOTE.read_text(encoding="utf-8"), windows, rows)
        for d in found:
            print("note:", d)
        print(f"{len(rows)} readings agree with their numbers. "
              + ("The note's tables differ from them." if found else "The note's two tables agree with them."))
        for label, why in NOT_PUBLISHED.items():
            print(f"not published here: {label} ({why})")
        return 1 if found else 0
    if not args:
        print(report(windows, rows))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
