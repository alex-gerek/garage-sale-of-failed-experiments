[Index](../../INDEX.md) / Snip / Background and repetition

# Low-rank background (RPCA)

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | 2026-11-29 | `stage1-011` |

## What was tried

Split the middle band into a low-rank part (music) and a sparse part (voice) with an own solver.

## What happened

6.1 and 9.2 dB more voice left than the existing method, at two settings.

## What it taught us

In these mixes the low-rank part was close to full rank, so the voice went into the music part.

## What stays open

Closed for this basis only.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
