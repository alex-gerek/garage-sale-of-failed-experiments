[Index](../../INDEX.md) / Snip / Models and training

# Logistic model anchored to the mask

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | gate failed | 2026-11-29 | `stage1-014` |

## What was tried

Correct the existing mask with a logistic model instead of replacing it.

## What happened

The ranking of cells improved on both sets (AUC 0.705 against 0.651, and 0.723 against 0.590), but one set needed 0.75. The predicted voice shares were less accurate on both (mean error 0.108 against 0.099, and 0.244 against 0.229).

## What it taught us

A better order of cells came with less accurate shares, so the gate failed on both sets.

## What stays open

The mask was not run in this step. One frozen follow-up, stage1-015, tested it.

## Related experiments

- [One frozen test of the logistic correction](../../snip/stage1-015/README.md): did not work

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
