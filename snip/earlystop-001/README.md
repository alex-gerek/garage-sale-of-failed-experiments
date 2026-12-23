[Index](../../INDEX.md) / Snip / Models and training

# Stop training early

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | failed | 2026-12-08 | `earlystop-001` |

## What was tried

Use the checkpoint with the lowest held-out mask error instead of the last one.

## What happened

It left more voice (+0.86 and +0.76 dB) and lost a little SI-SDR on both outputs.

## What it taught us

A lower error on the mask did not mean better separation.

## What stays open

Other rules for choosing a checkpoint.

## In the comic

[Story 2](../../comic/stories/02_compass.md): the comic and the full explanation.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
