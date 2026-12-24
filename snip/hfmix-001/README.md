[Index](../../INDEX.md) / Snip / Harmonic fill

# Harmonic fill with an estimated pitch

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | quality failed | 2026-12-19 | `hfmix-001` |

## What was tried

Move whole harmonics into the vocals, with pitch and voicing estimated from Snip's own vocals.

## What happened

Voice left fell by 11.4 to 11.6 dB on the two main sets, but the instrumental lost 2.6 to 3.1 dB SI-SDR and music in the vocals rose by 5.6 to 6.6 dB.

## What it taught us

A harmonic is shared by several instruments. Taking all of it takes them too.

## What stays open

A softer rule, tested in softfill-001.

## Related experiments

- [True pitch on top of Snip](../../snip/ceiling-002-harmonic/README.md): helped, but not safely
- [A softer harmonic fill](../../snip/softfill-001/README.md): helped, but not safely

## In the comic

[Story 7](../../comic/stories/07_pitch.md): the comic and the full explanation.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
