[Index](../../INDEX.md) / Snip / Hand-made cues for the voice

# Consonants and breath against drums

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | closed in this form | 2026-11-29 | `stage1-006` |

## What was tried

Classify high-band cells by duration, attack, decay, flatness and formant peak.

## What happened

AUC 0.70 against a gate of 0.80. Used as a mask, it left 2.9 dB more voice in the high band.

## What it taught us

Some information is there, but a classifier that counts every cell equally is the wrong way to use it.

## What stays open

Other ways of using the same information were not tested.

## In the comic

[Story 15](../../comic/stories/15_costume.md): the comic and the full explanation.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
