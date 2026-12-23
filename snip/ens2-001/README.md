[Index](../../INDEX.md) / Snip / Models and training

# Average two trained models

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | no gain | 2026-12-12 | `ens2-001` |

## What was tried

Average the masks of two models trained from different seeds.

## What happened

SI-SDR rose by about 0.14 dB, but the voice left rose by 0.24 and 0.13 dB, and group limits broke.

## What it taught us

One number improved while the main task got worse.

## What stays open

The cause of the extra voice is not established.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
