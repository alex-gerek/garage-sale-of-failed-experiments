# Architecture

## The idea

Three layers, each with one job:

1. **Sources.** The four projects at fixed commits. They are only read.
2. **Catalogue.** `catalog/*.toml`, one entry per experiment. This is the only place where our own summaries are written.
3. **Pages.** Generated from the first two by `tools/build.py`.

A fact is therefore written once. If a page is wrong, the catalogue entry is corrected and the pages are built again.

## Where things are

| Path | What it is | Edited by hand |
|---|---|---|
| `catalog/<project>.toml` | Title, theme, verdict, summary and evidence of each experiment | yes |
| `README.md`, `LESSONS.md`, `AGENTS.md`, `docs/` | Written pages | yes, except the count table in the README |
| `comic/` | The comic: concept, items and scripts. It may be funny, but its facts follow the records | yes |
| `tools/` | `catalog.py` loads and validates, `build.py` collects, `pages.py` lays out, `check.py` tests, `comic_art.py` draws, `story_pages.py` makes the story pages, `book.py` makes the book | yes |
| `<project>/<id>/README.md` | The plain page | no |
| `<project>/<id>/record.md` | The original record, word for word (not for Snip) | no |
| `<project>/<id>/files/` | Code, settings, logs and results (not for Snip) | no |
| `INDEX.md`, `VERDICTS.md`, `catalogue.html` | Three ways in: by project, by verdict, by search | no |

## Fields of an entry

| Field | Meaning |
|---|---|
| `id` | The name used in the source project. For PHARMAKON and Blind Signal Discovery, a short name given here. |
| `title`, `theme` | What it is about, in plain words |
| `verdict` | One of `no`, `mixed`, `faded`, `unanswered`, explained in the README |
| `status` | The outcome in the words of the source project, shortened |
| `tried`, `result`, `lesson`, `open` | The four parts of the page |
| `source` | Where the record is, if it is not a research journal |
| `evidence` | Folders or files copied from the source |
| `closed`, `date` | For Snip only: the record is not published, so the date stands here |
| `comic` | Number of the story in the comic, if there is one |

Naming another experiment by its id in any text links the two pages automatically.

## Decisions

- **Snip is closed, and so is PHARMAKON PRO.** Snip has only its page here: no record, no code, no commit. The full copies are in the folder `local/`, which git ignores. They are used to check our numbers, and `tools/check.py` fails if closed names or files appear in the archive.
- **The copies are complete, not links.** The archive must stay readable if a source project moves or is rewritten.
- **Files over 1 MB are listed, not copied** (0.3 MB for Blind Signal Discovery, which is public at the fixed commit).
- **The book is not stored here.** `book.py` makes a PDF and an EPUB of ten stories each (volume 1 or 2) from the same files. The finished books belong to a release.
- **Verdict and status are separate.** The status belongs to the source project. The verdict is ours, so that four projects can be compared.
- **No outside software for the archive.** The tools need only Python 3.11 or later and git. Only `book.py` needs more: Edge or Chrome, Pillow, pypdf and OpenCV. `catalogue.html` is one file and works without a connection.
