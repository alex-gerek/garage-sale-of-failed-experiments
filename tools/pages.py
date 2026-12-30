"""Everything a reader sees that is generated: experiment pages, indexes, the searchable catalogue."""
import json, re
from collections import Counter

from catalog import PROJECTS, ROOT, VERDICTS

STORIES = ROOT / "comic" / "stories"

REPO = "https://github.com/alex-gerek/garage-sale-of-failed-experiments/blob/main/"
FIELDS = (("tried", "What was tried"), ("result", "What happened"), ("lesson", "What it taught us"),
          ("open", "What stays open"))


def link(r, up="../../"):
    return f"[{r['title']}]({up}{r['project']}/{r['id']}/README.md)"


def card(rec, files, omitted, src, commit, linked):
    out = [f"[Index](../../INDEX.md) / {PROJECTS[rec['project']]} / {rec['theme']}", "",
           f"# {rec['title']}", "",
           "| Verdict | In its own project | Date | Experiment |", "|---|---|---|---|",
           f"| **{VERDICTS[rec['verdict']][0]}** | {rec['status']} | {rec['date'] or 'undated'} | `{rec['id']}` |", ""]
    for key, head in FIELDS:
        out += [f"## {head}", "", rec[key], ""]
    if linked:
        out += ["## Related experiments", ""] + [f"- {link(r)}: {VERDICTS[r['verdict']][0].lower()}" for r in linked] + [""]
    story = next(STORIES.glob(f"{rec.get('comic', 0):02d}_*.md"), None)
    if story:
        out += ["## In the comic", "", f"[Story {rec['comic']}](../../comic/stories/{story.name}): the comic and the full explanation.", ""]
    if rec["closed"]:
        return "\n".join(out + ["## Evidence", "", "The original record and the code belong to a closed part of the project and are not published. "
                                + ("Performance figures and technical settings are left out on purpose. We compared this page with that record. " if rec.get("plain")
                                   else "We compared the numbers on this page with that record. ")
                                + "A reader cannot repeat this check.", "",
                                "Terms: [glossary](../../docs/GLOSSARY.md)"])
    out += ["## Evidence", "", "- [Full original record](record.md)"]
    if files:
        out.append(f"- [Files of the experiment](files/): {files}")
    out += [f"- Source: {PROJECTS[rec['project']]}{f', commit `{commit}`' if commit else ''}{src}",
            "- Terms: [glossary](../../docs/GLOSSARY.md)"]
    if omitted:
        out += ["", f"<details><summary>{len(omitted)} files not copied because of size or type</summary>", "",
                "They stay in the source project.", ""]
        out += [f"- `{n}` ({s / 1e6:.1f} MB)" for n, s in omitted[:40]]
        out += [f"- and {len(omitted) - 40} more"] if len(omitted) > 40 else []
        out += ["", "</details>"]
    return "\n".join(out)


def table(rs, column, up=""):
    esc = lambda t: t.replace("|", "/")
    head = {"verdict": "Verdict", "project": "Project"}[column]
    cell = lambda r: VERDICTS[r["verdict"]][0] if column == "verdict" else PROJECTS[r["project"]]
    return [f"| Experiment | {head} | What happened |", "|---|---|---|"] + [
        f"| {link(r, up)}<br>`{r['id']}` | {cell(r)} | {esc(r['result'])} |" for r in rs]


def index(records):
    out = ["# Index by project", "", f"{len(records)} failed experiments. See also: [by verdict](VERDICTS.md), "
           "[lessons](LESSONS.md), [glossary](docs/GLOSSARY.md).", ""]
    for p, name in PROJECTS.items():
        rs = [r for r in records if r["project"] == p]
        out += [f"## {name}", "", f"{len(rs)} experiments.", ""]
        for t in dict.fromkeys(r["theme"] for r in rs):
            out += [f"### {t}", "", *table([r for r in rs if r["theme"] == t], "verdict"), ""]
    return "\n".join(out)


def by_verdict(records):
    out = ["# Index by verdict", "", "The four verdicts are our own summary. The status given by the source project "
           "stands on each page. See also: [by project](INDEX.md).", ""]
    for v, (name, meaning) in VERDICTS.items():
        rs = [r for r in records if r["verdict"] == v]
        out += [f"## {name}", "", f"{meaning} {len(rs)} experiments.", "", *table(rs, "project"), ""]
    return "\n".join(out)


def fill_counts(readme, records):
    n = Counter((r["project"], r["verdict"]) for r in records)
    anchor = lambda t: re.sub(r"[^a-z0-9 -]", "", t.lower()).replace(" ", "-")
    rows = ["| Project | " + " | ".join(f"[{t}](VERDICTS.md#{anchor(t)})" for t, _ in VERDICTS.values()) + " | Total |",
            "|---|" + "---:|" * (len(VERDICTS) + 1)]
    for p, name in PROJECTS.items():
        c = [n[p, v] for v in VERDICTS]
        rows.append(f"| [{name}](INDEX.md#{anchor(name)}) | " + " | ".join(map(str, c)) + f" | {sum(c)} |")
    c = [sum(n[p, v] for p in PROJECTS) for v in VERDICTS]
    rows.append("| **All** | " + " | ".join(f"**{x}**" for x in c) + f" | **{sum(c)}** |")
    new, k = re.subn(r"(<!-- counts -->\n).*?(\n<!-- /counts -->)", lambda m: m[1] + "\n".join(rows) + m[2], readme, flags=re.S)
    if k != 1:
        raise SystemExit("README.md: the counts markers are missing")
    return new


HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Garage Sale of Failed Experiments</title>
<style>
:root{--bg:#fbfaf7;--ink:#22252a;--soft:#5c626b;--line:#dcd9d1;--box:#fff;--accent:#1f5f74}
@media(prefers-color-scheme:dark){:root{--bg:#17191c;--ink:#e8e6e1;--soft:#a5abb3;--line:#363a40;--box:#1f2226;--accent:#86c5d8}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,"Segoe UI",sans-serif}
main,header{max-width:860px;margin:0 auto;padding:0 20px}
header{padding-top:36px}h1{font-size:1.9rem;margin:0 0 4px;letter-spacing:-.01em}
header p{margin:0 0 20px;color:var(--soft)}
form{position:sticky;top:0;z-index:1;background:var(--bg);border-bottom:1px solid var(--line);padding:12px 0}
form div{max-width:860px;margin:0 auto;padding:0 20px;display:flex;flex-wrap:wrap;gap:10px}
input,select{font:inherit;color:inherit;background:var(--box);border:1px solid var(--line);border-radius:6px;padding:8px 10px;min-width:0}
input{flex:1 1 240px}select{flex:0 1 auto;max-width:100%}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#n{color:var(--soft);margin:16px 0 4px}
h2{font-size:1.05rem;margin:30px 0 6px;color:var(--soft);font-weight:600}
details{border-top:1px solid var(--line)}
summary{cursor:pointer;padding:11px 0;display:grid;grid-template-columns:1fr auto;gap:2px 16px;list-style:none}
summary::-webkit-details-marker{display:none}
summary b{font-weight:600}summary span{color:var(--soft);font-size:.9rem}
summary:hover b,details[open] summary b{color:var(--accent)}
dl{margin:0 0 18px}dt{font-size:.88rem;color:var(--soft);margin-top:10px}dd{margin:0;max-width:68ch;overflow-wrap:anywhere}
a{color:var(--accent)}
@media(max-width:560px){summary{grid-template-columns:1fr}form{position:static}select{flex:1 1 100%}}
</style></head><body>
<header><h1>Garage Sale of Failed Experiments</h1><p>What did not move our models forward, and what it taught us.</p></header>
<form onsubmit="return false"><div>
<input id="q" type="search" placeholder="Search, for example: pitch, drums, whiten" aria-label="Search">
<select id="p" aria-label="Project"><option value="">All projects</option></select>
<select id="v" aria-label="Verdict"><option value="">All verdicts</option></select>
</div></form>
<main><p id="n" role="status"></p><div id="list"></div></main>
<script>
const D=__DATA__,$=i=>document.getElementById(i),el=(t,x)=>{const e=document.createElement(t);if(x!=null)e.textContent=x;return e};
for(const k in D.projects)$("p").append(new Option(D.projects[k],k));
for(const k in D.verdicts)$("v").append(new Option(D.verdicts[k],k));
function show(){
 const w=$("q").value.toLowerCase().split(/\\s+/).filter(Boolean),p=$("p").value,v=$("v").value;
 const rs=D.records.filter(r=>(!p||r.project==p)&&(!v||r.verdict==v)&&w.every(x=>r.all.includes(x)));
 $("n").textContent=rs.length?rs.length+" of "+D.records.length+" experiments":"Nothing matches. Try one shorter word or clear a filter.";
 $("list").replaceChildren();let last="";
 for(const r of rs){
  const g=D.projects[r.project]+": "+r.theme;if(g!=last)$("list").append(el("h2",last=g));
  const d=el("details"),s=el("summary"),l=el("dl");s.append(el("b",r.title),el("span",D.verdicts[r.verdict]));d.append(s,l);
  for(const [k,h] of D.fields)l.append(el("dt",h),el("dd",r[k]));
  const a=el("a","Full record and files on GitHub");a.href=D.repo+r.project+"/"+r.id+"/README.md";
  const x=el("dd");x.append(a);l.append(el("dt",r.id+", "+r.status),x);$("list").append(d);
 }}
for(const r of D.records)r.all=[r.id,r.title,r.theme,r.status,r.tried,r.result,r.lesson,r.open].join(" ").toLowerCase();
$("q").oninput=$("p").onchange=$("v").onchange=show;show();
</script></body></html>"""


def html(records):
    keep = ("id", "project", "title", "theme", "verdict", "status", "tried", "result", "lesson", "open")
    first = {}
    for r in records:
        first.setdefault((r["project"], r["theme"]), len(first))
    ordered = sorted(records, key=lambda r: first[r["project"], r["theme"]])
    data = {"repo": REPO, "projects": PROJECTS, "verdicts": {k: v[0] for k, v in VERDICTS.items()}, "fields": FIELDS,
            "records": [{k: r[k] for k in keep} for r in ordered]}
    return HTML.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
