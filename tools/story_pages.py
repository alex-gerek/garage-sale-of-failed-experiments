"""Turns every story in comic/stories/*.md into one web page with the comic inside it.

  python tools/story_pages.py

The page needs no connection and no other file. Only the Markdown that the stories use is understood.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORIES = ROOT / "comic" / "stories"

CSS = """
:root{--bg:#fbf8f1;--ink:#2a2623;--soft:#665e55;--line:#ddd4c3;--box:#fffdf7;--accent:#23606b}
@media(prefers-color-scheme:dark){:root{--bg:#1b1a18;--ink:#ece6db;--soft:#b3a999;--line:#3d3933;--box:#24221f;--accent:#8ccbd6}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 "Segoe UI",system-ui,sans-serif}
main{max-width:760px;margin:0 auto;padding:28px 20px 80px}
h1{font-size:1.85rem;line-height:1.2;margin:0 0 20px}hr{border:0;margin:26px 0}
h2{font-size:1.25rem;margin:38px 0 8px}h3{font-size:1.05rem;margin:26px 0 6px}
figure{margin:0 -10px}figure svg{display:block;width:100%;height:auto}
a{color:var(--accent)}code{font-size:.92em}
blockquote{margin:16px 0;padding:10px 16px;background:var(--box);border:1px solid var(--line);border-radius:6px}blockquote p{margin:0}
.t{overflow-x:auto;margin:16px 0}table{border-collapse:collapse;width:100%;font-size:.95rem}
th,td{padding:8px 10px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}th{color:var(--soft);font-weight:600}
.r{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}li{margin:5px 0}
"""


def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)


def table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    right = [c.endswith(":") for c in cells[1]]
    line = lambda tag, r: "<tr>" + "".join(f'<{tag}{' class="r"' if k else ""}>{inline(c)}</{tag}>' for c, k in zip(r, right)) + "</tr>"
    return '<div class="t"><table><thead>' + line("th", cells[0]) + "</thead><tbody>" + "".join(line("td", r) for r in cells[2:]) + "</tbody></table></div>"


def body(md, folder):
    out = []
    for block in re.split(r"\n\s*\n", md.strip()):
        ls = block.split("\n")
        if m := re.fullmatch(r"!\[[^\]]*\]\(([^)]+\.svg)\)", block):
            out.append("<figure>" + (folder / m[1]).read_text(encoding="utf-8") + "</figure>")
        elif block == "---":
            out.append("<hr>")
        elif m := re.fullmatch(r"(#{1,3}) (.+)", block):
            out.append(f"<h{len(m[1])}>{inline(m[2])}</h{len(m[1])}>")
        elif ls[0].startswith("|"):
            out.append(table(ls))
        elif ls[0].startswith("> "):
            out.append("<blockquote><p>" + inline(" ".join(x.lstrip("> ") for x in ls)) + "</p></blockquote>")
        elif re.match(r"(- |\d+\. )", ls[0]):
            tag = "ul" if ls[0][0] == "-" else "ol"
            first = "" if tag == "ul" or ls[0].startswith("1. ") else f' start="{ls[0].split(".")[0]}"'  # a list may go on after a formula
            out.append(f"<{tag}{first}>" + "".join("<li>" + inline(re.sub(r"^(- |\d+\. )", "", x)) + "</li>" for x in ls) + f"</{tag}>")
        else:
            out.append("<p>" + inline(" ".join(ls)) + "</p>")
    return "\n".join(out)


def page(path):
    md = path.read_text(encoding="utf-8")
    title = re.match(r"# (?:\d+\. )?(.+)", md)[1]
    return (f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f"<title>{title}</title><style>{CSS}</style></head><body><main>\n{body(md, path.parent)}\n</main></body></html>\n")


if __name__ == "__main__":
    for p in sorted(STORIES.glob("*.md")):
        p.with_suffix(".html").write_text(page(p), encoding="utf-8", newline="\n")
        print(p.stem)
