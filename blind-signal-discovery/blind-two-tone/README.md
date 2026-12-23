[Index](../../INDEX.md) / Blind Signal Discovery / Two close tones

# Estimate both frequencies blindly

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | exploratory, not adopted | 2026-11-27 | `blind-two-tone` |

## What was tried

Compare four settings with longer windows and peak picking.

## What happened

The best setting found 97 of 432 pairs. At a gap of 2 Hz it was 5 of 72, and at 1 Hz none.

## What it taught us

In this sweep, the few close successes had equal loudness and favourable positions on the frequency grid. A later matched test (matched-gap2) found exceptions, so neither is a requirement.

## What stays open

Fresh data that change one factor at a time.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 31
- Source: Blind Signal Discovery, commit `eecee02`, `docs/BLIND_TWO_TONE_EXPLORATORY_FINDINGS_2026-11-27.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>6 files not copied because of size or type</summary>

They stay in the source project.

- `results/blind_two_tone_exploratory/20261127T192047Z_f279641e/anomaly_calibration_raw.json.gz` (5.4 MB)
- `results/blind_two_tone_exploratory/20261127T192047Z_f279641e/correct_pairs_by_gap.png` (0.1 MB)
- `results/blind_two_tone_exploratory/20261127T192047Z_f279641e/evaluation.json.gz` (20.8 MB)
- `results/blind_two_tone_exploratory/20261127T192047Z_f279641e/pair_calibration_records.json.gz` (9.5 MB)
- `results/blind_two_tone_exploratory/20261127T192047Z_f279641e/pair_claim_summary.png` (0.1 MB)
- `results/blind_two_tone_exploratory/20261127T192047Z_f279641e/source_snapshot.zip` (0.1 MB)

</details>
