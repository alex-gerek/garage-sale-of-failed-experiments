[Index](../../INDEX.md) / Snip / Models and training

# Two wider models that decide together

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | not eligible | 2026-12-28 | `widepair-001` |

## What was tried

Take two existing wider networks, trained alike from different random starts, and use the mean of their decisions.

## What happened

On the excerpts where the first one had failed before, the pair still let too much music into the voice. By our rule the test stopped there.

## What it taught us

The mean of these two models did not remove the weakness on these excerpts.

## What stays open

The longer test was not run. The result does not say that every pair must fail.

## Evidence

The original record and the code belong to a closed part of the project and are not published. Performance figures and technical settings are left out on purpose. We compared this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
