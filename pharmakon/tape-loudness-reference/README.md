[Index](../../INDEX.md) / PHARMAKON / Mastering chain

# Same loudness before the tape stage

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | November to December 2026 | `tape-loudness-reference` |

## What was tried

Bring every track to the same loudness before saturation so that all are treated alike.

## What happened

The spread of distortion between tracks grew from 7.8 to about 11 dB. One track with very high peaks made the difference.

## What it taught us

Saturation reacts to peaks, not to average loudness.

## What stays open

Aligning a robust peak instead worked and was adopted.

## In the comic

[Story 18](../../comic/stories/18_start.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- Source: PHARMAKON, commit `d3c2c09`, `docs/DEV_NOTE_MATH_AUDIT_FIXES.md`, note 18
- Terms: [glossary](../../docs/GLOSSARY.md)
