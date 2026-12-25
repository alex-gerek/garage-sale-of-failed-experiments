[Index](../../INDEX.md) / Periodic Table of Sound / Voice hidden in other stems

# Leaks written where the target is loud

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | not adopted | 2026-11-26 | `leak-003` |

## What was tried

Write the test leaks the way a separator leaves them.

## What happened

No estimator passed. At -30 dB the weighted one read about -85 dB, and the simple one was 8 dB too low on one leak type.

## What it taught us

Only a realistic test exposed the size of the error.

## What stays open

An estimator that is local in time and frequency.

## In the comic

[Story 10](../../comic/stories/10_witness.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 6
- Source: Periodic Table of Sound, commit `c63aac6`, `docs/research_journal.md`
- Terms: [glossary](../../docs/GLOSSARY.md)
