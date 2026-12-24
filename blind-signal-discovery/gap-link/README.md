[Index](../../INDEX.md) / Blind Signal Discovery / The missed event

# Bridge short gaps in a signal

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | not adopted | 2026-11-27 | `gap-link` |

## What was tried

Join pieces of a signal separated by one empty frame.

## What happened

The event stayed missed. Found signals did not change (17 and 30 of 30), and noise alarms went from 6 to 7 of 600.

## What it taught us

The gap was not what kept the event below the threshold.

## What stays open

No threshold sweep should follow from this.

## In the comic

[Story 8](../../comic/stories/08_wave.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 56
- Source: Blind Signal Discovery, commit `eecee02`, `docs/GAP_NORMALIZER_CONTROL_FINDINGS_2026-11-27.md`, `docs/gap_normalizer_control_protocol_2026-11-27.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>7 files not copied because of size or type</summary>

They stay in the source project.

- `results/gap_normalizer_controls/20261127T095901Z_b912adbb/H1/input_provenance.json` (0.4 MB)
- `results/gap_normalizer_controls/20261127T095901Z_b912adbb/L1/input_provenance.json` (0.4 MB)
- `results/gap_normalizer_controls/20261127T095901Z_b912adbb/normalizer_inputs.json` (0.4 MB)
- `results/gap_normalizer_controls/20261127T095901Z_b912adbb/normalizer_records.csv` (0.3 MB)
- `results/gap_normalizer_controls/20261127T095901Z_b912adbb/normalizer_records.json` (1.0 MB)
- `results/gap_normalizer_controls/20261127T095901Z_b912adbb/normalizer_response.png` (0.2 MB)
- `results/gap_normalizer_controls/20261127T095901Z_b912adbb/real_gap_comparison.png` (0.0 MB)

</details>
