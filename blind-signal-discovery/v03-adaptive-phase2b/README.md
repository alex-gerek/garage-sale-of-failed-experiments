[Index](../../INDEX.md) / Blind Signal Discovery / Early versions

# The second adaptive design

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | criteria failed | 2026-11-24 | `v03-adaptive-phase2b` |

## What was tried

Relearn in stages and watch for slow signals and glitches separately.

## What happened

Three of seven criteria failed. No clean chirp was recovered after the change, and two of three known recordings were missed.

## What it taught us

An outdated reference kept calling clean noise a glitch.

## What stays open

A corrected version accepted 5 of 10 chirps in the original report, but 3 of 10 in a later replay, where earlier signals had got into the calibration. Results on real data have not been recomputed (see the erratum in the evidence folder).

## In the comic

[Story 20](../../comic/stories/20_watchman.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 12
- Source: Blind Signal Discovery, commit `eecee02`, `docs/AUDIT_ERRATUM_47a5475.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>6 files not copied because of size or type</summary>

They stay in the source project.

- `results/v03_phase2b/figures/fig01_staged_causal_recovery_500win.png` (0.2 MB)
- `results/v03_phase2b/figures/fig02_persistent_matrix_streamA_vs_streamB.png` (0.1 MB)
- `results/v03_phase2b/figures/fig03_cross_coherence_five_regimes.png` (0.1 MB)
- `results/v03_phase2b/figures/fig04_ligo_o1o2_orthogonal_diagnostics.png` (0.1 MB)
- `results/v03_phase2b_corrected/figures/fig01_corrected_recovery_and_glitch_sync.png` (0.2 MB)
- `results/v03_phase2b_corrected/figures/fig02_before_vs_after_corrections.png` (0.1 MB)

</details>
