[Index](../../INDEX.md) / Blind Signal Discovery / Early versions

# Relearn the background after a change

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | criteria failed | 2026-11-24 | `v03-adaptive-phase2` |

## What was tried

Recalibrate automatically when the noise changes.

## What happened

Three of six criteria failed: surviving false alarms 2.17 % against 1.5 %, chirps after recovery 80 % against 90 %, and 4.97 % against 2.0 % on real data.

## What it taught us

Being available again is not the same as working as well as before.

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

- `results/v03_phase2/figures/fig01_abrupt_recovery_timeline.png` (0.2 MB)
- `results/v03_phase2/figures/fig02_persistent_absorption_audit.png` (0.1 MB)
- `results/v03_phase2/figures/fig03_ligo_o1o2_phase1_vs_phase2.png` (0.1 MB)

</details>
