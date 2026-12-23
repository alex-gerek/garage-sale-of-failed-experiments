[Index](../../INDEX.md) / Blind Signal Discovery / Two close tones

# Trust peaks that last

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | not a valid test | 2026-11-28 | `peak-persistence` |

## What was tried

Accept a pair of peaks if it stays for several frames.

## What happened

Lasting pairs also appeared in 12 of 12 noise maps, and one wrong pair held for five frames.

## What it taught us

Overlapping frames repeat the same mistake, so lasting is not proof.

## What stays open

A test with independent controls.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 14
- Source: Blind Signal Discovery, commit `eecee02`, `docs/TEMPORAL_PEAK_PERSISTENCE_FINDINGS_2026-11-28.md`, `docs/temporal_peak_persistence_protocol_2026-11-28.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>5 files not copied because of size or type</summary>

They stay in the source project.

- `results/temporal_peak_persistence/20261128T135237Z_633a21cf/frame_counts.csv` (0.3 MB)
- `results/temporal_peak_persistence/20261128T135237Z_633a21cf/pair_frequencies.csv` (11.3 MB)
- `results/temporal_peak_persistence/20261128T135237Z_633a21cf/records.json.gz` (5.3 MB)
- `results/temporal_peak_persistence/20261128T135237Z_633a21cf/run_length_distributions.png` (0.1 MB)
- `results/temporal_peak_persistence/20261128T135237Z_633a21cf/temporal_examples.png` (0.2 MB)

</details>
