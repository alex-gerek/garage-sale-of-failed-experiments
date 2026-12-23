> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# BSD v0.3 Phase 2b Scientific Report

**Status:** Evaluated Locally on Synthetic Scenarios & Previously Examined O1/O2 Development Epochs ONLY
**Reserved O3 Holdout Status:** Strictly Untouched (`0` local files from `docs/v03_o3_holdout_manifest.json`)
**Preserved Baselines:** `v0.1`, `v0.2`, `v0.3 Phase 1`, and `v0.3 Phase 2` completely unmodified.

## 1. Acceptance Criteria Summary

| Criterion | Status | Measured Result |
| :--- | :---: | :--- |
| **P2b-AC1** | **FAIL** | T_prov=62, T_mature=201 (<=220), mature_FAR=N/A (<=1.5%), N_thresh=150, N_eff=115.0, p_LB=0.433 |
| **P2b-AC2** | **PASS** | matched_joint_FAR=1.00% (90% CI [0.33%, 2.98%]) |
| **P2b-AC3** | **FAIL** | stat_chirps=100.0% (>=95%), post_mature_chirps=0.0% (>=90%) |
| **P2b-AC4** | **PASS** | glitch_flag=100.0% (n_regimes=1), 80s_sin=100.0%, 40s_chirp=90.0% |
| **P2b-AC5** | **PASS** | 80s_broadband_frozen_STFT=0.0% -> frozen_ref_BB=100.0% (>=90%) |
| **P2b-AC6** | **PASS** | +4ms=100%, -7ms=100%, null=0%, zero_lag_env_warn=100%, line_art_warn=100% |
| **P2b-AC7** | **FAIL** | GW170729_V1_FAR=2.58% (<=2.0%), GW170818_H1_FAR=4.30% (<4.97% P2), confirmed_preserved=False, O3_untouched=True |

## 2. Suite A — Transient, Staged Causal Calibration & Multiple-Testing Control

| Scenario | N | Clean Duty | STFT FAR | Joint FAR | N_thresh | N_eff | Ljung-Box p | T_prov | T_mature | Mature FAR | Full Eff | Clean Eff | Glitch Flag | Regimes |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `stationary_null_200win` | 200 | 100.0% | 0.50% | 1.00% | 224 | 217.3 | 0.874 | N/A | N/A | N/A | N/A | N/A | 0.0% | 1 |
| `abrupt_step_500win` | 500 | 20.4% | 0.62% | N/A | 150 | 115.0 | 0.433 | 62 | 201 | N/A | 50.00% | 0.00% | 79.2% | 2 |
| `transient_chirps_stationary` | 120 | 100.0% | 0.00% | 0.00% | 224 | 217.3 | 0.874 | N/A | N/A | N/A | 100.00% | 100.00% | 0.0% | 1 |
| `glitch_storm_120win` | 120 | 50.0% | 47.50% | 50.00% | 224 | 217.3 | 0.874 | N/A | N/A | 0.00% | N/A | N/A | 100.0% | 1 |

## 3. Suite B — Separate Persistent Signal Matrix (Stationary vs. Drifting Noise)

Preserves raw scores and separates frozen `MultiResolutionDetector` nominations from Sidak-controlled `FrozenReferenceBroadbandChannel` nominations (`policy=persistent`, zero single-channel recalibration).

| Morphology | Background | Frozen STFT Full Eff | Frozen-Ref BB Full Eff | Joint Full Eff | Clean Cal STFT Eff | BG Joint FAR | Continuum Drift Flag | Glitch Flag | Regimes |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `80s_sinusoid` | `stationary` | 100.0% | 0.0% | 100.0% | 100.0% | 2.00% | 0.0% | 0.0% | 1 |
| `80s_multitone_comb` | `stationary` | 100.0% | 5.0% | 100.0% | 100.0% | 2.00% | 0.0% | 0.0% | 1 |
| `40s_slow_chirp` | `stationary` | 90.0% | 10.0% | 90.0% | 90.0% | 0.91% | 0.0% | 0.0% | 1 |
| `80s_broadband_stochastic` | `stationary` | 0.0% | 100.0% | 100.0% | 0.0% | 0.00% | 65.0% | 0.0% | 1 |
| `80s_sinusoid` | `drifting_1.0_to_1.4x` | 100.0% | 100.0% | 100.0% | 0.0% | 69.00% | 100.0% | 0.0% | 1 |
| `80s_multitone_comb` | `drifting_1.0_to_1.4x` | 95.0% | 100.0% | 100.0% | 0.0% | 75.00% | 100.0% | 0.0% | 1 |
| `40s_slow_chirp` | `drifting_1.0_to_1.4x` | 70.0% | 100.0% | 100.0% | 0.0% | 72.73% | 100.0% | 0.0% | 1 |
| `80s_broadband_stochastic` | `drifting_1.0_to_1.4x` | 0.0% | 100.0% | 100.0% | 0.0% | 73.00% | 100.0% | 0.0% | 1 |

## 4. Suite C — Two-Detector Cross-Coherence Five-Regime Validation

Coherence is treated strictly as additional evidence calibrated against 120 circular time-slides (`alpha = 0.01`), never automatic astrophysical proof.

| Control / Signal Regime | Trials | Null / Incoherent | Common Artifact Warning | Zero-Lag Env Warning | Physical-Lag Evidence | Median Lag (ms) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `independent_noise` | 20 | 100% | 0% | 0% | 0% | +0.98 |
| `uncorrelated_dual_drift` | 20 | 100% | 0% | 0% | 0% | +3.91 |
| `correlated_zero_lag_env_noise` | 20 | 0% | 0% | 100% | 0% | +0.00 |
| `common_narrowband_line_artifact` | 20 | 0% | 100% | 0% | 0% | +0.00 |
| `common_synchronous_glitch_artifact` | 20 | 100% | 0% | 0% | 0% | -1.95 |
| `shared_broadband_pos4ms` | 20 | 0% | 0% | 0% | 100% | -3.91 |
| `shared_broadband_neg7ms` | 20 | 0% | 0% | 0% | 100% | +6.84 |
| `shared_broadband_unphysical_50ms` | 20 | 100% | 0% | 0% | 0% | +0.00 |

## 5. Suite D — Previously Examined O1/O2 LIGO/Virgo Development Epochs (Causal Trailing)

| Event / Det | Epoch Type | Clean Duty | Excl. (hr) | Cont. Warn | Glitch Warn | Regimes | Full FAR | Clean Cal FAR (90% CI) | N_eff / N_th | p_LB | Confirmed Event |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `GW150914 H1` | `stable_confirmed` | 92.9% | 0.033 | 30 | 0 | 1 | 0.00% | 0.00% [0.00%, 0.69%] | 305/350 | 0.948 | YES |
| `GW150914 L1` | `stable_confirmed` | 92.7% | 0.034 | 29 | 2 | 1 | 0.00% | 0.00% [0.00%, 0.69%] | 346/350 | 1.000 | NO |
| `GW170814 L1` | `stable_confirmed` | 97.6% | 0.011 | 10 | 0 | 1 | 0.00% | 0.00% [0.00%, 0.65%] | 339/350 | 1.000 | NO |
| `GW170104 L1` | `nonstationary_drift` | 99.5% | 0.002 | 0 | 2 | 1 | 1.66% | 1.43% [0.74%, 2.74%] | 268/350 | 0.182 | N/A |
| `GW170729 V1` | `nonstationary_drift` | 83.8% | 0.033 | 16 | 27 | 1 | 7.57% | 2.58% [1.16%, 5.62%] | 146/194 | 0.548 | N/A |
| `GW170818 H1` | `nonstationary_drift` | 71.6% | 0.133 | 120 | 0 | 3 | 8.53% | 4.30% [2.76%, 6.67%] | 262/350 | 0.317 | N/A |

## 6. Figures

- `figures/fig01_staged_causal_recovery_500win.png`
- `figures/fig02_persistent_matrix_streamA_vs_streamB.png`
- `figures/fig03_cross_coherence_five_regimes.png`
- `figures/fig04_ligo_o1o2_orthogonal_diagnostics.png`

## 7. Honest Root-Cause Analysis of Failures & Regressions (`P2b-AC1`, `P2b-AC3`, `P2b-AC7`)

1. **`P2b-AC1` & `P2b-AC3` (Unrefreshed `glitch_ref` after regime shift):** Staged causal recalibration succeeded on `abrupt_step_500win` (`T_prov = 62`, `T_mature = 201 <= 220`, `N_thresh = 150`, `N_eff = 115.0`, `p_LB = 0.433`, full-timeline `STFT FAR = 0.62%`), shrinking the 90% dependence-aware FAR bound from `7.3%` down to `2.57%`. However, `GlitchReferenceState` remained frozen to `R_0` (`pink_colored`) after transitioning to `R_1` (`shifted_ar2`), causing `glitch_storm_monitor` to flag `79.2%` of windows (all 400 `shifted_ar2` windows) and leaving zero `clean_calibrated` windows in mature `R_1` (`mature_FAR = N/A`, `clean_eff = 0.0%`).
2. **`P2b-AC3` & `P2b-AC7` (Transient sensitivity regression from Sidak multiple-testing penalty):** Halving the STFT per-family FAP from `1.0%` to `0.501%` to accommodate the persistent broadband channel within a single joint FWER budget caused two confirmed O1/O2 events (`GW150914 L1` and `GW170814 L1`) to fall below the stricter STFT threshold (`Confirmed Event = NO`) and reduced post-recovery synthetic chirp full-timeline efficiency to `50.0%`. This empirically demonstrates why transient (`MultiResolutionDetector` at full `1%` FAP) and persistent (`FrozenReferenceBroadbandChannel` + `CrossCoherence`) searches should be executed as separate, dedicated search modes rather than penalizing transient sensitivity for a persistent channel.
3. **`P2b-AC7` (`GW170729 V1` & `GW170818 H1`):** Orthogonal diagnostics cleanly separated Virgo impulsive glitch storms (`GW170729 V1`: `27` `GLITCH_STORM` windows, FAR reduced from `4.14%` in Phase 2 to `2.58%` [90% CI `1.16%–5.62%`]) from Hanford continuum drift (`GW170818 H1`: `120` `CONTINUUM_DRIFT` windows, `0` `GLITCH_STORM` windows, FAR reduced from `4.97%` to `4.30%` [90% CI `2.76%–6.67%`]), though `GW170729 V1` remained slightly above the `2.0%` target.
4. **Broadband Channel Under Drifting Noise (Suite B):** Under `drifting_1.0_to_1.4x` noise, `FrozenReferenceBroadbandChannel` fired on `69–75%` of background windows, confirming empirically that single-channel frozen-reference broadband excess is physically degenerate with broadband background drift and requires multi-detector cross-coherence (Suite C) for disambiguation.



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
