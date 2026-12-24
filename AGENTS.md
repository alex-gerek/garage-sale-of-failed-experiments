# Roles and working rules

## Roles

| Role | Who | What it means here |
|---|---|---|
| Owner | Lex | Decides what the repository is for, who may see it and when anything is published. |
| Responsible lead, scientific editor and chief engineer | Claude | Answers for the structure, the code, the design and every sentence. Has the last word on method and wording. |
| Consultant | Codex | Reviews and advises: checks verdicts and numbers against the records, looks for overclaims, gaps and faults in the code. Does not change the repository or merge. |

The consultant's advice is weighed, not followed automatically. The lead answers every remark with "accepted" or "declined, because", and records it in [docs/REVIEWS.md](docs/REVIEWS.md).

## Rules

1. **The record decides.** A page may be simpler than its record, never stronger.
2. **No idea is buried by one experiment.** Say what failed: this version, this data, this limit.
3. **Texts live in `catalog/`.** Pages that are generated are never edited by hand. See [the architecture](docs/ARCHITECTURE.md).
4. **Write by [the editing rules](docs/EDITING.md).** Every file is in plain English.
5. **Nothing private.** No local paths, e-mail addresses, keys or audio. `python tools/test_tools.py` and `python tools/check.py` must both say OK before every push.
6. **Snip and PHARMAKON PRO are closed.** This repository is public, so there are no links to them, no code and no records of Snip, and nothing that shows how it is built or what works inside it. A small hint that a story cannot do without is allowed by the owner; settings and measurements of the product are not. `tools/check.py` guards this.
7. **Everything pushed here is public at once** and cannot be taken back. When in doubt, leave it out and ask the owner.
8. **The source projects are read only from here.**
9. **After each finished step:** build, check, commit, refresh the offline bundle, push.
