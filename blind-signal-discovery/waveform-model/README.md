[Index](../../INDEX.md) / Blind Signal Discovery / Two close tones

# Fit the waveform directly

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **No answer** | small study, no decision rule | 2026-11-28 | `waveform-model` |

## What was tried

Fit one-tone and two-tone models to the raw waveform.

## What happened

Four of five two-tone cases were found within 0.1 Hz; a weak one was fitted at 85.93 and 406.30 Hz. The two-tone model also fitted noise better.

## What it taught us

A richer model always fits better. That alone does not mean there are two tones.

## What stays open

An admission rule, tried next. Onset and envelope were known in advance.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 18
- Source: Blind Signal Discovery, commit `eecee02`, `docs/WAVEFORM_MODEL_SMOKE_FINDINGS_2026-11-28.md`, `docs/waveform_model_smoke_protocol_2026-11-28.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>11 files not copied because of size or type</summary>

They stay in the source project.

- `results/waveform_model_smoke/20261128T153849Z_f9604231/b00_noise_0_0_1.npz` (0.1 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/b00_two_0.5_0_1.npz` (0.1 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/b00_two_0_0_0.5.npz` (0.1 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/b00_two_0_0_1.npz` (0.1 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/b04_two_0.5_0_0.5.npz` (0.1 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/b05_two_0_0_0.25.npz` (0.1 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/b09_noise_0_0_1.npz` (0.1 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/b09_one_0_0_1.npz` (0.1 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/background_weights.npz` (0.0 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/waveform_fit_and_residual_comparisons.png` (0.6 MB)
- `results/waveform_model_smoke/20261128T153849Z_f9604231/waveform_smoke_summary.png` (0.1 MB)

</details>
