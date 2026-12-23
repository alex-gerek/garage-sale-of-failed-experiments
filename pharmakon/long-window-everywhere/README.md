[Index](../../INDEX.md) / PHARMAKON / Splitting a mix into stems

# The low-band window for the whole range

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | November to December 2026 | `long-window-everywhere` |

## What was tried

Use the long window that rescued the kick for all frequencies.

## What happened

Vocals scored -9.1 dB instead of -8.4 dB: consonants and short syllables were taken for drum hits.

## What it taught us

A setting that is right for the bass can be wrong for speech.

## What stays open

The long window stayed below 150 Hz only.

## Evidence

- [Full original record](record.md)
- Source: PHARMAKON, commit `d3c2c09`, `docs/DEV_NOTE_MATH_AUDIT_FIXES.md`, note 38
- Terms: [glossary](../../docs/GLOSSARY.md)
