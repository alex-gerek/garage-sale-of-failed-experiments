[Index](../../INDEX.md) / Snip / Models and training

# First model trained on live voices

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | gate failed | 2026-12-01 | `clean-pool-001-phase1` |

## What was tried

Train the same small network on openly licensed live voices.

## What happened

The averages on real songs improved, but the instrumental under the owner's voice lost 0.71 dB against a limit of 0.2 dB.

## What it taught us

A good average can hide one voice that gets worse.

## What stays open

The cause was studied in the next steps.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
