[Index](../../INDEX.md) / Snip / Models and training

# Training with quieter voices

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | harm | 2026-12-27 | `quiettrain-001` |

## What was tried

Replace a part of the training examples by versions in which the voice is much quieter.

## What happened

The training error on these examples fell. On singers the network had never heard, a quiet voice gained less than we had asked, and on one set more voice stayed in the music.

## What it taught us

A lower error on the new training examples did not bring the gain we needed on new singers.

## What stays open

This is a result about this one replacement, not about training with quiet voices in general.

## Evidence

The original record and the code belong to a closed part of the project and are not published. Performance figures and technical settings are left out on purpose. We compared this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
