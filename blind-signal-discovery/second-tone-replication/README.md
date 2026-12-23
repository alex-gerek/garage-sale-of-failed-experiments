[Index](../../INDEX.md) / Blind Signal Discovery / Two close tones

# Repeat the calibration three times

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not hold up** | not stable enough | 2026-11-28 | `second-tone-replication` |

## What was tried

Repeat the threshold on three independent sets and compare decisions.

## What happened

The three thresholds (11.27, 12.83 and 12.35) changed 12 of 108 decisions, and each accepted 1 to 4 wrong pairs.

## What it taught us

A lower threshold adds right and wrong pairs together.

## What stays open

All rules accepted two almost identical frequencies as a pair.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 33
- Source: Blind Signal Discovery, commit `eecee02`, `docs/SECOND_TONE_CALIBRATION_REPLICATION_FINDINGS_2026-11-28.md`, `docs/second_tone_calibration_replication_protocol_2026-11-28.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>9 files not copied because of size or type</summary>

They stay in the source project.

- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/background_weights.npz` (0.0 MB)
- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/calibration.json.gz` (0.7 MB)
- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/calibration_thresholds_and_recovery.png` (0.1 MB)
- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/calibration_thresholds_and_recovery_first_render.png` (0.1 MB)
- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/production_source_snapshot.zip` (0.1 MB)
- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/records.json.gz` (1.1 MB)
- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/records.jsonl` (6.4 MB)
- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/shared_control_false_claims.png` (0.1 MB)
- `results/second_tone_calibration_replication/20261128T182920Z_8651376b/shared_control_false_claims_first_render.png` (0.1 MB)

</details>
