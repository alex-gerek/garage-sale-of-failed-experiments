[Index](../../INDEX.md) / Snip / Hand-made cues for the voice

# Brightness slope as a voice cue

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | closed | 2026-11-29 | `stage1-005` |

## What was tried

Use the high-frequency slope of the first voice estimate to decide which middle-band sound belongs to the voice.

## What happened

The validity check failed: a dark tone under noise 30 dB quieter already read as voice-like. An exploratory check gave AUC 0.47, no better than chance.

## What it taught us

Quiet broadband noise can make a synth look like a voice to this measure.

## What stays open

Only tracked partials would avoid the noise floor; not planned.

## In the comic

[Story 15](../../comic/stories/15_costume.md): the comic and the full explanation.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
