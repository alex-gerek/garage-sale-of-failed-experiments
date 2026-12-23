[Index](../../INDEX.md) / Snip / Models and training

# Is natural-gradient training worth building?

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | not pursued | 2026-12-19 | `natgrad-001` |

## What was tried

Measure, before building it, whether a smarter training direction has room to help.

## What happened

Early in training the exact direction promised a little more than the working one. The cheap approximation was not faithful enough (0.61 to 0.68, needed 0.7), and one exact step would take about 0.6 of the computation of a whole training.

## What it taught us

The advantage of the exact direction was lost in the version cheap enough to use.

## What stays open

No model was trained this way, so the idea itself stays open. Its input finding led to whiten-001.

## Related experiments

- [Whiten the inputs](../../snip/whiten-001/README.md): did not work

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
