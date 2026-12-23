[Index](../../INDEX.md) / Blind Signal Discovery / Two close tones

# When to believe in a second tone

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | limited, not adopted | 2026-11-28 | `second-tone-admission` |

## What was tried

Calibrate a threshold and test it on 268 fresh records.

## What happened

81 of 108 pairs accepted correctly and none wrongly, but only 10 of 36 when the second tone was four times weaker. One single tone was read as two.

## What it taught us

The approach works for clear pairs and fails on the hard ones that matter.

## What stays open

Unknown onset, other noise and real sensors.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 39
- Source: Blind Signal Discovery, commit `eecee02`, `docs/SECOND_TONE_ADMISSION_FINDINGS_2026-11-28.md`, `docs/second_tone_admission_protocol_2026-11-28.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>11 files not copied because of size or type</summary>

They stay in the source project.

- `results/second_tone_admission/20261128T174554Z_268b1ea1/background_weights.npz` (0.0 MB)
- `results/second_tone_admission/20261128T174554Z_268b1ea1/production_source_snapshot.zip` (0.1 MB)
- `results/second_tone_admission/20261128T174615Z_c392a32a/background_weights.npz` (0.0 MB)
- `results/second_tone_admission/20261128T174615Z_c392a32a/production_source_snapshot.zip` (0.1 MB)
- `results/second_tone_admission/20261128T174633Z_b1a16460/background_weights.npz` (0.0 MB)
- `results/second_tone_admission/20261128T174633Z_b1a16460/calibration.json.gz` (0.2 MB)
- `results/second_tone_admission/20261128T174633Z_b1a16460/production_source_snapshot.zip` (0.1 MB)
- `results/second_tone_admission/20261128T174633Z_b1a16460/records.json.gz` (0.6 MB)
- `results/second_tone_admission/20261128T174633Z_b1a16460/records.jsonl` (3.5 MB)
- `results/second_tone_admission/20261128T174633Z_b1a16460/second_tone_controls.png` (0.1 MB)
- `results/second_tone_admission/20261128T174633Z_b1a16460/second_tone_pair_results.png` (0.1 MB)

</details>
