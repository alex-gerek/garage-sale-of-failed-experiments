[Index](../../INDEX.md) / Snip / Hand-made cues for the voice

# Common motion with the pitch taken from the mix

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | failed the screen | 2026-12-07 | `gmix-001` |

## What was tried

Repeat the common-motion idea with a pitch estimated from the mix, as a correction of the working mask.

## What happened

Relative gain -0.0028 against a bar of 0.05. More than half of the frames called voiced in the mix (54 %) were not voiced in the voice itself.

## What it taught us

The motion feature was defined in only 0.9 % of the cells, and the pitch read from the mix often disagreed with the voice.

## What stays open

The share of each link in the failure is not established.

## Related experiments

- [Harmonics that move together](../../pharmakon/coherent-fm/README.md): did not work

## In the comic

[Story 23](../../comic/stories/23_ear.md): the comic and the full explanation.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
