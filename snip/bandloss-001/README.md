[Index](../../INDEX.md) / Snip / Models and training

# Extra weight on the band averages

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | closed in this form | 2026-12-09 | `bandloss-001` |

## What was tried

Double the weight of the band averages in the training error.

## What happened

+0.04 dB and +0.01 dB instrumental SI-SDR; the pattern inside the bands got worse.

## What it taught us

Telling the model to care more about an error did not make that error clearly smaller on new songs.

## What stays open

Only one weight was tested.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
