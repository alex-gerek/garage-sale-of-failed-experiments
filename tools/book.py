"""Builds the books: ten stories of the comic each, as a PDF and as an e-book (EPUB).

  python tools/book.py [volume] [folder]        default: volume 1, folder local/book

Everything comes from comic/stories and docs, so a correction there also reaches the book.
The PDF keeps the drawings as drawings. For the e-book each strip is cut into its panels, because the screens are small.
Most e-readers cannot open a web page. So each story ends with a square code for the camera of a phone, and addresses are printed.
Needs Edge or Chrome, Pillow, pypdf and OpenCV (for the square codes). The finished files belong to a release and not into the repository.
"""
import base64
import io
import math
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comic_art as art  # noqa: E402
import story_pages  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VOL = int(sys.argv.pop(1)) if len(sys.argv) > 1 and sys.argv[1] in ("1", "2") else 1
STORIES = 10  # in one volume
FIRST, LAST = (VOL - 1) * STORIES + 1, VOL * STORIES
TITLE = "Garage Sale of Failed Experiments"
VOLUME, SUB, DATE, DATE_TEXT = {1: ("Volume One", "Ten ideas that did not work, and what they taught us", "2026-12-25", "25 December 2026"),
                                2: ("Volume Two", "Ten more ideas that did not work, and what they taught us", "2026-12-27", "27 December 2026")}[VOL]
AUTHORS, CONSULTANT = ("Alex Gerek", "Claude"), "Codex"
NAME = f"garage-sale-of-failed-experiments_volume-{VOL}"
REPO = "https://github.com/alex-gerek/garage-sale-of-failed-experiments"
PANELS = [(4, 4, 470, 316), (486, 4, 470, 316), (4, 332, 470, 336), (486, 332, 470, 336), (4, 680, 952, 352), (4, 1044, 952, 356), (4, 1412, 952, 292)]
SCALE = 2

FOREWORD = """# Before you come in

Every project shows its best table. The things that did not work stay in the garage, behind the door. Then somebody else has the same idea, pays the same hours and may well end up in the same place.

We have a full garage. We make small programs that work with sound, and we write everything down while we do it, including the days when nothing works. In December 2026 we opened the door: 119 experiments that failed, helped but broke something else, or gave no answer. We say what happened, and why, as far as we know it. This book tells the first ten stories.

## How to read it

Every story has two parts.

- **The comic** shows the idea in seven pictures. You need no knowledge for it.
- **The full explanation** is for people who want to use the result: the method, the numbers, the reasons, the limits, and a list for your own work. If you only want the comic, skip to the next story.

You can start anywhere. Underlined words are links. If your reader cannot open them, use the square at the end of each story: point the camera of your phone at it, and the page of the story opens with all its links. The stories, the glossary and the credits can be read without a connection. Only the original records are outside this book. Short explanations of the terms are at the end, in the [glossary](GLOSSARY).

## The four workshops

- **Snip** takes a song apart into voice and music. It is a small, proud neural network with a lot of mathematics in it, and it is closed. The stories tell what did not work and not how Snip is built. Its numbers were checked against our journal, but a reader cannot check them.
- **PHARMAKON** cares for the final sound of a song. It is open.
- **Blind Signal Discovery** looks for unusual signals without knowing what they look like. It is open.
- **Periodic Table of Sound** measures sound itself. It is open.

## A word of caution

One version of an idea failed, with certain songs, on a certain day. That does not finish the idea. If it works for you, tell us. Then the garage has done its job.

One box in the garage is not for sale. Please do not ask the sheep.
"""
if VOL == 2:
    for old, new in (("This book tells the first ten stories.", "The first ten stories are in Volume One. This book tells the next ten, 11 to 20."),
                     ("You can start anywhere. Underlined words are links.", "You can start anywhere, and you do not need Volume One for it. Underlined words are links. A link to a story of the other volume opens its page on the web."),
                     ("The stories, the glossary and the credits can be read without a connection. Only the original records are outside this book.", "The ten stories of this volume, the glossary and the credits can be read without a connection. The stories of Volume One, the original records and the projects are outside this book."),
                     ("One box in the garage is not for sale.", "One box in the garage is still not for sale.")):
        assert old in FOREWORD, old
        FOREWORD = FOREWORD.replace(old, new)

COLOPHON = f"""# About this book

**{TITLE}, {VOLUME}.** First edition, {DATE_TEXT}.

**Who made it.** The garage sale was the idea of Alex Gerek, also known as Lex, who owns the projects and decides what the garage is for, who may see it and when something is published. Alex and Claude (Anthropic) are the authors. Claude wrote the texts, made the drawings, checked them against the records and answers for method and wording. Codex (OpenAI) read every story as a consultant.

**Where it comes from.** The stories, all 119 experiments, and the records of the open projects are at [github.com/alex-gerek/garage-sale-of-failed-experiments]({REPO}). Corrections appear there first. If a number in this book differs from the page there, the page is right.

**License.** MIT, copyright 2026 Lex Gerek. You may copy, change and share the texts and the drawings if you keep the copyright notice and the license text below with them. Snip itself is not part of it. Data of other people keep their own license, see [Credits](CREDITS).

**The characters** are invented. No singer, musician or song is named.

## The license

""" + (ROOT / "LICENSE").read_text(encoding="utf-8")

CAST = """# Who is who

- **Alex, the captain.** Had the idea. Knows where the key is, and says "open it" when everybody else would like to think about it a little longer.
- **Claude, the worried robot.** Writes, draws, and counts everything twice. Would like to mention that most of these ideas had poor odds.
- **Codex, the big furry one.** The consultant. Reads everything and growls at wrong numbers. It is usually right.
- **The sheep.** Nobody knows. Do not ask.
"""

CSS = """
html{font-family:"Segoe UI",system-ui,sans-serif;color:#2a2623;line-height:1.5}
h1{font-size:1.7em;line-height:1.2;margin:0 0 .6em}h2{font-size:1.3em;line-height:1.25;margin:1.6em 0 .4em}h3{font-size:1.08em;margin:1.4em 0 .3em}
h1,h2,h3{break-after:avoid;page-break-after:avoid}p{margin:.6em 0}li{margin:.3em 0}
a{color:#23606b}code{font-family:Consolas,"DejaVu Sans Mono",monospace;font-size:.9em}
blockquote{margin:1em 0;padding:.4em 1em;border-left:3px solid #b8ad99}
table{border-collapse:collapse;width:100%;font-size:.86em;margin:1em 0}th,td{padding:.35em .5em;text-align:left;vertical-align:top;border-bottom:1px solid #c9bfad}
th{font-weight:600}.story{font-weight:700}.r{text-align:right}.address{word-break:break-all}.web{margin:1.6em 0 0;padding:.8em 0 0;border-top:1px solid #c9bfad;break-inside:avoid;page-break-inside:avoid}tr{break-inside:avoid;page-break-inside:avoid}
"""
PDF_CSS = CSS + """
@page{size:170mm 240mm;margin:14mm 12mm 16mm;@bottom-center{content:counter(page);font:9pt "Segoe UI",sans-serif;color:#665e55}}
@page cover{margin:0;@bottom-center{content:none}}
html{font-size:9.6pt}body{margin:0}table{break-inside:avoid;page-break-inside:avoid}.cover{page:cover;break-after:page}.cover svg{display:block;width:170mm;height:239.8mm}
section{break-before:page}svg{display:block;width:100%;height:auto}.strip{break-inside:avoid;margin:0 0 3mm}
.last{break-inside:avoid;page-break-inside:avoid}.legal{font-size:.82em}.web{overflow:hidden}.web img{float:left;width:32mm;margin:0 4mm 0 0}.toc p{margin:.45em 0;font-size:1.08em}.toc p:not(.story)+.story,.toc .story+p:not(.story){margin-top:1.5em}.toc a{color:inherit;text-decoration:none;display:flex;justify-content:space-between}
"""
EPUB_CSS = CSS + """
body{margin:0 .4em}figure{margin:0 0 .8em;text-align:center;break-inside:avoid;page-break-inside:avoid}
figure img{max-width:100%;max-height:98vh}.web img{width:11em;max-width:60%}.cover{margin:0}ol.toc{list-style:none;padding:0}ol.toc li{margin:.5em 0}ol.toc li.gap{margin-top:1.6em}
/* links in the colour of the text: another colour is pale on a grey screen */
a{color:inherit;text-decoration:underline}
"""


def cover():
    """1000 x 1412, for both books."""
    a, W, H = art, 1000, 1412
    shelf = lambda y: a.box(70, y, 860, 20, "#c99f6a", 3) + a.shape(f"M110 {y + 20}v30M890 {y + 20}v30", w=8)
    place = lambda x, y, k, s: f'<g transform="translate({x} {y}) scale({k})">{s}</g>'
    o = [f'<rect width="{W}" height="{H}" fill="{a.PAPER}"/>', f'<rect width="{W}" height="370" fill="{a.TEAL}"/>', f'<rect y="370" width="{W}" height="74" fill="{a.GOLD}"/>',
         a.text(500, 168, "GARAGE SALE", 116, color=a.WHITE, bold=True), a.text(500, 256, "OF FAILED EXPERIMENTS", 58, color=a.WHITE, bold=True), a.text(500, 328, VOLUME, 38, color="#f3dfae"),
         a.text(500, 418, SUB, 29 if VOL == 1 else 27, bold=True)]
    if VOL == 1:
        o += [shelf(730), place(190, 730, 1.45, a.clue(0, 0, "stereo")), place(400, 730, 1.45, a.robot(0, 0)), place(585, 730, 1.25, a.compass(0, 0, 40)), place(795, 724, .95, a.iron(0, 0))]
        o += [shelf(1010), place(180, 1010, 1.35, a.witness(0, 0, "ok", True)), place(390, 1010, 1.25, a.ear(0, 0)), place(610, 1010, .95, a.fork(0, 0)), place(820, 1010, 1.45, a.sheet(0, 0, "sad"))]
    else:
        o += [shelf(730), place(175, 730, 1.5, a.sieve(0, 0)), place(385, 730, 1.7, a.meter(0, 0)), place(600, 730, 1.5, a.synth(0, 0, costume=True)), place(815, 730, 1.7, a.drum(0, 0)), shelf(1010)]
        o += [place(180, 1010, 1.4, a.tape(0, 0)), place(385, 1010, 1.4, a.guitar(0, 0)), place(590, 1010, 1.65, a.watchman(0, 0)), place(815, 1010, 1.15, a.ear(0, 0, horns=3))]
    o += [a.shape("M40 1310H960", w=5), place(270, 1308, 1.5, a.sheep_in_box(0, 0)), *([place(600, 1308, 1.5, a.hunter(0, 0)), place(850, 1308, 1.1, a.brush(0, 0))] if VOL == 1 else [place(590, 1308, 1.7, a.singer(0, 0)), place(830, 1308, 1.7, a.hat(0, 0))]), a.text(500, 1356, " & ".join(AUTHORS), 38, bold=True), a.text(500, 1395, f"Consultant: {CONSULTANT}", 27, bold=True)]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Verdana, Geneva, DejaVu Sans, sans-serif" role="img" aria-label="Cover: {TITLE}">' + "".join(o) + "</svg>")


def cast():
    """The three who run the garage. 960 x 400."""
    a = art
    o = [a.box(4, 4, 952, 392, a.PAPER, 0, 4), a.shape("M30 350H930", w=4)]
    # the captain: a waistcoat and the key of the garage
    cap = a.shape("M-20 -22V0h-10M20 -22V0h10", w=4) + a.shape("M-46 -22V-92Q-46 -138 0 -138Q46 -138 46 -92V-22Z", "#e9c9a4", 4)
    cap += a.shape("M-46 -72L-14 -72L-20 -22H-46ZM46 -72L14 -72L20 -22H46Z", a.INK, 3) + a.shape("M-46 -100Q-48 -146 -6 -146Q34 -150 47 -104Q30 -122 8 -118Q-16 -112 -46 -100Z", "#7a5638", 4) + a.face(0, -94)
    cap += a.shape("M46 -56Q64 -60 76 -78", w=5) + a.dot(82, -90, 13, a.GOLD, 4) + a.dot(82, -90, 4, a.PAPER, 2) + a.shape("M82 -77V-34M82 -46h12M82 -36h9", w=5, color=a.GOLD)
    # the consultant: a lot of fur and a magnifying glass
    n, pts = 40, []
    for i in range(n + 1):
        t = math.pi * (1 + i / n)
        k = 1.0 if i % 2 else 1.13
        pts.append(f"{74 * k * math.cos(t):.1f} {-120 + 84 * k * math.sin(t):.1f}")
    side = [f"{74 if i % 2 else 85} {-120 + 12 * i}" for i in range(1, 9)]
    low = [f"{74 - 148 * i / 14:.1f} {-20 if i % 2 else -6}" for i in range(15)]
    fur = a.shape("M" + "L".join(pts + side + low + [f"{-74 if i % 2 else -85} {-120 + 12 * i}" for i in range(8, 0, -1)]) + "Z", "#a9794c", 4)
    fur += a.shape("M-34 -8V0h-14M34 -8V0h14", w=5) + a.box(-34, -158, 68, 56, "#d9b48a", 22, 3) + a.face(0, -136, "oh", 15)
    fur += a.shape("M-80 -92L-122 -116", w=8) + a.dot(-140, -128, 24, a.WHITE, 6)
    put = lambda x, k, s: f'<g transform="translate({x} 348) scale({k})">{s}</g>'
    o += [put(150, 1.1, cap), put(455, 1.25, a.robot(0, 0, "oh")), put(790, 1.05, fur)]
    o += [a.bubble(150, 110, [SAY[0]], (150, 176)), a.bubble(430, 100, SAY[1], (452, 178)), a.bubble(790, 62, [SAY[2]], (790, 112))]
    o += [a.text(x, 382, t, 20, bold=True) for x, t in ((150, "ALEX"), (455, "CLAUDE"), (790, "CODEX"))]
    return ('<svg class="strip" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 400" font-family="Verdana, Geneva, DejaVu Sans, sans-serif" role="img" aria-label="' + CAST_ALT + '">' + "".join(o) + "</svg>")


SAY = {1: ("Open it.", ["119 experiments.", "I counted twice."], "GRRR. Page 7."), 2: ("Ten more.", ["Still 119.", "I counted again."], "GRRR. Page 12.")}[VOL]
CAST_ALT = "A captain with a big key says: {}. A worried robot says: {}. A big furry creature with a magnifying glass growls: {}.".format(
    *{1: ("open it", "119 experiments, I counted twice", "page 7"), 2: ("ten more", "still 119, I counted again", "page 12")}[VOL])


def code(url):
    """A square code for the camera of a phone, as PNG. It is read back before it is used."""
    import cv2
    import numpy as np
    m = cv2.QRCodeEncoder.create().encode(url)
    im = cv2.resize(np.pad(m, 4, constant_values=255), None, fx=10, fy=10, interpolation=cv2.INTER_NEAREST)
    assert cv2.QRCodeDetector().detectAndDecode(im)[0] == url, f"the square code does not lead to {url}"
    return cv2.imencode(".png", im)[1].tobytes()


def to_web(url, src):
    return (f'<div class="web"><img src="{src}" alt="Square code that leads to {url}"/><p><strong>{"The whole garage" if url == REPO else "This story"} on the web, with all links.</strong> Point the camera of your phone at the square, or type:<br/>'
            f'<span class="address">{url.removeprefix("https://")}</span></p></div>')


def with_code(html, block):
    """The square stands at the end, or before the text of the license."""
    head, mark, tail = html.partition("<h2>The license</h2>")
    return head + block + mark + tail


def browser():
    for p in (shutil.which("chrome"), shutil.which("chromium"), shutil.which("msedge"), *(os.path.join(os.environ.get(v, ""), *q) for v in ("ProgramFiles(x86)", "ProgramFiles")
              for q in (("Microsoft", "Edge", "Application", "msedge.exe"), ("Google", "Chrome", "Application", "chrome.exe")))):
        if p and os.path.isfile(p):
            return p
    sys.exit("No Edge or Chrome found.")


def run(exe, tmp, *args):
    subprocess.run([exe, "--headless=new", "--disable-gpu", f"--user-data-dir={tmp / 'profile'}", *args], check=True, timeout=110, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def picture(exe, tmp, name, svg, w, h, scale):
    from PIL import Image
    src, png = tmp / f"{name}.svg", tmp / f"{name}.png"
    src.write_text(svg, encoding="utf-8")
    run(exe, tmp, f"--window-size={w},{h}", f"--force-device-scale-factor={scale}", "--hide-scrollbars", f"--screenshot={png}", src.as_uri())
    im = Image.open(png).convert("RGB")
    if im.size != (w * scale, h * scale):
        sys.exit(f"{name}: picture is {im.size}")
    return im


def small(im):
    out = io.BytesIO()
    im.quantize(96, dither=0).save(out, "PNG", optimize=True)
    return out.getvalue()


def load():
    """[(key, title, comic svg or None, panel texts, markdown, folder of the source)]"""
    parts = [("foreword", "Before you come in", None, None, FOREWORD, "docs"), ("cast", "Who is who", None, None, CAST, "docs")]
    files = sorted((ROOT / "comic" / "stories").glob("*.md"))[FIRST - 1:LAST]
    assert [p.name[:3] for p in files] == [f"{i:02}_" for i in range(FIRST, LAST + 1)], f"wrong stories: {[p.name for p in files]}"
    for p in files:
        md, svg = p.read_text(encoding="utf-8"), p.with_suffix(".svg").read_text(encoding="utf-8")
        title = re.match(r"# (.+)", md)[1]
        desc = re.search(r"<desc[^>]*>(.*?)</desc>", svg, re.S)[1]
        m = re.search(r"\s".join(rf"{i}: (.+?)" for i in range(1, len(PANELS) + 1)) + r"\s*$", desc, re.S)  # "1: ... 2: ..." up to 7
        assert m, f"{p.name}: the description does not name every panel"
        alts = list(m.groups())
        assert all(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"' in svg for x, y, w, h in PANELS), f"{p.name}: other panels"
        parts.append((f"s{p.name[:2]}", title, svg, alts, md.partition("# The full explanation")[2], "comic/stories"))
    for key, name in (("glossary", "GLOSSARY"), ("credits", "CREDITS")):
        md = (ROOT / "docs" / f"{name}.md").read_text(encoding="utf-8")
        parts.append((key, re.match(r"# (.+)", md)[1], None, None, md, "docs"))
    return parts + [("about", "About this book", None, None, COLOPHON, "docs")]


def links(html, folder, own):
    """Links to parts of the book stay inside, all others lead to the public repository."""
    def one(m):
        t = m[1]
        if t in ("GLOSSARY", "CREDITS"):
            return f'href="{own(t.lower())}"'
        if "://" in t or t.startswith("#"):
            return m[0]
        path, _, frag = t.partition("#")
        full = posixpath.normpath(posixpath.join(folder, path))
        if (s := re.fullmatch(r"comic/stories/(\d\d)_\w+\.md", full)) and FIRST <= int(s[1]) <= LAST:
            return f'href="{own("s" + s[1])}"'
        if full in ("docs/GLOSSARY.md", "docs/CREDITS.md"):
            return f'href="{own(full[5:-3].lower())}"'
        assert (ROOT / full).exists(), f"{folder}: {t}"
        return f'href="{REPO}/{"tree" if (ROOT / full).is_dir() else "blob"}/main/{full}{"#" + frag if frag else ""}"'
    return re.sub(r'href="([^"]+)"', one, html)


def html_of(md, folder, own, story):
    html = story_pages.body(md, ROOT / folder)
    if story:  # the title of the story is the h1
        html = "<h2>The full explanation</h2>\n" + re.sub(r"(</?h)2>", r"\g<1>3>", html)
    # an address outside the garage is also printed, for readers that cannot open it
    shown = lambda m: m[0] if m[1].startswith(REPO) or m[2].startswith("github.com") else f'{m[0]} (<span class="address">{m[1].removeprefix("https://").rstrip("/")}</span>)'
    return re.sub(r'<a href="(https://[^"]+)">(.*?)</a>', shown, links(html, folder, own))


def page_of(key):
    """The page of a story, or the front page."""
    p = next(iter((ROOT / "comic" / "stories").glob(f"{key[1:]}_*.md")), None) if re.fullmatch(r"s\d\d", key) else None
    return f"{REPO}/blob/main/{p.relative_to(ROOT).as_posix()}" if p else REPO


def pdf(parts, out, exe, tmp):
    own = lambda k: "#" + k
    doc = [f'<div class="cover">{cover()}</div>', "<!--toc-->"]
    for k, title, svg, alts, md, folder in parts:
        h = html_of(md, folder, own, svg)
        if svg:
            inner = re.sub(r"<title.*?</title>|<desc.*?</desc>", "", svg[svg.index(">") + 1:svg.rindex("</svg>")], flags=re.S)
            cut = lambda y, hh, label: (f'<svg class="strip" xmlns="http://www.w3.org/2000/svg" viewBox="0 {y} 960 {hh}" font-family="Verdana, Geneva, DejaVu Sans, sans-serif" role="img" aria-label="{label}">{inner}</svg>')
            esc = lambda t: t.replace('"', "&quot;")
            h = f"<h1>{title}</h1>" + cut(0, 1036, esc(" ".join(alts[:5]))) + cut(1040, 668, esc(" ".join(alts[5:]))) + h
        if k == "cast":
            h = h.replace("</h1>", "</h1>" + cast())
        if svg or k == "about":
            h = with_code(h, to_web(page_of(k), "data:image/png;base64," + base64.b64encode(code(page_of(k))).decode()))
        if svg:  # the last chapter and the square stay on one page
            at_last = h.rindex("<h3")
            h = h[:at_last] + '<div class="last">' + h[at_last:] + "</div>"
        h = h.replace("<h2>The license</h2>", '<h2>The license</h2><div class="legal">') + ("</div>" if k == "about" else "")
        doc.append(f'<section id="{k}">{h}</section>')
    from pypdf import PdfReader, PdfWriter
    page, raw, at = tmp / "book.html", tmp / "raw.pdf", {}
    for _ in range(2):  # the first round finds the page numbers for the contents
        toc = "".join(f'<p{" class='story'" if svg else ""}><a href="#{k}"><span>{t}</span><span>{at.get(k, "")}</span></a></p>' for k, t, svg, *_ in parts)
        body = "\n".join(doc).replace("<!--toc-->", f'<section class="toc"><h1>Contents</h1>{toc}</section>')
        page.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}, {VOLUME}</title><style>{PDF_CSS}</style></head><body>{body}</body></html>', encoding="utf-8")
        run(exe, tmp, "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={raw}", page.as_uri())
        rd = PdfReader(raw)
        old, at = at, {n.lstrip("/"): rd.get_destination_page_number(d) + 1 for n, d in rd.named_destinations.items()}
        assert all(k in at for k, *_ in parts), f"a part is missing: {at}"
    assert old == at, "page numbers moved between the two rounds"
    w = PdfWriter(clone_from=raw)
    w.add_metadata({"/Title": f"{TITLE}, {VOLUME}", "/Author": ", ".join(AUTHORS), "/Subject": SUB, "/Creator": "tools/book.py"})
    w.write(out)


def epub(parts, out, exe, tmp):
    own = lambda k: k + ".xhtml"
    wrap = lambda title, body, attr="": (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">'
                                         f'<head><title>{title}</title><link rel="stylesheet" type="text/css" href="style.css"/></head><body{attr}>{body}</body></html>')
    files = {"style.css": EPUB_CSS.encode(), "cover.png": small(picture(exe, tmp, "cover", cover(), 1000, 1412, SCALE).resize((1600, 2259)))}
    files["cover.xhtml"] = wrap(TITLE, f'<figure class="cover"><img src="cover.png" alt="Cover: {TITLE}, {VOLUME}"/></figure>', ' epub:type="cover"').encode()
    for k, title, svg, alts, md, folder in parts:
        h = html_of(md, folder, own, svg)
        if svg:
            im, figs = picture(exe, tmp, k, svg, 960, 1708, SCALE), ""
            for i, ((x, y, w, hh), alt) in enumerate(zip(PANELS, alts), 1):
                files[f"{k}_{i}.png"] = small(im.crop(((x - 2) * SCALE, (y - 2) * SCALE, (x + w + 2) * SCALE, (y + hh + 2) * SCALE)))
                alt = alt.replace('"', "&quot;")
                figs += f'<figure><img src="{k}_{i}.png" alt="Panel {i}: {alt}"/></figure>\n'
            h = f"<h1>{title}</h1>\n" + figs + h
        if k == "cast":
            files["cast.png"] = small(picture(exe, tmp, k, cast(), 960, 400, SCALE))
            h = h.replace("</h1>", f'</h1><figure><img src="cast.png" alt="{CAST_ALT}"/></figure>')
        if svg or k == "about":
            files[f"{k}_web.png"] = code(page_of(k))
            h = with_code(h, to_web(page_of(k), f"{k}_web.png"))
        files[own(k)] = wrap(title, h).encode()
    kind = lambda i: " ".join(["story"] * bool(parts[i][2]) + ["gap"] * (i > 0 and bool(parts[i][2]) != bool(parts[i - 1][2])))
    toc = "".join(f'<li class="{kind(i)}"><a href="{own(k)}">{t}</a></li>' for i, (k, t, *_) in enumerate(parts)).replace(' class=""', "")
    files["nav.xhtml"] = wrap("Contents", f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol class="toc">{toc}</ol></nav>').encode()
    uid = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, f'{REPO}/volume-{VOL}')}"
    files["toc.ncx"] = ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head>' f'<meta name="dtb:uid" content="{uid}"/></head><docTitle><text>{TITLE}</text></docTitle><navMap>'
                        + "".join(f'<navPoint id="n{i}" playOrder="{i}"><navLabel><text>{t}</text></navLabel><content src="{own(k)}"/></navPoint>' for i, (k, t, *_) in enumerate(parts, 1)) + "</navMap></ncx>").encode()
    kinds = {".css": "text/css", ".png": "image/png", ".xhtml": "application/xhtml+xml", ".ncx": "application/x-dtbncx+xml"}
    ident = lambda n: "i_" + n.replace(".", "_")
    prop = {"cover.png": ' properties="cover-image"', "nav.xhtml": ' properties="nav"'}
    spine = ["cover.xhtml", "nav.xhtml"] + [own(k) for k, *_ in parts]
    creators = "".join(f"<dc:creator>{x}</dc:creator>" for x in AUTHORS) + f"<dc:contributor>{CONSULTANT}</dc:contributor>"
    opf = (f'<?xml version="1.0" encoding="utf-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
           f'<dc:identifier id="uid">{uid}</dc:identifier><dc:title>{TITLE}, {VOLUME}</dc:title>{creators}<dc:language>en</dc:language><dc:date>{DATE}</dc:date><dc:description>{SUB}.</dc:description>'
           f'<dc:rights>MIT License, copyright 2026 Lex Gerek</dc:rights><dc:source>{REPO}</dc:source><meta property="dcterms:modified">{DATE}T00:00:00Z</meta><meta name="cover" content="{ident("cover.png")}"/>'
           '<meta property="schema:accessMode">textual</meta><meta property="schema:accessMode">visual</meta><meta property="schema:accessibilityFeature">alternativeText</meta><meta property="schema:accessibilityHazard">none</meta></metadata><manifest>'
           + "".join(f'<item id="{ident(n)}" href="{n}" media-type="{kinds[Path(n).suffix]}"{prop.get(n, "")}/>' for n in sorted(files)) + f'</manifest><spine toc="{ident("toc.ncx")}">' + "".join(f'<itemref idref="{ident(n)}"/>' for n in spine) + "</spine></package>")
    box = '<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'
    # every page must be clean XML, and every link inside the book must lead somewhere
    ids = {}
    for n, data in {**files, "content.opf": opf.encode()}.items():
        if n.endswith((".xhtml", ".ncx", ".opf")):
            ids[n] = ET.fromstring(data.replace(b"<!DOCTYPE html>", b""))
    for n, tree in ids.items():
        for e in tree.iter():
            for t in (e.get("href"), e.get("src")):
                if t and "://" not in t:
                    assert t in files, f"{n} -> {t}"
    day = tuple(map(int, DATE.split("-"))) + (0, 0, 0)
    with zipfile.ZipFile(out, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype", day), "application/epub+zip", zipfile.ZIP_STORED)
        for n, data in [("META-INF/container.xml", box), ("OEBPS/content.opf", opf)] + [("OEBPS/" + n, files[n]) for n in sorted(files)]:
            z.writestr(zipfile.ZipInfo(n, day), data, zipfile.ZIP_STORED if n.endswith(".png") else zipfile.ZIP_DEFLATED)


def sound(path, end):
    """Stops if the file is cut off or damaged."""
    if end == ".pdf":
        from pypdf import PdfReader
        assert b"%%EOF" in path.read_bytes()[-64:], "the PDF has no end"
        assert len(PdfReader(path, strict=True).pages) > 5 * STORIES, "the PDF is too short"
    else:
        with zipfile.ZipFile(path) as z:
            assert z.testzip() is None and z.namelist()[0] == "mimetype", "the EPUB is damaged"


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "local" / "book"
    folder.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        exe, book = browser(), load()
        for build, end in ((pdf, ".pdf"), (epub, ".epub")):
            # build beside the finished file, look at it, and only then put it in place
            part, done = folder / f"{NAME}{end}.part", folder / (NAME + end)
            build(book, part, exe, Path(t))
            sound(part, end)
            os.replace(part, done)
            print(f"{done.name}: {done.stat().st_size / 1e6:.1f} MB")
