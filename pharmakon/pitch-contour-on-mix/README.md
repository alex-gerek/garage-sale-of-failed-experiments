[Index](../../INDEX.md) / PHARMAKON / Splitting a mix into stems

# Follow the pitch of the voice in the mix

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | not shipped | November to December 2026 | `pitch-contour-on-mix` |

## What was tried

Track the main melody and cut out its harmonics.

## What happened

Vocals -13.0 dB against -8.4 dB for the existing split. With the true pitch it reached -3.3 dB, but the tracker was right in only 30 % of voiced frames.

## What it taught us

The model was sound; the tracker followed synth leads.

## What stays open

Finding the voice's pitch in a mix.

## In the comic

[Story 6](../../comic/stories/06_hunter.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- Source: PHARMAKON, commit `d3c2c09`, `docs/DEV_NOTE_MATH_AUDIT_FIXES.md`, note 38
- Terms: [glossary](../../docs/GLOSSARY.md)
