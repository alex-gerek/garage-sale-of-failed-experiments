[Index](../../INDEX.md) / Snip / Models and training

# More context or convolution in the small network

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | closed for this architecture | 2026-11-29 | `stage1-017` |

## What was tried

Add neighbouring frames, or a convolution over frequency, to the first own network.

## What happened

Neither beat the plain network (-0.20 and -0.12 dB). On the owner's live voice every model was worse than the existing mask on all 17 mixes.

## What it taught us

Neither upgrade helped, and all models harmed the one live voice they were tested on.

## What stays open

Whether other live singers would suffer too was not tested here.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
