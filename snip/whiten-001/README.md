[Index](../../INDEX.md) / Snip / Models and training

# Whiten the inputs

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | harm | 2026-12-19 | `whiten-001` |

## What was tried

Remove the strong redundancy between the model's inputs before training.

## What happened

Training error fell by 11 to 12 %, but held-out error rose by 31.8 and 29.8 %.

## What it taught us

The model fitted its training songs better and new songs worse. A better training score was no comfort.

## What stays open

One map and one setting; the learning rate was not retuned.

## Related experiments

- [Is natural-gradient training worth building?](../../snip/natgrad-001/README.md): did not work

## In the comic

[Story 3](../../comic/stories/03_iron.md): the comic and the full explanation.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
