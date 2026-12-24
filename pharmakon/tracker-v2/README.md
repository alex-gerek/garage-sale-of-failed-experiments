[Index](../../INDEX.md) / PHARMAKON / Cutting the voice out by its pitch

# A better pitch tracker

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | no winner | 2026-11-23 | `tracker-v2` |

## What was tried

Track on the separated vocal, use another algorithm, or accept only frames where two trackers agree.

## What happened

Pitch accuracy rose from 0.402 to 0.523, but Other still lost about 2 dB. The careful version lost 0.9 dB.

## What it taught us

The pitch was already good enough. The loss came from cutting where nobody sang.

## What stays open

Deciding when the voice sings.

## In the comic

[Story 6](../../comic/stories/06_hunter.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 3
- Source: PHARMAKON, voice research notes (never under version control)
- Terms: [glossary](../../docs/GLOSSARY.md)
