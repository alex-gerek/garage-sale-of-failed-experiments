[Index](../../INDEX.md) / Periodic Table of Sound / Voice hidden in other stems

# Full tracks and weighted frames

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not hold up** | not adopted | 2026-11-26 | `leak-002` |

## What was tried

Use whole songs, and also give loud drum hits less weight.

## What happened

Whole songs improved the limit to -30 dB. The weighted version passed every test, yet read -92.5 dB where the simple one read -23.9 dB.

## What it taught us

The test leak was spread evenly, and the weighted version hardly listens at loud drum hits, where real leakage may sit. It was refused although the written rule allowed it.

## What stays open

A more realistic test leak, tried next.

## In the comic

[Story 10](../../comic/stories/10_witness.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 6
- Source: Periodic Table of Sound, commit `c63aac6`, `docs/research_journal.md`
- Terms: [glossary](../../docs/GLOSSARY.md)
