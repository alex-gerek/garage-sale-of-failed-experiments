[Index](../../INDEX.md) / Snip / Models and training

# Recalibrate a timid mask

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | no useful gain | 2026-12-21 | `maskcal-001` |

## What was tried

The mask avoids extreme values, so fit one curve per band to stretch it.

## What happened

The fitted curves were almost straight lines (slopes 0.95 to 1.00), and the finished sound of five test excerpts barely changed. That narrow check passed, but the full product test was not run, because its failure was clearly predictable.

## What it taught us

The mask orders the cells of a frame only weakly, and stretching its values cannot repair the order.

## What stays open

Why the order of cells is weak is not established.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
