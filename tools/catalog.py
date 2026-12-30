"""Load and validate the catalogue: one TOML file per project, one entry per experiment."""
import re, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = {"snip": "Snip", "pharmakon": "PHARMAKON",
            "blind-signal-discovery": "Blind Signal Discovery", "periodic-table": "Periodic Table of Sound"}
VERDICTS = {
    "no": ("Did not work", "It missed its target, made things worse or changed nothing useful."),
    "mixed": ("Helped, but not safely", "Something improved, but another measure, song or case got worse or broke a limit."),
    "faded": ("Did not hold up", "It looked good at first and failed on new, real or more honest data."),
    "unanswered": ("No answer", "The experiment could not decide its question. This says nothing against the idea."),
}
TEXTS = ("title", "theme", "status", "tried", "result", "lesson", "open")
FIELDS = {"id", "comic", "verdict", "source", "evidence", "date", "closed", "plain", *TEXTS}


def load():
    records, seen = [], set()
    for project in PROJECTS:
        for r in tomllib.loads((ROOT / "catalog" / f"{project}.toml").read_text(encoding="utf-8"))["experiment"]:
            where = f"{project}/{r.get('id')}"
            if set(r) - FIELDS:
                raise SystemExit(f"{where}: unknown fields {set(r) - FIELDS}")
            for k in TEXTS:
                if not r.get(k, "").strip():
                    raise SystemExit(f"{where}: empty field '{k}'")
            if r["verdict"] not in VERDICTS:
                raise SystemExit(f"{where}: unknown verdict '{r['verdict']}'")
            if r["id"] in seen:
                raise SystemExit(f"{where}: duplicate id")
            seen.add(r["id"])
            if r.get("closed") and ("evidence" in r or "source" in r or not r.get("date")):
                raise SystemExit(f"{where}: a closed entry has a date, but no source and no evidence")
            records.append({"source": "", "evidence": [], "closed": False, **r, "project": project})
    return records


def related(records):
    """Experiments that name each other in their texts, in both directions."""
    ids = {r["id"] for r in records}
    out = {i: set() for i in ids}
    for r in records:
        text = " ".join(r[k] for k in ("tried", "result", "lesson", "open"))
        for i in re.findall(r"\b[a-z][a-z0-9-]*-\d{3}(?:-[a-z0-9]+)?\b", text):
            if i in ids and i != r["id"]:
                out[r["id"]].add(i)
                out[i].add(r["id"])
    return out
