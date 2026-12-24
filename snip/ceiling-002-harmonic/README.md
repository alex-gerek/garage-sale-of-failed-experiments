[Index](../../INDEX.md) / Snip / Harmonic fill

# True pitch on top of Snip

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | criterion not met | 2026-12-04 | `ceiling-002-harmonic` |

## What was tried

Refine Snip's mask with the true pitch of the voice.

## What happened

The required +1.0 dB SI-SDR on both sets was not reached. Filling the harmonics cut the voice left by about 16 to 17 dB, but the instrumental SI-SDR fell or stayed level.

## What it taught us

Perfect pitch tells where the voice is, not how much of a shared cell belongs to it.

## What stays open

The leak reduction led to hfmix-001.

## Related experiments

- [Harmonic fill with an estimated pitch](../../snip/hfmix-001/README.md): helped, but not safely

## In the comic

[Story 7](../../comic/stories/07_pitch.md): the comic and the full explanation.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
