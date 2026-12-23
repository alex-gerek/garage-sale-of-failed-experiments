> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## 18. Tape stage calibrated operating level — `tape_ref_peak_dbfs` (default **None** = legacy)

**Problem (measured on 8 real tracks).** The tape stage's nonlinear residual on music (= tape(x) − its linear small-signal response, i.e. intermodulation + harmonics; measured with `tape(εx)/ε` as the linear reference) is −30…−38 dB (1.3–3 %) and is set by the source level, not by any PHARMAKON setting: each −6 dB of input → ≈ −10 dB residual. The worst case is the acoustic guitar track (Neon waltz, peak 0.1 dBFS: −30 dB, 3 %) — exactly the material where dirt is most audible.

**First attempt rejected by measurement.** Aligning the mix to a reference *loudness* before the saturator (`tape_ref_lufs`, kept as an option) widened the track-to-track spread of distortion from 7.8 to ~11 dB: the saturator reacts to instantaneous amplitude, and high-crest material gets its peaks pushed further into saturation.

**Fix.** Align a robust *peak* — the 99.9th percentile of `max(|L|,|R|)` — to `tape_ref_peak_dbfs` before the saturator and restore the gain after it (like aligning a tape machine to 0 VU). Gain clipped to −24…+12 dB. With the parameter absent the stage is bit-identical to before (asserted).

**Sweep (8 tracks, `bench/results/tape_ref_peak_sweep.json`; LUFS sweep: `tape_ref_sweep.json`):**

| Reference peak | Residual median [range] | Track-to-track spread | PLR median |
|---|---|---|---|
| none (current) | −35.5 [−37.8…−30.0] dB | 7.8 dB | 9.67 |
| −3 dBFS | −28.8 dB | 1.3 dB | 8.67 |
| −6 dBFS | −34.0 dB | 1.5 dB | 9.43 |
| −9 dBFS | −39.2 dB | 1.6 dB | 9.89 |
| **−12 dBFS** | **−44.2 [−44.5…−43.1] dB** | **1.4 dB** | **10.16** |

At −12 dBFS **every** track has less distortion than the best track today (worst −43.1 vs best −37.8 dB) **and** more dynamics (PLR higher on 8/8) — strict improvement on both defects (Pareto). The amount of saturation is now controlled by `tape_drive`, not by the source.

**Full bench (`bench/results/20261109_tape_pk12/`), V2_CAL_DEEMPH vs + `tape_ref_peak_dbfs=-12`:** chain THD −33.2 → −43.2 dB, SMPTE IMD −24.2 → −33.3 dB, aliasing −59.4 → −66.8 dB, PLR median 9.52 → 10.37, crest 11.19 → 12.80 dB; resonances, sharpness (+0.01), presence/brilliance/air unchanged (air +0.34 → +0.24 dB).

**Tests:** `tests/test_tape_calibration.py` (uncalibrated: +9 dB input → > 8 dB more distortion; calibrated: < 0.5 dB difference; parameter off → bit-identical; on → output level restored within 1 dB).

**Proposed default chain (owner decision):** `antidote_v2`, `deharsh_calibrated`, `tape_deemphasis`, `tape_ref_peak_dbfs = -12`.
