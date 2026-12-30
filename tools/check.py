"""Check the repository: privacy, language, links, completeness. Exit code 1 on any problem."""
import re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import catalog, comic_art, pages, story_pages  # noqa: E402

BAD = {
    "non-English letters": re.compile("[\u0400-\u04ff]"),
    "local path": re.compile(r"(?<![A-Za-z])[A-Za-z]:[\\/]+(?![\\/\s])\w|(?<![\w.:/<>-])/(?:mnt|home|Users|media|Volumes)/\w"
                             r"|(?<![\\\w])(?:\\\\){1,2}[\w.-]+\\{1,2}[\w$]|Users[\\/]+User", re.I),
    "e-mail address": re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}"),
    "key or token": re.compile(r"\bgh[pousr]_\w{20,}|github_pat_\w+|\bsk-[A-Za-z0-9_-]{20,}|\bAKIA[0-9A-Z]{16}\b|-----BEGIN [A-Z ]*PRIVATE KEY|\bhf_[A-Za-z]{20,}|\bAIza[\w-]{30,}"),
}
CLOSED = re.compile(r"github\.com[/:][\w.-]+/(?!(?:garage-sale-of-failed-experiments|PHARMAKON|blind-signal-discovery|periodic-table-of-sound)(?![\w-]))[\w.-]+", re.I)
SNIP_COMMIT = re.compile(r"Snip[^\n]{0,40}commit `|Snip `[0-9a-f]{7}")
AUDIO = {".wav", ".flac", ".mp3", ".ogg", ".m4a", ".npz", ".npy", ".pkl", ".zip", ".bundle"}
problems = Counter()
shown = []


def bad(kind, where):
    problems[kind] += 1
    if problems[kind] <= 8:
        shown.append(f"{kind}: {where}")


NUM = re.compile(r"(?:(?<![\w.)%])[-+\u2212])?\d+(?:\.\d+)?")
# Numbers worked out from the record, each checked by hand.
DERIVED = {
    "quick-leakage-fixes": {"0.3"},  # from -3.4 to -3.7 dB
    "leak-001": {"8"},  # chance level from -47 to -39 dB
    # Differences, so that the levels of the closed product are not shown.
    "stage1-002": {"7.0", "5.1"}, "stage1-003": {"3.1", "2.0"}, "stage1-011": {"6.1", "9.2"},
    "stage1-006": {"2.9"}, "ceiling-001-nmf": {"1.4", "5.1"},
}


def value(n):
    return float(n.replace("\u2212", "-"))


def supported(n, have):
    """Does a number of the record round to n? With a sign the sign must match; "fell by 0.5" is compared by size."""
    pool = have if n[0] in "-+\u2212" else {abs(h) for h in have}
    return any(abs(h - value(n)) <= 0.5 * 10 ** -len(n.partition(".")[2]) + 1e-9 for h in pool)


def unsupported(r, base):
    """Numbers of our summary that are not in the record. Words such as "rose" are not checked."""
    plain = lambda t: re.sub(r"(?<=\d)[ ,\u202f\u00a0](?=\d{3}\b)", "", t)
    source = (base / "record.md").read_text(encoding="utf-8")
    have = {value(n) for n in NUM.findall(source) + NUM.findall(plain(source))}
    text = " ".join(r[k] for k in ("title", "tried", "result", "lesson", "open", "status"))
    ours = NUM.findall(plain(re.sub(r"\b[a-z][a-z0-9-]*-\d{3}\b", "", text)))  # names of steps are not numbers
    return [n for n in ours if not supported(n, have) and n not in DERIVED.get(r["id"], {})]


def main():
    files = [f for f in ROOT.rglob("*") if f.is_file() and f.relative_to(ROOT).parts[0] not in (".git", "local") and "__pycache__" not in f.parts]
    # Names and terms that would give closed work away. The list itself is closed.
    words = ROOT / "local" / "secret_words.txt"
    secret = re.compile("|".join(w for w in words.read_text(encoding="utf-8").splitlines() if w)) if words.is_file() else None
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        if f.suffix.lower() in AUDIO:
            bad("audio or binary data", rel)
        own = rel in ("tools/check.py", "tools/build.py", "tools/test_tools.py")
        text = f.read_text(encoding="utf-8")
        for kind, pat in BAD.items():
            if "@" not in text and kind == "e-mail address":
                continue
            m = pat.search(rel) or (None if own else pat.search(text))
            if m:
                bad(kind, f"{rel}: {m.group(0)[:60]!r}")
        m = None if own else CLOSED.search(text) or SNIP_COMMIT.search(text)
        if m:
            bad("points to a closed repository", f"{rel}: {m.group(0)[:60]!r}")
        m = secret and (secret.search(rel) or secret.search(text))
        if m:
            bad("closed detail", f"{rel}: {m.group(0)[:40]!r}")
        if f.suffix == ".md" and "](" in text:
            for link in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", text) + (re.findall(r'(?:href|src)="([^"]+)"', text) if f.parent == ROOT else []):
                target = link.partition("#")[0]
                if target and "://" not in target and not (f.parent / target).exists():
                    bad("link that leads nowhere", f"{rel} -> {link}")

    records, unproven = catalog.load(), 0
    index = (ROOT / "INDEX.md").read_text(encoding="utf-8")
    for r in records:
        base = ROOT / r["project"] / r["id"]
        if r["closed"] and [f for f in base.rglob("*") if f.is_file()] != [base / "README.md"]:
            bad("closed entry with more than its page", r["id"])
        for name in ("README.md",) if r["closed"] else ("README.md", "record.md"):
            if not (base / name).is_file() or (base / name).stat().st_size < 400:
                bad("missing or empty record", f"{r['project']}/{r['id']}/{name}")
        if index.count(f"({r['project']}/{r['id']}/README.md)") != 1:
            bad("not in the index exactly once", r["id"])
        page = base / "README.md"
        if page.is_file() and not all(r[k] in page.read_text(encoding="utf-8") for k in ("tried", "title", "status")):
            bad("page older than the catalogue, run tools/build.py", r["id"])
        if r.get("plain") and re.search(r"\d", " ".join(r[k] for k in ("title", "status", "tried", "result", "lesson", "open"))):
            bad("number on a page without numbers", r["id"])
        proof = ROOT / "local" / "closed" / r["project"] / r["id"] if r["closed"] else base
        if not (proof / "record.md").is_file():
            unproven += 1
            continue
        if page.is_file() and re.search(r"\bNone$|`None`", page.read_text(encoding="utf-8"), re.M):
            bad("empty value on a page", r["id"])
        for n in unsupported(r, proof):
            bad("number not found in the record", f"{r['id']}: {n}")
        for k in ("title", "tried", "result", "lesson", "open"):
            if re.search(r"\b(dead|useless|impossible|proves? that)\b", r[k], re.I) and "not dead" not in r[k]:
                bad("wording too strong for one experiment", f"{r['id']}.{k}")
    keys = Counter((r["project"], r["id"]) for r in records)
    for k, n in keys.items():
        if n > 1:
            bad("duplicate", str(k))
    for p in {r["project"] for r in records}:
        for d in (ROOT / p).iterdir():
            if (p, d.name) not in keys:
                bad("folder without a catalogue entry", f"{p}/{d.name}")

    own_pages = [ROOT / n for n in ("README.md", "INDEX.md", "VERDICTS.md", "LESSONS.md", "AGENTS.md")] + sorted((ROOT / "docs").glob("*.md")) + sorted((ROOT / "comic").rglob("*.md")) + sorted((ROOT / "articles").glob("*.md")) + [ROOT / r["project"] / r["id"] / "README.md" for r in records]
    for page in own_pages:
        text = page.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
            if not link.startswith("http") and not (page.parent / link).exists():
                bad("broken link", f"{page.relative_to(ROOT).as_posix()} -> {link}")

    for name, story in comic_art.STORIES.items():
        if comic_art.render(story) != (ROOT / "comic" / "stories" / f"{name}.svg").read_text(encoding="utf-8"):
            bad("comic strip is out of date, run tools/comic_art.py", name)
    for f in story_pages.STORIES.glob("*.md"):
        if not f.with_suffix(".html").is_file() or f.with_suffix(".html").read_text(encoding="utf-8") != story_pages.page(f):
            bad("story page is out of date, run tools/story_pages.py", f.stem)
    if pages.html(records).rstrip() != (ROOT / "catalogue.html").read_text(encoding="utf-8").rstrip():
        bad("catalogue.html is out of date, run tools/build.py", "catalogue.html")

    print(f"{len(files)} files, {sum(f.stat().st_size for f in files) / 1e6:.1f} MB, {len(records)} experiments,",
          ", ".join(f"{p} {n}" for p, n in sorted(Counter(r["project"] for r in records).items())))
    if unproven or not secret:
        print(f"NOTE: without the local folder, {unproven} closed entries and the secret words were not checked")
    print("\n".join(shown))
    print("OK" if not problems else f"PROBLEMS: {dict(problems)}")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
