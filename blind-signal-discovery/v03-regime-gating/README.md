[Index](../../INDEX.md) / Blind Signal Discovery / Early versions

# Skip the time when the noise changes

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | harmful side effect | 2026-11-24 | `v03-regime-gating` |

## What was tried

Exclude stretches where the background looks unstable.

## What happened

It calmed noise storms, but detection of a steady 80-second tone fell from 100 to 30 %, and to 10 % in the other mode.

## What it taught us

A guard against changing noise also threw away long signals.

## What stays open

Produced by code from before the audit; the numbers have not been recomputed (see the erratum in the evidence folder).

## In the comic

[Story 20](../../comic/stories/20_watchman.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 5
- Source: Blind Signal Discovery, commit `eecee02`, `docs/AUDIT_ERRATUM_47a5475.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>3 files not copied because of size or type</summary>

They stay in the source project.

- `results/v03_phase1/figures/fig01_synthetic_regime_detection.png` (0.2 MB)
- `results/v03_phase1/figures/fig02_signal_absorption_risk.png` (0.1 MB)
- `results/v03_phase1/figures/fig03_ligo_o1o2_regime_gating.png` (0.1 MB)

</details>
