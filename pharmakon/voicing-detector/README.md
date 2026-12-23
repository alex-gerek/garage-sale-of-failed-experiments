[Index](../../INDEX.md) / PHARMAKON / Cutting the voice out by its pitch

# Decide when the voice sings

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | no winner | 2026-11-23 | `voicing-detector` |

## What was tried

Test 33 rules and combinations that keep only the sung frames.

## What happened

The safe ones removed 0.1 to 0.4 points of leakage. Those that removed more made Other worse on most tracks.

## What it taught us

Per-frame features could not separate a voice from an instrument with clean harmonics.

## What stays open

The headroom is real: a perfect frame choice would gain 1.28 dB.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 3
- Source: PHARMAKON, voice research notes (never under version control)
- Terms: [glossary](../../docs/GLOSSARY.md)
