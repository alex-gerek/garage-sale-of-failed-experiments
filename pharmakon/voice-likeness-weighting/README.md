[Index](../../INDEX.md) / PHARMAKON / Cutting the voice out by its pitch

# Favour voice-like sound before tracking

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | 2026-11-23 | `voice-likeness-weighting` |

## What was tried

Weight the spectrum by stereo centre and clarity before the pitch search.

## What happened

Pitch accuracy went from 0.402 to 0.393.

## What it taught us

The low harmonics decide the search, and the weights hardly touched them.

## What stays open

Nothing further here.

## In the comic

[Story 6](../../comic/stories/06_hunter.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 1
- Source: PHARMAKON, voice research notes (never under version control)
- Terms: [glossary](../../docs/GLOSSARY.md)
