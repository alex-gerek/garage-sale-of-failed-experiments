[Index](../../INDEX.md) / Snip / Models and training

# One sealed test, missed narrowly

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | not confirmed | 2026-12-03 | `clean-pool-001-test` |

## What was tried

Open the sealed test set once for the frozen model.

## What happened

Eight of nine bars passed. The worst song family lost 0.561 dB SI-SDR against a limit of 0.5 dB, so the model was not used.

## What it taught us

A limit set in advance counts even when it is missed narrowly.

## What stays open

How much of the narrow miss was chance is not known.

## Related experiments

- [Training shares and looped music](../../snip/clean-pool-001-phase2/README.md): did not work

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
