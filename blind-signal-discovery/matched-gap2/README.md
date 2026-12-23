[Index](../../INDEX.md) / Blind Signal Discovery / Two close tones

# What decides success at 2 Hz

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | mostly unresolved | 2026-11-28 | `matched-gap2` |

## What was tried

Change grid position, phase, loudness and noise one at a time in 216 matched cases.

## What happened

24 correct pairs, 5 wrong pairs and 187 cases without an answer.

## What it taught us

In 141 of those 187 the averaged spectrum had no second peak. In 100 of the 141, at least one single moment still showed two, so averaging can hide a pair.

## What stays open

That count used the true frequencies afterwards, so it is not yet a method. Twelve shared base cases are not 216 independent ones.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 29
- Source: Blind Signal Discovery, commit `eecee02`, `docs/MATCHED_GAP2_FINDINGS_2026-11-28.md`, `docs/MATCHED_GAP2_DIAGNOSIS_2026-11-28.md`, `docs/matched_gap2_protocol_2026-11-28.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>7 files not copied because of size or type</summary>

They stay in the source project.

- `results/matched_gap2/20261128T115035Z_bf957291/calibration_raw.json.gz` (5.4 MB)
- `results/matched_gap2/20261128T115035Z_bf957291/evaluation.json.gz` (15.7 MB)
- `results/matched_gap2/20261128T115035Z_bf957291/matched_gap2_successes.png` (0.2 MB)
- `results/matched_gap2/20261128T115035Z_bf957291/pair_calibration.json.gz` (9.8 MB)
- `results/matched_gap2_diagnosis/20261128T130736Z_b2471926/diagnosis.json` (0.4 MB)
- `results/matched_gap2_diagnosis/20261128T130736Z_b2471926/frame_versus_mean.png` (0.1 MB)
- `results/matched_gap2_diagnosis/20261128T130736Z_b2471926/representative_profiles.png` (0.3 MB)

</details>
