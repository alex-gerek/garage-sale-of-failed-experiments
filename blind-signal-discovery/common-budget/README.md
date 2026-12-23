[Index](../../INDEX.md) / Blind Signal Discovery / The missed event

# Both versions at one alarm budget

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not hold up** | criterion not met | 2026-11-27 | `common-budget` |

## What was tried

Compare the original and the slower estimate on fresh data.

## What happened

Weak bursts: 33 against 34 of 300. Weak chirps fell from 187 to 160, while strong bursts rose from 264 to 289.

## What it taught us

The early gain did not repeat on the question chosen in advance.

## What stays open

The original stays the default. This does not prove the two are equal.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 21
- Source: Blind Signal Discovery, commit `eecee02`, `docs/COMMON_BUDGET_COMPARISON_FINDINGS_2026-11-27.md`, `docs/common_budget_comparison_protocol_2026-11-27.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>7 files not copied because of size or type</summary>

They stay in the source project.

- `results/common_budget_comparison/20261127T114754Z_eefa4de6/calibration_raw_features.json` (2.0 MB)
- `results/common_budget_comparison/20261127T114754Z_eefa4de6/candidates.json` (4.3 MB)
- `results/common_budget_comparison/20261127T114754Z_eefa4de6/common_budget_counts.png` (0.0 MB)
- `results/common_budget_comparison/20261127T114754Z_eefa4de6/heldout_noise.json` (5.6 MB)
- `results/common_budget_comparison/20261127T114754Z_eefa4de6/heldout_signals.json` (2.5 MB)
- `results/common_budget_comparison/20261127T114754Z_eefa4de6/signal_groups.png` (0.1 MB)
- `results/common_budget_comparison/20261127T114754Z_eefa4de6/signal_groups_initial_labels.png` (0.1 MB)

</details>
