[Index](../../INDEX.md) / Snip / Background and repetition

# Low-rank background (RPCA)

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | 2026-11-29 | `stage1-011` |

## What was tried

Split the middle band into a low-rank part (music) and a sparse part (voice) with an own solver.

## What happened

6.1 and 9.2 dB more voice left than the existing method on the main set, at two settings. On the other sets it was worse as well.

## What it taught us

Count the patterns. The low-rank part needed 124 or 261 of them, so it was not a small set, and voice ended up in the music part.

## What stays open

Closed for this basis only.

## In the comic

[Story 11](../../comic/stories/11_sieves.md): the comic and the full explanation.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
