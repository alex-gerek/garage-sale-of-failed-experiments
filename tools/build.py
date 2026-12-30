"""Rebuild every generated page from catalog/ and the source projects. See docs/ARCHITECTURE.md.

Closed entries: only the page is written here. Their records go to local/closed, which git
ignores, and serve to check the numbers. Where they come from is in local/closed.toml.

Reads committed files only (git objects at a fixed commit), except the PHARMAKON
voice research folder, which is not under version control. Writes only here.

  python tools/build.py --snip PATH --snip-commit COMMIT --pts PATH --pharmakon PATH --voice PATH --bsd PATH
"""
import argparse, io, re, subprocess, sys, tarfile, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import catalog, pages  # noqa: E402

# Snip is closed: its commit is given on the command line and never written into a page.
COMMIT = {"periodic-table": "c63aac6",
          "pharmakon": "d3c2c09", "blind-signal-discovery": "eecee02"}
NAME = catalog.PROJECTS
TEXT = {".md", ".txt", ".json", ".csv", ".py", ".html", ".log", ".sha256"}
LIMIT = 1_000_000  # bytes; larger files are listed, not copied
LIMIT_PUBLIC = 300_000  # for Blind Signal Discovery, whose files are public at the pinned commit

LOCAL = re.compile(r"(?:(?<![A-Za-z])[A-Za-z]:[\\/]+|(?<![\\\w])(?:\\\\){1,2}(?=[\w.-]+\\{1,2}[\w$])"
                   r"|(?<![\w.:/<>-])/(?:mnt|home|Users|media|Volumes)/)[^\s\"'`)|<>;,\]]*")
MAIL = re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}")
CYR = re.compile("[\u0400-\u04ff]")
LINK = re.compile(r"!?\[([^\]\n]*)\]\(([^)\s]+)\)")


def unlink(path):
    """Turn links that lead to nothing in this repository into plain text."""
    text = path.read_text(encoding="utf-8")

    def keep(m):
        target = m[2].partition("#")[0]
        return m[0] if not target or "://" in target or (path.parent / target).exists() else m[1]
    new = LINK.sub(keep, text)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="\n")


def clean(text):
    """Hide local paths and e-mail addresses; repair one known encoding fault."""
    for bad, good in (("\u0432\u0402\u201d", "\u2014"), ("\u0432\u0402\u201c", "\u2013"),
                      ("\u0432\u0402\u045a", "\""), ("\u0432\u0402\u2122", "'")):
        text = text.replace(bad, good)

    def path(m):
        tail = re.split(r"[\\/]+", m.group(0).rstrip("\\/."))[-1]
        return "<local>/" + ("" if CYR.search(tail) or ":" in tail or tail == "User" else tail)
    if "\\" in text or "/" in text:
        text = LOCAL.sub(path, text)
    if "@" in text:
        text = MAIL.sub("<e-mail removed>", text)
    return text if not CYR.search(text) else re.sub(r"[^\s\"'`/\\]*[\u0400-\u04ff][^\s\"'`/\\]*", "<non-English name>", text)


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True).stdout


def tree(repo, commit, paths):
    """All files under the given paths at a commit: {path: bytes}."""
    if not paths:
        return {}
    with tarfile.open(fileobj=io.BytesIO(git(repo, "archive", "--format=tar", commit, *paths))) as t:
        return {m.name: t.extractfile(m).read() for m in t if m.isfile()}


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


HEAD = re.compile(r"^#{2,3} (?:\d{4}-\d\d-\d\d-([a-z][A-Za-z0-9.-]*)|([a-z][a-z0-9-]*-\d{3}[a-z0-9-]*))(?=[:, ]|$)")
BOLD = re.compile(r"^\*\*([a-z][a-z0-9-]*-\d{3}(?:-[a-z0-9]+)?)\b")


# Headings of the same rank as the step's own heading that still belong to the step.
CONTINUES = {"Before the attempt"}
# Runs that sit in the folder of one experiment but belong to another step of the journal.
OTHER_STEP = {"20261205T133122Z-comodgsmoke-942794479833": "comod-002", "20261205T133449Z-comodg-b1f88f361563": "comod-002",
              "20261215T071947Z-expandmanifest-1317f32f78e3": "voiceinv-001"}


def journal_blocks(text):
    """Collect every part of a journal that belongs to a step, wherever it stands."""
    out, cur, depth = {}, None, 0
    for line in text.splitlines():
        m = HEAD.match(line) or BOLD.match(line)
        level = len(re.match(r"#*", line)[0]) if re.match(r"#+ ", line) else 0
        if level and m:
            depth = level
        elif level and level <= depth and line.lstrip("# ") not in CONTINUES:
            cur = None  # a heading of the same or a higher rank that names no step ends the step
        if m:
            cur = next(g for g in m.groups() if g)
            out.setdefault(cur, []).append("")
        if cur:
            out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def section(text, start):
    """One '## ' section whose title starts with the given words."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("## " + start):
            j = next((k for k in range(i + 1, len(lines)) if lines[k].startswith("## ")), len(lines))
            return "\n".join(lines[i:j]).strip()
    raise SystemExit(f"section not found: {start}")


def dates(rec, note):
    m = re.search(r"\d{4}-\d\d-\d\d", rec["evidence"][0] if rec["project"] in ("snip", "periodic-table") and rec["evidence"] else note)
    return m.group(0) if m else ""


def main():
    ap = argparse.ArgumentParser()
    for a in ("snip", "pts", "pharmakon", "voice", "bsd"):
        ap.add_argument("--" + a, required=True)
    ap.add_argument("--snip-commit", required=True)
    a = ap.parse_args()
    COMMIT["snip"] = a.snip_commit
    repo = {"snip": a.snip, "periodic-table": a.pts, "pharmakon": a.pharmakon, "blind-signal-discovery": a.bsd}

    def show(p, f, commit=""):
        return git(repo[p], "show", f"{commit or COMMIT[p]}:{f}").decode("utf-8")
    journal = {p: show(p, "docs/research_journal.md") for p in ("snip", "periodic-table")}
    jr = {p: journal_blocks(t) for p, t in journal.items()}
    notes = show("pharmakon", "docs/DEV_NOTE_MATH_AUDIT_FIXES.md")
    voice = (Path(a.voice) / "README_voice_research.md").read_text(encoding="utf-8")
    records = catalog.load()
    links = catalog.related(records)
    private = tomllib.loads((ROOT / "local" / "closed.toml").read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in records}
    later = {}  # a closed entry may name a later commit of its project in local/closed.toml

    def snip(commit):
        if commit not in later:
            text = show("snip", "docs/research_journal.md", commit)
            later[commit] = text, journal_blocks(text), show("snip", "docs/what_is_known.md", commit).splitlines()
        return later[commit]

    for rec in records:
        p, src, rows, own = rec["project"], "", [], {}
        page = base = ROOT / rec["project"] / rec["id"]
        if rec["closed"]:
            own, base = private[rec["id"]], ROOT / "local" / "closed" / rec["project"] / rec["id"]
        name = own.get("journal", rec["id"])
        rec["source"], ev = own.get("source", rec["source"]), own.get("evidence", rec["evidence"])
        if p in jr:
            at = own.get("commit") or COMMIT[p]
            if p == "snip":
                journal[p], jr[p], known = snip(at)
            ids = [name] + ([name + "-erratum-1"] if name + "-erratum-1" in jr[p] else []) + own.get("with", [])
            extra = {"live-001": ["ladder-diag-001"], "ladder-005": ["live2-taps"], "pulse-003": ["pulse-002"]}.get(rec["id"], [])
            body = [jr[p][i] for i in ids + extra]
            note = "\n\n---\n\n".join(body)
            data = tree(repo[p], at, ["experiments/" + e for e in ev])
            for run in {m for f in data for m in re.findall(r"/runs/([^/]+)/", f)}:
                if run in journal[p] and run not in note and run not in OTHER_STEP and run not in own.get("named_elsewhere", []):
                    raise SystemExit(f"{p}/{rec['id']}: the journal mentions run {run}, but not in the part taken for this step")
            src = ", `docs/research_journal.md`" if p != "snip" else ""
            if p == "snip":
                rows = [r for r in known if r.startswith("|") and re.search(rf"\| (?:AK )?{re.escape(name)}(?![\w-])", r)]
        elif p == "pharmakon":
            kind, ref = rec["source"].split(":", 1)
            if kind == "NOTE":
                note, src = section(notes, ref + "."), f", `docs/DEV_NOTE_MATH_AUDIT_FIXES.md`, note {ref}"
            elif kind == "FILE":
                note, src = show(p, ref), f", `{ref}`"
            else:
                note, src = section(voice, ref), ", voice research notes (never under version control)"
            if rec["id"] == "hybrid-comb-cut":
                note = "\n\n".join(section(voice, s) for s in ("Hybrid (", "Hybrid per bin", "Hybrid sweep", "Hybrid oracle"))
            if rec["id"] == "tracker-v2":
                note += "\n\n" + section(voice, "Diagnosis:")
            if rec["id"] == "fitted-detector-test":
                note = section(voice, "Fitted weights") + "\n\n" + note
            pub = [e for e in ev if "/" in e]
            data = tree(repo[p], COMMIT[p], pub)
            data |= {e: (Path(a.voice) / e).read_bytes() for e in ev if "/" not in e}
        else:
            docs = rec["source"].split()
            note = "\n\n---\n\n".join(show(p, d) for d in docs)
            if rec["id"].startswith("v0"):
                first = ev[0]
                note = show(p, f"results/{first}/report.md") + "\n\n---\n\n" + note
            data = tree(repo[p], COMMIT[p], ["results/" + e for e in ev] + docs)
            src = ", " + ", ".join(f"`{d}`" for d in docs)
        rec["date"] = rec.get("date") or dates(rec, (src or "") + " " + note)
        if p == "pharmakon":  # the numbered notes carry no dates of their own
            if kind != "VOICE":
                rec["date"] = "November to December 2026"
            elif not rec["date"]:
                rec["date"] = "2026-11-23"  # the date in the title of the voice notes
        if rec["id"].startswith("v0"):
            rec["date"] = git(repo[p], "log", "--format=%as", COMMIT[p], "--", "results/" + ev[0]).decode().split()[-1]
        omitted, n = [], 0
        for path, blob in sorted(data.items()):
            if Path(path).suffix.lower() not in TEXT and Path(path).name not in ("DECODING_STARTED",) or len(blob) > (LIMIT_PUBLIC if p == "blind-signal-discovery" else LIMIT):
                omitted.append((clean(path), len(blob)))
                continue
            try:
                text = blob.decode("utf-8-sig")
            except UnicodeDecodeError:
                omitted.append((clean(path), len(blob)))
                continue
            short = re.sub(r"^(experiments|results)/", "", path)
            write(base / "files" / short, clean(text))
            n += 1
        write(base / "record.md", "> Copied word for word from the source project. Only local paths, e-mail addresses "
              "and non-English names were hidden, and links to files that are not here were turned into plain text.\n\n" + clean(note) + "".join("\n\n" + clean(r) for r in rows))
        write(page / "README.md", pages.card(rec, n, omitted, src, None if "never under" in src else COMMIT[p], [by_id[i] for i in sorted(links[rec["id"]])]))
        rec["files"] = n

    for p in NAME:
        for f in (ROOT / p).rglob("*.md"):
            unlink(f)
    write(ROOT / "INDEX.md", pages.index(records))
    write(ROOT / "VERDICTS.md", pages.by_verdict(records))
    write(ROOT / "catalogue.html", pages.html(records))
    readme = ROOT / "README.md"
    write(readme, pages.fill_counts(readme.read_text(encoding="utf-8"), records))
    for p in NAME:
        print(p, sum(r["project"] == p for r in records), "records,", sum(r["files"] for r in records if r["project"] == p), "files")


if __name__ == "__main__":
    main()
