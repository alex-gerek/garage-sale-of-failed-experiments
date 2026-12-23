[Index](../../INDEX.md) / Periodic Table of Sound / Joins in generated audio

# Hear a join from the background

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | 2026-11-26 | `seam-001` |

## What was tried

Look for sudden changes in the background sound, an idea borrowed from Blind Signal Discovery.

## What happened

The false-alarm rate was as promised, but the best score found only 45.3 % of the bandwidth joins (target 80 %), 1 of 95 noise joins and 1 of 95 tilt joins.

## What it taught us

Live background moves more than the joins did. A calibrated detector can still be blind.

## What stays open

Larger joins and a studio reference.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 11
- Source: Periodic Table of Sound, commit `c63aac6`, `docs/research_journal.md`
- Terms: [glossary](../../docs/GLOSSARY.md)
