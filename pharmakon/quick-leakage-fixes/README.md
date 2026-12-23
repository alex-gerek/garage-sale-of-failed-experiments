[Index](../../INDEX.md) / PHARMAKON / Splitting a mix into stems

# Two quick fixes for the leaking voice

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | November to December 2026 | `quick-leakage-fixes` |

## What was tried

Subtract the full vocal from the rest, or make the vocal mask stricter.

## What happened

The first cost 0.3 dB for one point less voice. The second lowered the purity of the vocals from 19 to 16 %.

## What it taught us

A mask cannot be sharpened into knowing what a voice is.

## What stays open

The pitch line, below.

## Evidence

- [Full original record](record.md)
- Source: PHARMAKON, commit `d3c2c09`, `docs/DEV_NOTE_MATH_AUDIT_FIXES.md`, note 41
- Terms: [glossary](../../docs/GLOSSARY.md)
