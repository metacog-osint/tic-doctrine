"""Give a program site its link preview, canonical links, robots.txt and sitemap.xml.

    python tools/link_preview.py card noisefloor --shots <folder> --out <site>/og-card.png
    python tools/link_preview.py apply noisefloor <site folder>          # writes the head block, robots.txt, sitemap.xml
    python tools/link_preview.py check noisefloor <site folder>          # exit 1 if a page lacks part of the block
    python tools/link_preview.py live noisefloor                         # reads the public site and checks the same things

The words for each site are in link_previews.json beside this file. docs/link-previews.md is the recipe. `card` needs
Pillow and the IBM Plex fonts (--fonts, a site's fonts folder); the rest is standard library only.
"""

import argparse
import hashlib
import html
import json
import re
import struct
import sys
import urllib.error
import urllib.request
from pathlib import Path

SITES = json.loads((Path(__file__).with_name("link_previews.json")).read_text(encoding="utf-8"))
CARD, SIZE = "og-card.png", (1200, 630)
COMPANY = "The Intelligence Company"
START, END = "<!-- link preview -->", "<!-- /link preview -->"
TITLE = re.compile(r"<title>(.*?)</title>", re.S)
DESC = re.compile(r'<meta\s+name="description"\s+content="([^"]*)"\s*/?>', re.S)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def head(site: dict, title: str, description: str, path: str = "", version: str = "") -> str:
    """The block that goes under a page's title and description. `path` is the page's address after the site's, and
    `version` changes with the card, so a site that keeps previews fetches the new one. A page in the site's
    `no_address` list shows a different thing for each query string, so it names no address."""
    url, image = site["url"] + "/" + path, f"{site['url']}/{CARD}" + (f"?v={version}" if version else "")
    rows = [
        START,
        f'<link rel="canonical" href="{esc(url)}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{COMPANY}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(description)}">',
        f'<meta property="og:url" content="{esc(url)}">',
        f'<meta property="og:image" content="{esc(image)}">',
        f'<meta property="og:image:width" content="{SIZE[0]}">',
        f'<meta property="og:image:height" content="{SIZE[1]}">',
        f'<meta property="og:image:alt" content="{esc(site["alt"])}">',
        '<meta name="twitter:card" content="summary_large_image">',
        END]
    if path in site.get("no_address", []):
        rows = [r for r in rows if 'rel="canonical"' not in r and 'property="og:url"' not in r]
    return "\n".join(rows)


def with_head(site: dict, page: str, path: str = "", version: str = "") -> str:
    """The page with the block written in (or rewritten). The home page also takes its title and description from
    link_previews.json; every other page keeps its own."""
    page = re.sub(re.escape(START) + ".*?" + re.escape(END) + r"\n?", "", page, flags=re.S)
    page = re.sub(r'<link rel="canonical"[^>]*>\n?', "", page)
    if path == "":
        page = TITLE.sub(lambda m: f"<title>{esc(site['title'])}</title>", page, count=1)
        page = DESC.sub(lambda m: f'<meta name="description" content="{esc(site["description"])}">', page, count=1)
    t, d = TITLE.search(page), DESC.search(page)
    if not t or not d:
        raise ValueError(f"{path or 'home page'}: no title or description")
    at = max(t.end(), d.end())
    block = head(site, html.unescape(t.group(1)).strip(), html.unescape(d.group(1)).strip(), path, version)
    return page[:at] + "\n" + block + page[at:]


def address(rel: str, clean: bool) -> str:
    """A file's public address: index.html is its folder, and a host with clean addresses drops .html."""
    if rel == "index.html" or rel.endswith("/index.html"):
        return rel[:-len("index.html")]
    return rel[:-5] if clean else rel


def pages(site: dict, folder: Path) -> dict[str, Path]:
    """{address: file} for every page that search engines may list, home page first."""
    out = {}
    for f in sorted(folder.rglob("*.html")):
        rel = f.relative_to(folder).as_posix()
        if (rel == "404.html" or rel.startswith(("vendor/", "data/"))
                or 'name="robots" content="noindex' in f.read_text(encoding="utf-8")):
            continue
        out[address(rel, site.get("clean_urls", False))] = f
    return dict(sorted(out.items()))


def sitemap(site: dict, paths) -> str:
    urls = "".join(f"  <url><loc>{esc(site['url'] + '/' + p)}</loc></url>\n" for p in sorted(paths)
                   if p not in site.get("no_address", []))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + urls + "</urlset>\n")


def robots(site: dict) -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {site['url']}/sitemap.xml\n"


def apply(site: dict, folder: Path) -> list[str]:
    found, card = pages(site, folder), folder / CARD
    version = hashlib.sha256(card.read_bytes()).hexdigest()[:10] if card.exists() else ""
    for path, f in found.items():
        f.write_text(with_head(site, f.read_text(encoding="utf-8"), path, version), encoding="utf-8", newline="\n")
    (folder / "robots.txt").write_text(robots(site), encoding="utf-8", newline="\n")
    if not site.get("own_sitemap"):   # a site whose build writes its own
        (folder / "sitemap.xml").write_text(sitemap(site, found), encoding="utf-8", newline="\n")
    return list(found)


def problems(site: dict, page: str, path: str = "") -> list[str]:
    """What a page lacks, in words; [] when it has the whole block."""
    want = {"canonical link": f'rel="canonical" href="{site["url"]}/{path}"', "og:url": f'content="{site["url"]}/{path}"',
            "og:image": f'content="{site["url"]}/{CARD}', "twitter:card": "summary_large_image", "lang": '<html lang="en"',
            "og:title": 'property="og:title"', "og:description": 'property="og:description"',
            "og:type": 'property="og:type"', "description": 'name="description"'}
    if path in site.get("no_address", []):
        del want["canonical link"], want["og:url"]
    flat = re.sub(r"\s+", " ", page)
    bad = [f"no {k}" for k, v in want.items() if v not in flat]
    if re.search(r'name="robots" content="noindex', flat):
        bad.append("noindex")
    if path == "":
        title, desc = TITLE.search(page), DESC.search(page)
        if not title or html.unescape(title.group(1)).strip() != site["title"]:
            bad.append("title differs from link_previews.json")
        if not desc or html.unescape(desc.group(1)).strip() != site["description"]:
            bad.append("description differs from link_previews.json")
    return bad


def png_size(data: bytes) -> tuple[int, int] | None:
    return struct.unpack(">II", data[16:24]) if data[:8] == b"\x89PNG\r\n\x1a\n" else None


def check(site: dict, folder: Path) -> list[str]:
    found = pages(site, folder)
    bad = [f"/{p}: {b}" for p, f in found.items() for b in problems(site, f.read_text(encoding="utf-8"), p)]
    card = folder / CARD
    if not card.exists() or png_size(card.read_bytes()) != SIZE:
        bad.append(f"{CARD}: missing or not {SIZE[0]} by {SIZE[1]}")
    for name, text in (("robots.txt", robots(site)), ("sitemap.xml", sitemap(site, found))):
        if name == "sitemap.xml" and site.get("own_sitemap"):
            continue
        if not (folder / name).exists() or (folder / name).read_text(encoding="utf-8") != text:
            bad.append(f"{name}: missing or out of date")
    return bad


def fetch(url: str) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": "link-preview-check/1.0", "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""


def live(site: dict) -> list[str]:
    status, page = fetch(site["url"] + "/")
    bad = problems(site, page.decode("utf-8")) if status == 200 else [f"home page: HTTP {status}"]
    status, card = fetch(f"{site['url']}/{CARD}")
    if status != 200 or png_size(card) != SIZE:
        bad.append(f"{CARD}: HTTP {status}, size {png_size(card)}")
    status, rob = fetch(site["url"] + "/robots.txt")
    if status != 200 or b"Sitemap: " not in rob or re.search(rb"^Disallow: /\s*$", rob, re.M):
        bad.append(f"robots.txt: HTTP {status}, or it lacks the sitemap line, or it blocks the site")
    status, smap = fetch(site["url"] + "/sitemap.xml")
    locs = re.findall(r"<loc>(.*?)</loc>", smap.decode("utf-8", "replace"))
    if status != 200 or not locs:
        bad.append(f"sitemap.xml: HTTP {status}, {len(locs)} addresses")
    for loc in map(html.unescape, locs):
        code, page = fetch(loc)
        if code != 200 or f'rel="canonical" href="{loc}"' not in re.sub(r"\s+", " ", page.decode("utf-8", "replace")):
            bad.append(f"{loc}: HTTP {code}, or its canonical link names another address")
    return bad


# ---- the card ----

PAPER, INK, MUTED, RULE, GOLD = "#f7f6f2", "#142235", "#55606e", "#c9ccd1", "#e3a83b"


def draw_card(site: dict, shots: Path, fonts: Path):
    """1200 by 630. A map or globe fills the left side and the words stand to its right; a table or chart is wide, so
    it fills the foot and the words stand above it."""
    from PIL import Image, ImageDraw, ImageFont

    def sans(size, weight):
        f = ImageFont.truetype(str(fonts / "ibm-plex-sans-latin.woff2"), size)
        f.set_variation_by_axes([weight])
        return f

    def mono(size):
        return ImageFont.truetype(str(fonts / "ibm-plex-mono-500-latin.woff2"), size)

    c = site["card"]
    W, H = SIZE
    im = Image.new("RGB", SIZE, PAPER)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = c["box"]
    shot = Image.open(shots / c["shot"]).convert("RGB").crop((x0, y0, x1, y1))
    side = c["layout"] == "side"

    def wrap(text, font, width):
        lines, line = [], ""
        for word in text.split():
            trial = f"{line} {word}".strip()
            if d.textlength(trial, font=font) <= width:
                line = trial
            else:
                lines, line = lines + [line], word
        return lines + [line]

    if side:   # the picture is cropped about its centre to fill the left
        pw = c.get("width", 690)
        k = max(pw / shot.width, H / shot.height)
        big = shot.resize((round(shot.width * k), round(shot.height * k)), Image.LANCZOS)
        ox, oy = (big.width - pw) // 2, (big.height - H) // 2
        im.paste(big.crop((ox, oy, ox + pw, oy + H)), (0, 0))
        d.line([(pw, 0), (pw, H)], fill=RULE, width=2)
        tx, tw, top, line_size = pw + 40, W - pw - 80, 48, 36
    else:      # the picture spans the foot
        ph = round(shot.height * W / shot.width)
        im.paste(shot.resize((W, ph), Image.LANCZOS), (0, H - ph))
        d.line([(0, H - ph), (W, H - ph)], fill=RULE, width=2)
        tx, tw, top, line_size = 48, W - 96, 36, 36
        foot = H - ph
    mark = Image.new("RGB", (168, 168), PAPER)   # the company mark, drawn at four times its size for smooth edges
    m = ImageDraw.Draw(mark)
    m.ellipse([2, 2, 165, 165], outline=GOLD, width=24)
    m.ellipse([60, 60, 107, 107], fill=INK)
    im.paste(mark.resize((42, 42), Image.LANCZOS), (tx, top + 7))
    name = sans(50, 600)
    d.text((tx + 58, top - 6), site["name"], font=name, fill=INK)
    company = sans(22, 400)
    nx = tx + 58 + d.textlength(site["name"], font=name) + 18
    if side:
        d.text((tx, top + 66), COMPANY, font=company, fill=MUTED)
    else:
        d.text((nx, top + 20), COMPANY, font=company, fill=MUTED)
        host = site["url"].split("//")[1]
        d.text((W - 48 - d.textlength(host, font=mono(20)), top + 21), host, font=mono(20), fill=INK)
    y = top + (118 if side else 78)
    d.line([(tx, y), (tx + tw, y)], fill=INK, width=2)
    y += 26 if side else 16
    if not side:   # the largest type that leaves room for the small print
        line_size = next((n for n in (48, 44, 40) if y + len(wrap(site["line"], sans(n, 500), tw)) * round(n * 1.28) + 44 <= foot), 36)
    font = sans(line_size, 500)
    for row in wrap(site["line"], font, tw):
        d.text((tx, y), row, font=font, fill=INK)
        y += round(line_size * 1.28)
    small = sans(18, 400)
    notes = [n for n in (c.get("legend"), c.get("credit"), c["dated"]) if n]
    if side:
        rows = [row for n in notes for row in wrap(n, small, tw)]
        fy = H - 48 - 34 - len(rows) * 25
        for row in rows:
            d.text((tx, fy), row, font=small, fill=MUTED)
            fy += 25
        d.text((tx, H - 48 - 20), site["url"].split("//")[1], font=mono(20 if tw > 400 else 18), fill=INK)
        if y > H - 48 - 34 - len(rows) * 25:
            raise ValueError("the words do not fit the card")
    else:
        text = ". ".join(n.rstrip(".") for n in notes) + "."
        if y + 30 > foot or d.textlength(text, font=small) > tw:
            raise ValueError(f"the words do not fit the card ({y} of {foot})")
        d.text((tx, y + 4), text, font=small, fill=MUTED)
    return im


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("do", choices=["card", "apply", "check", "live"])
    ap.add_argument("site", choices=sorted(SITES))
    ap.add_argument("folder", nargs="?", type=Path)
    ap.add_argument("--shots", type=Path)
    ap.add_argument("--fonts", type=Path)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    site = SITES[a.site]
    if a.do == "card":
        im = draw_card(site, a.shots, a.fonts)
        im = im.quantize(256, dither=0) if site["card"].get("flat", True) else im
        im.save(a.out, optimize=True)
        print(a.out, a.out.stat().st_size, "bytes")
        return 0
    if a.do == "apply":
        print("\n".join("/" + p for p in apply(site, a.folder)))
        return 0
    bad = check(site, a.folder) if a.do == "check" else live(site)
    print("\n".join(bad) or f"{a.site}: complete")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
