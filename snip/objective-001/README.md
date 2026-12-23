[Index](../../INDEX.md) / Snip / Models and training

# Train on the finished sound

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | criterion not met | 2026-12-06 | `objective-001` |

## What was tried

Train through the full synthesis path instead of cell by cell.

## What happened

+0.07 dB instrumental SI-SDR on one set and -0.02 dB on the other.

## What it taught us

Changing the training target alone did not help at this recipe and budget.

## What stays open

The loss was still falling at the end, so a longer budget is untested.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
