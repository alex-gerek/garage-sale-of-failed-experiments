[Index](../../INDEX.md) / Snip / Background and repetition

# Four remedies for Snip's loss of clean voice

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | no arm passed | 2026-11-30 | `stage1-019` |

## What was tried

Try four small changes to the way the background is estimated and to the lowest band.

## What happened

The best change of the estimate gained 0.5 dB, another gained nothing, and a guard never acted on a real voice. The change of the lowest band helped most sets, but one song lost 1.02 dB against a limit of 1.0 dB.

## What it taught us

Small repairs did not remove a loss that came from the voice repeating itself.

## What stays open

The lowest band got its own steps, stage1-020 and stage1-021.

## Related experiments

- [Lower crossover with a kick guard](../../snip/stage1-020/README.md): helped, but not safely
- [Voice register and the low crossover](../../snip/stage1-021/README.md): did not hold up

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
