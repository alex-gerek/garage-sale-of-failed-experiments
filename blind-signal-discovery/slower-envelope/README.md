[Index](../../INDEX.md) / Blind Signal Discovery / The missed event

# A slower background estimate

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | trade-off, not adopted | 2026-11-27 | `slower-envelope` |

## What was tried

Follow the background over about one second.

## What happened

The event's raw score doubled, but its threshold rose by half too, and the event stayed missed. Alarms on steady noise rose from 5 to 8 of 600.

## What it taught us

A higher score means nothing until it is compared with its own new threshold.

## What stays open

An independent comparison, below.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 57
- Source: Blind Signal Discovery, commit `eecee02`, `docs/TEMPORAL_ENVELOPE_PILOT_FINDINGS_2026-11-27.md`, `docs/temporal_envelope_pilot_protocol_2026-11-27.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>16 files not copied because of size or type</summary>

They stay in the source project.

- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/H1/calibration_raw_features.json` (0.3 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/H1/input_provenance.json` (0.4 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/L1/calibration_raw_features.json` (0.3 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/L1/input_provenance.json` (0.4 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9101/candidates.json` (0.6 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9101/evaluation.json` (1.2 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9101/tracking_proxy.json` (0.7 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9102/candidates.json` (0.7 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9102/evaluation.json` (1.2 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9102/tracking_proxy.json` (0.7 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9103/candidates.json` (0.5 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9103/evaluation.json` (1.2 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_9103/tracking_proxy.json` (0.7 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/synthetic_comparison.png` (0.1 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/tracking_proxy.png` (0.1 MB)
- `results/temporal_envelope_pilot/20261127T101745Z_0fdf2942/tradeoff_counts.png` (0.1 MB)

</details>
