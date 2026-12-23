[Index](../../INDEX.md) / Snip / Models and training

# Does any such corrector transfer to new songs?

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | closed in this form | 2026-12-16 | `ctxcorr-002` |

## What was tried

Repeat inside one pool, leaving one group out at a time, to remove the mismatch.

## What happened

Still worse: errors 1.30 times larger without context and 1.6 times larger with it.

## What it taught us

The failure to transfer did not need the mismatch to appear.

## What stays open

Smaller or regularised correctors, tried next.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
