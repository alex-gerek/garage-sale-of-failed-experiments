[Index](../../INDEX.md) / Periodic Table of Sound / Finding the beat

# Ladder v2: calibrated confirmation

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | not adopted | 2026-11-27 | `ladder-002` |

## What was tried

Replace the fixed sigma rule by a calibrated one, with smoothing against timing jitter.

## What happened

Coverage under jitter rose from 63.0 to 88.0 %, but the target was 90 %. False ladders on fresh negatives rose from 0 to 2 of 120.

## What it taught us

A large gain can still miss a target fixed in advance. The rule was respected.

## What stays open

The live check was not run on this version.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 14
- Source: Periodic Table of Sound, commit `c63aac6`, `docs/research_journal.md`
- Terms: [glossary](../../docs/GLOSSARY.md)
