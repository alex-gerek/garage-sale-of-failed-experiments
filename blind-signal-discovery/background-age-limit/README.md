[Index](../../INDEX.md) / Blind Signal Discovery / Learning the background safely

# Let the background expire

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | no usable rule | 2026-11-27 | `background-age-limit` |

## What was tried

Discard the learned background after a fixed age or when the state is known to change.

## What happened

Age alone missed an unannounced change. After relearning, late target signals in the line-noise case were found in 0 of 15 cases.

## What it taught us

A fresh calibration can be available and still blind.

## What stays open

The tested limit of 2,400 seconds is not validated.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 120
- Source: Blind Signal Discovery, commit `eecee02`, `docs/BACKGROUND_LIFETIME_FINDINGS_2026-11-27.md`, `docs/background_lifetime_protocol_2026-11-27.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>39 files not copied because of size or type</summary>

They stay in the source project.

- `results/background_lifetime/20261127T170612Z_189c239c/19101_announced_line/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_announced_line/measurements.json` (4.6 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_announced_line/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_calibration_intrusions/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_calibration_intrusions/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_repeated_signals/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_repeated_signals/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_stable/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_stable/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_unannounced_line/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_unannounced_line/measurements.json` (4.6 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19101_unannounced_line/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_announced_line/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_announced_line/measurements.json` (4.4 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_announced_line/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_calibration_intrusions/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_calibration_intrusions/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_repeated_signals/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_repeated_signals/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_stable/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_stable/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_unannounced_line/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_unannounced_line/measurements.json` (4.4 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19102_unannounced_line/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_announced_line/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_announced_line/measurements.json` (4.7 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_announced_line/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_calibration_intrusions/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_calibration_intrusions/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_repeated_signals/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_repeated_signals/measurements.json` (0.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_repeated_signals/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_stable/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_stable/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_unannounced_line/input_features.json` (0.5 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_unannounced_line/measurements.json` (4.7 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/19103_unannounced_line/timeline.json` (1.3 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/eligibility_timeline.png` (0.1 MB)
- `results/background_lifetime/20261127T170612Z_189c239c/replacement_contamination.png` (0.1 MB)

</details>
