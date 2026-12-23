> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# BSD v0.3 Phase 2 Scientific Report — AdaptiveRegimeManager

**Status:** Phase 2 Evaluated on Synthetic Benchmarks & Previously Examined O1/O2 Development Data ONLY
**Reserved O3 Holdout Status:** Strictly Untouched (`0` local files from `docs/v03_o3_holdout_manifest.json`)
**Frozen Baselines:** `v0.1` (`detector.py`) and `v0.2` (`detector_v2.py`, `vetoes.py`, `coincidence.py`) unmodified.

## 1. Executive Summary & Acceptance Criteria Audit

| Criterion | Status | Measured Result |
| :--- | :---: | :--- |
| **P2-AC1** | **FAIL** | T_recover=62 win (<=80), duty=80.0% (>=70%), surv_FAR=2.17% (<=1.5%), post_sig=EMPIRICAL_FINITE_SAMPLE |
| **P2-AC2** | **PASS** | 80s_sinusoid_loss=0.0% (<10%), 40s_chirp_loss=10.0% (<=15%) |
| **P2-AC3** | **FAIL** | stationary_chirps=100.0% (>=95%), post_recovery_chirps=80.0% (>=90%) |
| **P2-AC4** | **PASS** | transition_raw_preservation=100.0% (100% as UNCERTAIN_UNVALIDATED) |
| **P2-AC5** | **FAIL** | max_O1O2_surv_FAR=4.97% (<=2.0%), GW170818_H1_duty=71.6% (P1=53.6%), confirmed_events_preserved=True |
| **P2-AC6** | **PASS** | reserved_O3_files_locally=0 (strictly_untouched=True) |

## 2. Synthetic Benchmark Results (Causal Trailing & Offline Symmetric)

All excluded observation time is accounted for explicitly; excluded windows are never counted as successful noise rejection. `Stream A` preserves 100% of raw candidates including during transitions and recalibration warmup.

| Scenario | Policy | Mode | Duty Cycle | Excl. (hr) | Regimes | Recovery (win) | Full-Timeline FAR | Calibrated FAR | Stream A Sig Eff | Calibrated Sig Eff |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `stationary_baseline` | `transient` | `causal_trailing` | 91.7% | 0.011 | 1 | N/A | 0.83% | 0.91% | N/A | N/A |
| `stationary_baseline` | `transient` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 0.83% | 0.83% | N/A | N/A |
| `abrupt_step_300win` | `transient` | `causal_trailing` | 80.0% | 0.067 | 2 | 62 | 3.83% | 2.17% | 84.6% | 61.5% |
| `abrupt_step_300win` | `transient` | `offline_symmetric` | 80.0% | 0.067 | 2 | 62 | 3.83% | 2.17% | 84.6% | 61.5% |
| `transient_chirps_stationary` | `transient` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 1.00% | 1.00% | 100.0% | 100.0% |
| `transient_chirps_stationary` | `transient` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 1.00% | 1.00% | 100.0% | 100.0% |
| `boundary_4s_chirp` | `transient` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 0.00% | 0.00% | 100.0% | 100.0% |
| `boundary_4s_chirp` | `transient` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 0.00% | 0.00% | 100.0% | 100.0% |
| `boundary_4s_chirp` | `persistent` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 0.00% | 0.00% | 100.0% | 100.0% |
| `boundary_4s_chirp` | `persistent` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 0.00% | 0.00% | 100.0% | 100.0% |
| `boundary_12s_chirp` | `transient` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 3.42% | 3.42% | 100.0% | 100.0% |
| `boundary_12s_chirp` | `transient` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 3.42% | 3.42% | 100.0% | 100.0% |
| `boundary_12s_chirp` | `persistent` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 3.42% | 3.42% | 100.0% | 100.0% |
| `boundary_12s_chirp` | `persistent` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 3.42% | 3.42% | 100.0% | 100.0% |
| `slow_40s_chirp` | `transient` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 2.73% | 2.73% | 90.0% | 90.0% |
| `slow_40s_chirp` | `transient` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 2.73% | 2.73% | 90.0% | 90.0% |
| `slow_40s_chirp` | `persistent` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 2.73% | 2.73% | 90.0% | 90.0% |
| `slow_40s_chirp` | `persistent` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 2.73% | 2.73% | 90.0% | 90.0% |
| `persistent_80s_sinusoid` | `transient` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 0.00% | 0.00% | 100.0% | 100.0% |
| `persistent_80s_sinusoid` | `transient` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 0.00% | 0.00% | 100.0% | 100.0% |
| `persistent_80s_sinusoid` | `persistent` | `causal_trailing` | 100.0% | 0.000 | 1 | N/A | 0.00% | 0.00% | 100.0% | 100.0% |
| `persistent_80s_sinusoid` | `persistent` | `offline_symmetric` | 100.0% | 0.000 | 1 | N/A | 0.00% | 0.00% | 100.0% | 100.0% |
| `persistent_80s_multitone_comb` | `transient` | `causal_trailing` | 91.7% | 0.011 | 1 | N/A | 0.00% | 0.00% | 100.0% | 50.0% |
| `persistent_80s_multitone_comb` | `transient` | `offline_symmetric` | 50.0% | 0.067 | 1 | N/A | 0.00% | 0.00% | 100.0% | 25.0% |
| `persistent_80s_multitone_comb` | `persistent` | `causal_trailing` | 94.2% | 0.008 | 1 | N/A | 0.00% | 0.00% | 100.0% | 65.0% |
| `persistent_80s_multitone_comb` | `persistent` | `offline_symmetric` | 95.0% | 0.007 | 1 | N/A | 0.00% | 0.00% | 100.0% | 70.0% |
| `persistent_80s_broadband` | `transient` | `causal_trailing` | 50.0% | 0.067 | 1 | N/A | 2.00% | 0.00% | 10.0% | 5.0% |
| `persistent_80s_broadband` | `transient` | `offline_symmetric` | 50.0% | 0.067 | 2 | N/A | 2.00% | 0.00% | 10.0% | 0.0% |
| `persistent_80s_broadband` | `persistent` | `causal_trailing` | 84.2% | 0.021 | 1 | N/A | 2.00% | 1.05% | 10.0% | 5.0% |
| `persistent_80s_broadband` | `persistent` | `offline_symmetric` | 84.2% | 0.021 | 1 | N/A | 2.00% | 2.00% | 10.0% | 0.0% |

### 2.1 Honest Audit of the Spectral-Continuum Hypothesis & Broadband Persistent Signals

- **Narrowband & Slowly Evolving Signals (`80s sinusoid`, `40s slow chirp`):** High-resolution (`stft_nperseg=512`, `df = 2 Hz`) per-band and per-frame frequency-median continuum estimation completely eliminated narrowband tone absorption on the 80-s sinusoid (`0.0%` loss vs. `70–90%` in Phase 1) and held `40s slow chirp` loss to `10.0%`.
- **Multi-Tone Comb (`persistent_80s_multitone_comb`):** Five simultaneous strong tones partially perturbed the per-band median, reducing calibrated efficiency to `50%` (`transient` policy) and `65%` (`persistent` policy) while preserving `100%` of raw candidates in Stream A. This empirically confirms that spectral-continuum filtering provides partial protection rather than absolute immunity.
- **Broadband Persistent Signal (`persistent_80s_broadband`):** As hypothesized in the amended Phase 2 plan, a sustained broadband stochastic signal (`80–300 Hz`, `80 s`) elevates the spectral continuum itself and triggers `TRANSITION_UNCREDIBLE` (`5%` causal / `0%` symmetric calibrated efficiency). Under `policy=persistent`, single-channel recalibration is strictly disabled (`n_regimes_established == 1`), preserving all raw candidates in Stream A as `UNCERTAIN_UNVALIDATED` without absorbing the signal into a refreshed background model. Multi-detector cross-correlation remains necessary to distinguish broadband persistent astrophysical signals from broadband instrumental noise.

### 2.2 Root-Cause Analysis of Failed Criteria (`P2-AC1`, `P2-AC3`, `P2-AC5`)

- **`P2-AC1` (Partial FAIL — finite-sample FAR floor):** `T_recover = 62` windows (`<= 80` target) and `duty = 80.0%` (`>= 70%` target) both succeeded, and post-recovery windows were properly labeled `EMPIRICAL_FINITE_SAMPLE`. However, surviving calibrated FAR was `2.17%` (vs. `<= 1.5%` target), matching the exact finite-sample quantile floor `1 / (N_thresh + 1) = 1 / 46 = 2.17%` when recalibrating on `N_recal = 60` (`45` threshold samples).
- **`P2-AC3` (Partial FAIL — post-recovery finite-sample threshold variance):** Stationary transient efficiency was `100.0%` (`>= 95%`), but post-recovery efficiency in `1.5x shifted_ar2` noise was `80.0%` (`8/10` chirps, vs. `>= 90%` target) due to higher finite-sample threshold variance from `N_thresh = 45`.
- **`P2-AC5` (FAIL — real O1/O2 FAR vs. coverage tradeoff):** Duty cycle improved across all 6 O1/O2 epochs (notably `GW170818 H1`: `53.6% -> 71.6%`, `GW150914 L1`: `73.7% -> 93.1%`), and all 3 confirmed events (`GW150914 H1/L1`, `GW170814 L1`) were preserved. However, `GW170729 V1` (`4.14%` causal) and `GW170818 H1` (`4.97%` causal) exceeded the `<= 2.0%` FAR ceiling because (a) pure spectral-continuum features intentionally traded impulsive glitch-storm sensitivity for narrowband persistent-signal preservation, and (b) finite-sample recalibration (`N_recal = 60`) exhibits higher threshold variance than a large stationary reference (`N >= 200`).

### 2.2 Boundary Validation Around `transient_duration_horizon_s = 10 s`

The `4 s` chirp (below 10 s), `12 s` chirp (just above 10 s), and `40 s` slow chirp all confirm smooth behavior across the experimental 10-second duration horizon without discontinuous artifacts.

## 3. Previously Examined O1/O2 LIGO/Virgo Development Epochs

| Event / Det | Epoch Type | Mode | P1 Duty | P2 Duty | Excl. (hr) | Regimes | Full FAR | Calibrated FAR | Cal. Cands/hr | Uncal. Raw Cands | Confirmed On-Source |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `GW150914 H1` | `stable_confirmed` | `causal_trailing` | 91.2% | 92.9% | 0.033 | 1 | 1.42% | 1.28% | 11.48 | 3 | YES |
| `GW150914 H1` | `stable_confirmed` | `offline_symmetric` | 90.8% | 85.8% | 0.067 | 2 | 7.58% | 8.84% | 89.50 | 0 | YES |
| `GW150914 L1` | `stable_confirmed` | `causal_trailing` | 73.7% | 93.1% | 0.032 | 1 | 0.95% | 1.02% | 9.16 | 0 | YES |
| `GW150914 L1` | `stable_confirmed` | `offline_symmetric` | 71.3% | 81.0% | 0.089 | 1 | 0.95% | 1.17% | 10.53 | 0 | YES |
| `GW170814 L1` | `stable_confirmed` | `causal_trailing` | 95.7% | 97.6% | 0.011 | 1 | 0.47% | 0.49% | 4.37 | 0 | YES |
| `GW170814 L1` | `stable_confirmed` | `offline_symmetric` | 95.3% | 95.3% | 0.022 | 1 | 0.47% | 0.50% | 4.48 | 0 | YES |
| `GW170104 L1` | `nonstationary_drift` | `causal_trailing` | 96.7% | 100.0% | 0.000 | 1 | 1.66% | 1.66% | 19.19 | 0 | N/A |
| `GW170104 L1` | `nonstationary_drift` | `offline_symmetric` | 96.0% | 100.0% | 0.000 | 1 | 1.66% | 1.66% | 19.19 | 0 | N/A |
| `GW170729 V1` | `nonstationary_drift` | `causal_trailing` | 87.0% | 91.4% | 0.018 | 1 | 7.57% | 4.14% | 181.07 | 28 | N/A |
| `GW170729 V1` | `nonstationary_drift` | `offline_symmetric` | 85.9% | 89.2% | 0.022 | 1 | 7.57% | 2.42% | 70.91 | 50 | N/A |
| `GW170818 H1` | `nonstationary_drift` | `causal_trailing` | 53.6% | 71.6% | 0.133 | 3 | 10.43% | 4.97% | 71.52 | 47 | N/A |
| `GW170818 H1` | `nonstationary_drift` | `offline_symmetric` | 50.9% | 71.6% | 0.133 | 3 | 10.43% | 2.98% | 35.76 | 59 | N/A |

## 4. Independent Validation of Regime Change, Recovery, and Calibration Credibility

- **Change-point detection vs. instrumental noise:** A detected transition (`TRANSITION_UNCREDIBLE`) and subsequent stable recovery (`CALIBRATED_STATIONARY`, `regime_id >= 1`) are recorded strictly as statistical nonstationarity and finite-sample recalibration, never as proof that the original shift was instrumental noise.
- **Significance label discipline:** `CALIBRATED_EXACT` is emitted ONLY for `regime_id == 0` when `n_threshold_samples >= 200`. Every post-recovery window in `regime_id >= 1` is explicitly labeled `EMPIRICAL_FINITE_SAMPLE` with its minimum resolvable `p = 1 / (N_thresh + 1)`.
- **Mode disclosure:** `causal_trailing` uses `future_data_used=False` (min latency 1 window = 4 s); `offline_symmetric` uses `future_data_used=True` (min latency 7 windows = 28 s).

## 5. Figures

- `figures/fig01_abrupt_recovery_timeline.png`
- `figures/fig02_persistent_absorption_audit.png`
- `figures/fig03_ligo_o1o2_phase1_vs_phase2.png`

## 6. O3 Holdout Isolation Audit

- Reserved O3 events checked: `8`
- Reserved O3 off-source intervals checked: `4`
- Reserved O3 files present locally: `0` (`strictly_untouched=True`)


---

# Independent Audit Erratum (Baseline Commit `47a5475`)

> **Historical Preservation Notice:** All saved artifacts under `results/` from baseline commit `47a5475` and earlier commits are preserved untouched as historical records of the code versions that produced them. The author-reported 87/87 regression result at `986dd46` concerns the fixed code paths only; it does **not** automatically revalidate prior scientific conclusions or recompute historical metrics.

## 1. Confirmatory Study Monte Carlo Standard Error Erratum (`results/workstation_confirmatory_k100/`)

Both historical artifacts below require an arithmetic erratum for the two-sided confirmatory Monte Carlo standard error:

- `results/workstation_confirmatory_k100/report.md` (line 35)
- `results/workstation_confirmatory_k100/results.json` (line 78)

For the saved confirmatory run (`316 / 50,000 = 0.6320%`, `p_one = 0.44642`, `M = 200,000` Monte Carlo draws, `p_two = 2 * p_one = 0.89284`):

| Quantity | Value |
| --- | ---: |
| Published value in `47a5475` (`report.md` / `results.json`) | `0.00069` (`0.0006916528551231464`) |
| One-sided Monte Carlo SE (`sqrt(p_one * (1 - p_one) / M)`) | `0.00111160` (`0.0011115961128`) |
| **Corrected two-sided Monte Carlo SE (`2 * SE(p_one)`)** | **`0.00222319`** (`0.0022231922256`) |

- **Impact:** A detector rerun is not required for this arithmetic correction. The primary hypothesis-test outcome (`FAIL_TO_REJECT_H0`, `p_two = 0.89284`) is unchanged. The underlying formula in `experiments/run_confirmatory_multiseed_220.py` has been corrected for any future runs.

## 2. Historical Adaptive, Coincidence, and Calibration Reports (Pre-Audit Code Versions)

The following saved reports under `results/` were generated by **pre-audit code versions** and their reported metrics have **not** been recomputed with the audited code:

| Historical Directory | Pre-Audit Behavior / Limitation | Status |
| --- | --- | --- |
| `results/v03_phase2/`, `results/v03_phase2b/`, `results/v03_phase2b_corrected/` | Generated before unattainable-FAP abstention (`threshold = None`), dynamic low-FAP / Union-FAP recovery sizing, `active_stft_cal.n_norm_samples` Split-B audit alignment, calibration-switch window logging, and explicit `union_mode_status` reporting. | **Pre-audit historical results — recovery, exposure, and sensitivity metrics not recomputed.** |
| `results/v02_phase3/`, `results/v02_holdout/` | Generated before `active_intervals` overlap-corrected time-slide exposure, window-level event deduplication, `allow_interval_gap=False` peak-time matching, `delay_identifiable` guards, and unavailable-significance separation. | **Pre-audit historical results — time-slide FAR and significance not recomputed.** |
| `results/gw170814_exploratory_search/` | Generated before foreground window-level deduplication symmetry and explicit separation of `preliminary_stft_matches` vs. `physically_confirmed_coincidences` in the script schema (0 pairs were found in the original run). | **Pre-audit historical results — preserved as historical record.** |
| `results/workstation_calibration_study/`, `results/workstation_negative_control_2000/` | The 120/200/220-window variants used Split-B sizes 84/140/154, respectively. The 120-window FAP=1% variant was unattainable (`p_min=1/85 > 0.01`) and used the former clipped sample-maximum threshold. Saved detection/FAR observations cannot be described as enforcing the requested 1% conformal bound. The negative-control study also depends on adaptive availability/exposure behavior. | **Pre-audit historical results — 120-window interpretation corrected; affected adaptive/exposure metrics require a separate rerun.** |
| `results/workstation_multiseed_220/`, `results/workstation_confirmatory_k100/` | The 220-window runs used attainable `N_B=154`, but `VALIDATED` and Ljung-Box lag `1..10` screening do not prove exchangeability or real-data FAR control. The confirmatory MC SE correction is specified above. All-seed detector outputs have not been revalidated under the audited code. | **Historical measurements — retain their generator/code scope; do not infer a current-code rerun.** |

## 3. Methodological Scope Limitations

- The 50,000-window confirmatory run tested a single synthetic configuration and failed to reject its specified null model. This does not prove that the entire detector is error-free or establish false-alarm control on non-stationary real data.
- Conformal guarantees (`P(score > threshold) <= alpha`) assume exchangeability; Sidak union budgeting assumes independence or positive orthant dependence across channels.
- Unphysical time-slides evaluate STFT peak coincidences only and do not recompute time-domain cross-correlation across shifted windows; background significance for physically confirmed (`xcorr`-verified) coincidences remains `UNAVAILABLE`.
- The reserved O3 holdout (`docs/v03_o3_holdout_manifest.json`) remains completely untouched (`0` O3 files accessed).


## 4. Documentation correction (2026-11-26)

The previous mathematical guide clipped an unattainable conformal rank to `N_B`, described a 120-window FAP=1% detection as mathematically consistent, and interpreted a resolution-floor flag as a population-tail bound. Those explanations were incorrect. The current guide describes explicit unavailability, exact rank comparisons, and the scope of empirical p-values. Original numerical observations remain historical and have not been silently recomputed.

The guide's claim that every synthetic generator is exactly RMS-normalized was also incorrect for `gaussian_white`. Its sample RMS fluctuates around its specified population standard deviation. This correction changes documentation, not the generator or old output arrays.

The independent follow-up found open Workstation input, abstention-summary and export limitations; see CURRENT_LIMITATIONS.md. Browser-demo behavior is not covered by the historical Python regression count. The v0.2 report narrative is corrected to distinguish technical slide-count resolution from available significance; its callers still require a separate exposure-accounting update and historical rerun.


## 5. Historical Experiment 003 narrative correction (2026-11-26)

The paragraph in `results/ligo_experiment_003/report.md`, section 6 item 1, says that both H1 and L1 recovered GW170814. Its own event table (GW170814 row) records H1 NO (38/77), L1 YES (276/74), V1 NO (391/426). The corrected reading is: GW150914 was recovered in H1 and L1; GW170814 was recovered in L1 only. The later exploratory GW170814 report agrees on L1-only recovery. This is a narrative erratum; no stored candidate, detector output or efficiency count was recomputed. Historical artifact text remains preserved.

The same historical report separates 3/6 automated event matches from the 2/6 count after excluding the GW170608 instrumental-line artifact. Do not quote 3/6 as verified astrophysical recovery efficiency or transfer either fraction to current code.


## 6. Synthetic historical adaptive replay and sensitivity correction (2026-11-26)

The syntheticA/B parts of the corrected Phase2b experiment were replayed at043f0eb into fresh output20261126T163629Z_75c7a756. Historical files remain unchanged. In abrupt_step_500win, fixed post-step chirp detections changed5/10 to3/10, stage offsets62/201 to134/267, and clean duty88.0% to73.6%. Legacy noise ratio7/487 remains unchanged, but the current available-noise denominator is415 (7/415=1.687%). Do not quote the old ratio as an availability-corrected current FAR.

More importantly, all six mature later injections are missed at threshold163.8394. An exploratory paired trace/control confirmed that earlier injections330/340/350/360 entered thresholdSplitB. Replacing only these with exact original noise kept later scores/timing identical, lowered the threshold to1.6580 and restored5/6 later detections. Therefore the historical resonance-only explanation is incomplete. Mature0/127 noise alarms does not demonstrate recovered sensitivity. Frozen broadband/fullUnion nominates127/127 mature noise windows after the shift. See findings and evidence. This is a bounded synthetic mechanism, not a physical discovery or validated repair. Other3 suiteA and8 suiteB aggregate rows match saved historical values; real-data suiteD and other historical experiments remain unrerun.


## 7. Window-level score versus reference association (2026-11-27)

GW170814 V1windowmax3.61917 and p5/496=.01008065 describe the strongest cluster anywhere in the4s event-containing window. Saved-data diagnosis identifies this as a late369–377Hz feature with peak1.625s after the reference, outside the already specified time/band association gate. The maximum inside that loose gate is.664365. Thus the window-level p-value must not be described as nearly recovering GW170814 or as its significance. Primary V1non-detection remains correct; physical origin of the late feature and causes of weak near-reference scores are not established. See diagnosis.
