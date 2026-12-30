"""Build geo/countries.json, a compact country lookup, and geo/points.json, one label point per country, from
Natural Earth admin 0 (public domain).

    python tools/build_countries.py path/to/ne_50m_admin_0_countries.geojson

Keeps the ISO 3166-1 alpha-2 code (ISO_A2_EH where ISO_A2 is -99, as for France and Norway, or not a two-letter
code), the full country name, and each polygon ring thinned to points at least TOL degrees apart and rounded to 0.01
degree (about 1 km). Good enough to tag an item with its countries; not for drawing borders. The label point is
Natural Earth's LABEL_Y/LABEL_X, placed inside the country, so every program puts a country-level item in the same
place.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "geo" / "countries.json"
POINTS = ROOT / "geo" / "points.json"
TOL = 0.05
ISO2 = re.compile(r"^[A-Z]{2}$")             # the feed contract's country check (XK for Kosovo passes)

# Natural Earth codes that are not ISO 3166-1 alpha-2. Its ISO_A2 for Taiwan is "CN-TW", which the feed contract rejects.
CODES = {"CN-TW": "TW"}

# Natural Earth's NAME is a short map label ("S. Sudan", "Dem. Rep. Congo"). Items and titles use the full name.
# "Congo" becomes "Republic of the Congo" so it cannot be read as the Democratic Republic of the Congo.
NAMES = {
    "AG": "Antigua and Barbuda", "AU": "Australia", "BA": "Bosnia and Herzegovina", "BL": "Saint Barthélemy",
    "CD": "Democratic Republic of the Congo", "CF": "Central African Republic", "CG": "Republic of the Congo",
    "CK": "Cook Islands", "DO": "Dominican Republic", "EH": "Western Sahara", "FK": "Falkland Islands",
    "FO": "Faroe Islands", "GQ": "Equatorial Guinea", "GS": "South Georgia and the South Sandwich Islands",
    "HM": "Heard Island and McDonald Islands", "IO": "British Indian Ocean Territory", "KN": "Saint Kitts and Nevis",
    "KY": "Cayman Islands", "MF": "Saint Martin", "MH": "Marshall Islands", "MP": "Northern Mariana Islands",
    "PF": "French Polynesia", "PM": "Saint Pierre and Miquelon", "PN": "Pitcairn Islands", "SB": "Solomon Islands",
    "SS": "South Sudan", "SZ": "Eswatini", "TC": "Turks and Caicos Islands",
    "TF": "French Southern and Antarctic Lands", "TW": "Taiwan", "VC": "Saint Vincent and the Grenadines",
    "VG": "British Virgin Islands", "VI": "US Virgin Islands", "WF": "Wallis and Futuna",
}

# Places Natural Earth files under another country's code. The entry keeps that country's name, so geo.name("AU") is
# "Australia" whichever entry comes first, and names the place in "part".
PARTS = {"Indian Ocean Ter.": "Australian Indian Ocean Territories", "Ashmore and Cartier Is.": "Ashmore and Cartier Islands"}

# Worldview: ISO 3166-1, not Natural Earth's de facto lines. Natural Earth's default layer draws Crimea in Russia, the
# Golan Heights in Israel and Western Sahara inside Morocco, and leaves Somaliland and Northern Cyprus without a code.
# ISO 3166-1 lists Crimea under UA, the Golan Heights under SY, Western Sahara as EH, Somaliland under SO and
# Northern Cyprus under CY, so the builder moves those areas to those codes. Each moved area keeps its own name in
# "part".
# Features with no ISO code that ISO 3166-1 counts as part of a country: NAME -> (code, part name).
UNRECOGNIZED = {"Somaliland": ("SO", "Somaliland"), "N. Cyprus": ("CY", "Northern Cyprus")}
# Areas cut out of one country's polygons: (from code, to code or None to drop it, [west, south, east, north], part
# name). Natural Earth's own W. Sahara feature is only the area east of the berm; the rest is inside Morocco's polygon.
MOVES = [
    ("RU", "UA", [32.4, 44.3, 36.6, 46.3], "Crimea"),
    ("IL", "SY", [35.645, 32.68, 36.0, 33.45], "Golan Heights"),
    ("MA", "EH", [-18.0, 20.0, -8.0, 27.667], "Western Sahara"),
]


# Outlines set by hand, unrounded, in place of Natural Earth's. Vatican City is about 1 km across: its 1:50m ring, rounded
# to 0.01 degree, lies west of the city and misses its own label point. This is an approximate box around the city.
OUTLINES = {"VA": [[[12.445, 41.9], [12.459, 41.9], [12.459, 41.908], [12.445, 41.908], [12.445, 41.9]]]}


def code(pr) -> str | None:
    """ISO 3166-1 alpha-2 code for a Natural Earth feature, or None (Somaliland, Northern Cyprus and the like)."""
    for key in ("ISO_A2", "ISO_A2_EH"):
        v = CODES.get(pr.get(key), pr.get(key))
        if isinstance(v, str) and ISO2.match(v):
            return v
    return None


def entry(cc: str, ne_name: str) -> dict:
    """The code, full name and (for a place filed under another country's code) the place's name."""
    out = {"cc": cc, "name": NAMES.get(cc) or ne_name}
    if ne_name in PARTS:
        out["part"] = PARTS[ne_name]
    return out


def thin(ring):
    out = []
    for x, y in ring:
        p = [round(x, 2), round(y, 2)]
        if not out or abs(p[0] - out[-1][0]) >= TOL or abs(p[1] - out[-1][1]) >= TOL:
            out.append(p)
    if out[0] != out[-1]:
        out.append(out[0])
    if len(out) < 4:                        # small places (Gaza, islands) keep every rounded point instead of vanishing
        out = [[round(x, 2), round(y, 2)] for x, y in ring]
    return out if len(out) >= 4 else None


def _clip(ring, axis: int, value: float, keep_above: bool):
    """Sutherland-Hodgman: the part of a closed ring on one side of the line x (axis 0) or y (axis 1) = value."""
    def inside(p):
        return p[axis] >= value if keep_above else p[axis] <= value
    pts = ring[:-1] if ring and ring[0] == ring[-1] else ring
    out = []
    for i, cur in enumerate(pts):
        prev = pts[i - 1]
        if inside(cur):
            if not inside(prev):
                out.append(_cross(prev, cur, axis, value))
            out.append(cur)
        elif inside(prev):
            out.append(_cross(prev, cur, axis, value))
    return out + [out[0]] if out else []


def _cross(a, b, axis, value):
    t = (value - a[axis]) / (b[axis] - a[axis])
    p = [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])]
    p[axis] = value
    return p


def _clip_box(ring, cuts):
    """Clip a ring by a list of (axis, value, keep_above) half-planes."""
    for axis, value, above in cuts:
        if len(ring) < 4:
            return []
        ring = _clip(ring, axis, value, above)
    return ring if len(ring) >= 4 else []


def split(ring, box):
    """(inside, [outside pieces]) of a closed ring against a [west, south, east, north] box. The outside is cut into
    four regions that do not overlap (west of the box, south, north, east), each convex, so each clip is exact."""
    w, s, e, n = box
    inside = _clip_box(ring, [(0, w, True), (0, e, False), (1, s, True), (1, n, False)])
    outside = [_clip_box(ring, cuts) for cuts in (
        [(0, w, False)],
        [(0, w, True), (1, s, False)],
        [(0, w, True), (1, n, True)],
        [(0, e, True), (1, s, True), (1, n, False)])]
    return inside, [o for o in outside if o]


def _area(ring) -> float:
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:]))) / 2


def _round_ring(ring):
    out = [[round(x, 2), round(y, 2)] for x, y in ring]
    dedup = [p for i, p in enumerate(out) if i == 0 or p != out[i - 1]]
    if dedup[0] != dedup[-1]:
        dedup.append(dedup[0])
    return dedup if len(dedup) >= 4 else None


def move(cc: str, rings: list) -> tuple[list, list]:
    """(rings kept under cc, [(to code, part name, rings)]) after the MOVES for cc."""
    moved = []
    for frm, to, box, part in MOVES:
        if frm != cc:
            continue
        keep, out = [], []
        for r in rings:
            xs, ys = [p[0] for p in r], [p[1] for p in r]
            if min(xs) >= box[0] and max(xs) <= box[2] and min(ys) >= box[1] and max(ys) <= box[3]:
                out.append(r)                      # a whole part inside the box (Crimea is its own polygon)
            elif max(xs) < box[0] or min(xs) > box[2] or max(ys) < box[1] or min(ys) > box[3]:
                keep.append(r)
            else:
                ins, outs = split(r, box)
                if _area(ins) < 1e-6:              # only the ring's bounding box meets the box (Russia's mainland):
                    keep.append(r)                 # keep it whole, because the cut would draw the box's lines across it
                else:
                    out.append(ins)
                    keep += outs
        rings = [x for x in (_round_ring(r) for r in keep) if x]
        out = [x for x in (_round_ring(r) for r in out) if x]
        if to and out:
            moved.append((to, part, out))
    return rings, moved


def _bbox(rings):
    xs = [p[0] for r in rings for p in r]
    ys = [p[1] for r in rings for p in r]
    return [min(xs), min(ys), max(xs), max(ys)]


def source(src_name: str) -> str:
    return (f"Natural Earth admin 0 countries ({src_name}), public domain; rings thinned to {TOL} deg and rounded to "
            "0.01 deg, codes made ISO 3166-1 alpha-2 (Taiwan TW), areas moved to the ISO 3166-1 worldview (Crimea UA, Golan Heights SY, "
            "Western Sahara EH, Somaliland SO, Northern Cyprus CY) and short names made full by tools/build_countries.py; "
            "Vatican City is a hand-set approximate box")


def main() -> int:
    src = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    countries, points, moved_all = [], {}, []
    for f in src["features"]:
        pr = f["properties"]
        cc = code(pr)
        part = None
        if not cc and pr.get("NAME") in UNRECOGNIZED:
            cc, part = UNRECOGNIZED[pr["NAME"]]
        if not cc:
            continue
        if pr.get("LABEL_Y") is not None and cc not in points and not part:
            points[cc] = [round(pr["LABEL_Y"], 3), round(pr["LABEL_X"], 3)]
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        rings = []
        for poly in polys:
            outer = thin(poly[0])           # holes are rare at this scale and ignored
            if outer:
                rings.append(outer)
        rings = OUTLINES.get(cc, rings)
        rings, moved = move(cc, rings)
        moved_all += moved
        if rings:
            e = {"cc": cc, "name": cc, "part": part} if part else entry(cc, pr.get("NAME"))
            countries.append({**e, "bbox": _bbox(rings), "rings": rings})
    names = {c["cc"]: c["name"] for c in countries if "part" not in c}
    for to, part, rings in moved_all:
        countries.append({"cc": to, "name": to, "part": part, "bbox": _bbox(rings), "rings": rings})
    for c in countries:
        if c["name"] == c["cc"]:
            c["name"] = names.get(c["cc"], c["cc"])
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps({
        "source": source(Path(sys.argv[1]).name),
        "countries": countries}, separators=(",", ":")), encoding="utf-8")
    POINTS.write_text(json.dumps({
        "source": "Natural Earth admin 0 LABEL_Y/LABEL_X (public domain), by tools/build_countries.py",
        "order": "[lat, lon]",
        "points": dict(sorted(points.items()))}, indent=0, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUT}: {len(countries)} countries, {OUT.stat().st_size // 1024} KB; {POINTS}: {len(points)} points")
    return 0


if __name__ == "__main__":
    sys.exit(main())
