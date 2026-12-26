[Index](../../INDEX.md) / Periodic Table of Sound / Finding the beat

# Second candidate for the beat rule

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not hold up** | no gain | 2026-11-12 | `pulse-003` |

## What was tried

Improve the first candidate (v1) with an occupancy check, a ratio test and support from multiples, then test on a new set.

## What happened

The occupancy check cost 31 to 72 beats and the ratio classes overlapped. Version 2 scored 188 of 200, the same as version 1.

## What it taught us

Five extra hits on development signals became zero on independent ones.

## What stays open

The known errors are kept as tests that are expected to fail.

## In the comic

[Story 16](../../comic/stories/16_beat.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 17
- Source: Periodic Table of Sound, commit `c63aac6`, `docs/research_journal.md`
- Terms: [glossary](../../docs/GLOSSARY.md)
