[Index](../../INDEX.md) / Blind Signal Discovery / Learning the background safely

# Combined search after a noise change

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | open limitation | 2026-11-26 | `post-shift-union` |

## What was tried

Check the combined detector on noise alone after the background has changed.

## What happened

It raised an alarm on 127 of 127 noise windows; one of its parts alone raised none.

## What it taught us

One part with an old reference spoiled the whole combination.

## What stays open

Not repaired.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 64
- Source: Blind Signal Discovery, commit `eecee02`, `docs/HISTORICAL_ADAPTIVE_REPLAY_FINDINGS_2026-11-26.md`, `docs/CURRENT_LIMITATIONS.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>11 files not copied because of size or type</summary>

They stay in the source project.

- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/abrupt_step_500win/windows.json` (1.3 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/adaptive_recovery.png` (0.1 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/drifting_1.0_to_1.4x__40s_slow_chirp/windows.json` (0.3 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/drifting_1.0_to_1.4x__80s_multitone_comb/windows.json` (0.4 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/drifting_1.0_to_1.4x__80s_sinusoid/windows.json` (0.4 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/glitch_storm_120win/windows.json` (0.7 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/stationary__40s_slow_chirp/windows.json` (0.3 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/stationary__80s_multitone_comb/windows.json` (0.4 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/stationary__80s_sinusoid/windows.json` (0.4 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/stationary_null_200win/windows.json` (0.5 MB)
- `results/historical_adaptive_replay/20261126T163629Z_75c7a756/transient_chirps_stationary/windows.json` (0.4 MB)

</details>
