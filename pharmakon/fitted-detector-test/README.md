[Index](../../INDEX.md) / PHARMAKON / Cutting the voice out by its pitch

# A trained detector on unseen songs

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not hold up** | not confirmed | 2026-11-24 | `fitted-detector-test` |

## What was tried

Train a small model to say where a cut helps, freeze it and run it once on three test songs.

## What happened

Mean change -0.02 dB; one song lost 0.26 dB. On development songs it had gained 0.16 dB.

## What it taught us

These short songs had little voice to remove, so the test showed mainly the cost of false cuts.

## What stays open

A later, stronger detector is frozen and waits for its own test; it is not counted as a failure.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 3
- Source: PHARMAKON, voice research notes (never under version control)
- Terms: [glossary](../../docs/GLOSSARY.md)
