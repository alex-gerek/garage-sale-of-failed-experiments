[Index](../../INDEX.md) / PHARMAKON / Mastering chain

# One phase shift for kick and bass

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | replaced | November to December 2026 | `legacy-sub-sync` |

## What was tried

Shift or flip only the low part of the bass so that it lines up with the kick.

## What happened

On 30 synthetic runs the sub level fell by 0.45 dB on average and by 1.17 dB at worst.

## What it taught us

Moving only the low band can cut a deep notch near 100 Hz, where it meets the untouched part.

## What stays open

A guarded correction per kick showed no degradation in 54 scenarios.

## In the comic

[Story 24](../../comic/stories/24_handshake.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 6
- Source: PHARMAKON, commit `d3c2c09`, `research/death_in_the_club/EXPERIMENT_REPORT.md`
- Terms: [glossary](../../docs/GLOSSARY.md)
