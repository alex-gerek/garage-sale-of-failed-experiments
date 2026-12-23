[Index](../../INDEX.md) / Blind Signal Discovery / Learning the background safely

# The background learned the signal

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | cause found, repair open | 2026-11-27 | `adaptive-contamination` |

## What was tried

Replay the adaptive case and trace what entered its calibration.

## What happened

Four injected signals entered the background sample. The threshold rose to 163.8 and six later signals were missed. With clean noise in their place it fell to 1.66 and five of six came back.

## What it taught us

A detector that learns from its own stream can learn to ignore what it looks for.

## What stays open

A practical admission rule.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 48
- Source: Blind Signal Discovery, commit `eecee02`, `docs/ADAPTIVE_ADMISSION_TRACE_FINDINGS_2026-11-27.md`, `docs/adaptive_admission_trace_protocol_2026-11-27.md`, `docs/HISTORICAL_ADAPTIVE_REPLAY_FINDINGS_2026-11-26.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>4 files not copied because of size or type</summary>

They stay in the source project.

- `results/adaptive_admission_trace/20261127T141606Z_ba44d7f3/baseline/windows.json` (1.3 MB)
- `results/adaptive_admission_trace/20261127T141606Z_ba44d7f3/without_earlier_four_injections/windows.json` (1.3 MB)
- `results/historical_adaptive_followup/20261126T164211Z_dd2ea691/baseline/windows.json` (1.3 MB)
- `results/historical_adaptive_followup/20261126T164211Z_dd2ea691/without_earlier_four_injections/windows.json` (1.3 MB)

</details>
