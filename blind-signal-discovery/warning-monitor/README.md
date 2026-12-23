[Index](../../INDEX.md) / Blind Signal Discovery / Learning the background safely

# Warn when the noise changes

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | screens failed | 2026-11-27 | `warning-monitor` |

## What was tried

Add a monitor that only warns and never changes a result.

## What happened

It caught both kinds of change at once, but it also warned on stable noise in 2 of 5 runs.

## What it taught us

A wanted steady tone and an unwanted hum gave identical warnings.

## What stays open

Kept as an annotation, not as an automatic gate.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 147
- Source: Blind Signal Discovery, commit `eecee02`, `docs/REGIME_WARNING_MONITOR_FINDINGS_2026-11-27.md`, `docs/regime_warning_monitor_protocol_2026-11-27.md`, `docs/WARNING_IMPACT_CONTROL_FINDINGS_2026-11-27.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>75 files not copied because of size or type</summary>

They stay in the source project.

- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/level_step/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/level_step/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/persistent_signal/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/persistent_signal/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/persistent_signal/search_measurements.json` (4.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/repeated_transients/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/repeated_transients/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/repeated_transients/search_measurements.json` (0.3 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/sparse_transients/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/sparse_transients/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/spectral_line/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/spectral_line/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/spectral_line/search_measurements.json` (4.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/stable/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20101/stable/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/level_step/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/level_step/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/persistent_signal/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/persistent_signal/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/persistent_signal/search_measurements.json` (4.1 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/repeated_transients/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/repeated_transients/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/sparse_transients/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/sparse_transients/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/spectral_line/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/spectral_line/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/spectral_line/search_measurements.json` (4.1 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/stable/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20102/stable/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/level_step/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/level_step/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/persistent_signal/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/persistent_signal/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/persistent_signal/search_measurements.json` (4.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/repeated_transients/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/repeated_transients/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/repeated_transients/search_measurements.json` (0.3 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/sparse_transients/input_features.json` (0.6 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/sparse_transients/monitor_assessments.json` (0.5 MB)
- `results/regime_warning_monitor/20261127T173116Z_9d6affa3/20103/spectral_line/input_features.json` (0.6 MB)
- and 35 more

</details>
