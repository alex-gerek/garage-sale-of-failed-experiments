[Index](../../INDEX.md) / Snip / Models and training

# A corrector trained on the model's own errors

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | failed | 2026-12-15 | `ctxcorr-001` |

## What was tried

Train a second model to fix the band averages, with and without 2 seconds of context.

## What happened

Band errors grew in every group (1.4 to 2.3 times), and the voice left rose by 1.9 to 5.1 dB.

## What it taught us

The error fell on the training songs and rose in every tested group of new songs.

## What stays open

Overfitting and a mismatch between two base models were not separated here.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
