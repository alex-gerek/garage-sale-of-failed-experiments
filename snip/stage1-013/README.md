[Index](../../INDEX.md) / Snip / Models and training

# Predict the voice from the whole spectrum

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | rejected in this form | 2026-11-29 | `stage1-013` |

## What was tried

Fit a ridge regression from 97 spectral features to the voice share of each middle band.

## What happened

Better ranking (AUC 0.710 and 0.629 against 0.651 and 0.590) but larger errors in value.

## What it taught us

A model can order cells better and still set the wrong levels.

## What stays open

Better calibration, tried next.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
