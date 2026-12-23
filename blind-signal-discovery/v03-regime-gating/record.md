> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# Blind Signal Discovery (BSD) v0.3 — Phase 1 Report (`BackgroundRegimeMonitor`)

> **Scope:** Phase 1 implements an independent, template-free `BackgroundRegimeMonitor` (`src/bsd/regime_monitor.py`) supporting both **`causal_trailing`** (zero future-data dependence, latency = 1 window = `4 s`) and **`offline_symmetric`** (uses `local_window // 2` future windows, latency = `7` windows = `28 s`). All original detector candidates are preserved unmodified; excluded intervals are NEVER counted as true negatives. The 8 reserved O3 events and 4 O3 off-source intervals remain completely untouched.

## 1. Synthetic Nonstationary & Signal-Absorption Benchmark

| Scenario | Mode | Duty Cycle | Excl. (hr) | Onset Delay (win) | v0.2 Bg FAR (Before -> Surviving) | v0.2 Signal Eff (Before -> After) | Signals Lost to Gating |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `stationary_baseline` | `causal_trailing` | `100.0%` | `0.000` | `—` | `3.33% -> 3.33%` | `— -> —` | `0` |
| `stationary_baseline` | `offline_symmetric` | `100.0%` | `0.000` | `—` | `3.33% -> 3.33%` | `— -> —` | `0` |
| `abrupt_step_change` | `causal_trailing` | `50.0%` | `0.067` | `0` | `3.33% -> 0.00%` | `— -> —` | `0` |
| `abrupt_step_change` | `offline_symmetric` | `47.5%` | `0.070` | `0` | `3.33% -> 0.00%` | `— -> —` | `0` |
| `gradual_drift` | `causal_trailing` | `9.2%` | `0.121` | `0` | `0.83% -> 0.00%` | `— -> —` | `0` |
| `gradual_drift` | `offline_symmetric` | `2.5%` | `0.130` | `0` | `0.83% -> 0.00%` | `— -> —` | `0` |
| `clustered_glitch_storm` | `causal_trailing` | `51.7%` | `0.064` | `2` | `46.67% -> 3.23%` | `— -> —` | `0` |
| `clustered_glitch_storm` | `offline_symmetric` | `50.0%` | `0.067` | `0` | `46.67% -> 0.00%` | `— -> —` | `0` |
| `transient_chirps_stationary` | `causal_trailing` | `97.5%` | `0.003` | `—` | `1.00% -> 0.00%` | `100.0% -> 95.0%` | `1` |
| `transient_chirps_stationary` | `offline_symmetric` | `98.3%` | `0.002` | `—` | `1.00% -> 1.01%` | `100.0% -> 95.0%` | `1` |
| `persistent_80s_sinusoid` | `causal_trailing` | `84.2%` | `0.021` | `—` | `2.00% -> 2.11%` | `100.0% -> 30.0%` | `14` |
| `persistent_80s_sinusoid` | `offline_symmetric` | `85.0%` | `0.020` | `—` | `2.00% -> 2.00%` | `100.0% -> 10.0%` | `18` |
| `slow_40s_chirp` | `causal_trailing` | `93.3%` | `0.009` | `—` | `0.91% -> 0.95%` | `100.0% -> 70.0%` | `3` |
| `slow_40s_chirp` | `offline_symmetric` | `92.5%` | `0.010` | `—` | `0.91% -> 0.92%` | `100.0% -> 20.0%` | `8` |

### Key Synthetic Findings & Signal Absorption Audit
- **Stationary Baseline:** Maintains high effective duty cycle without spurious regime alarms.
- **Nonstationary Regimes (`abrupt_step_change`, `gradual_drift`, `clustered_glitch_storm`):** Both `causal_trailing` and `offline_symmetric` detect distribution shifts rapidly; `offline_symmetric` exhibits earlier transition localization at the cost of future-data dependence (`28 s` minimum latency).
- **Signal Absorption Risk (Measured Quantitatively):** On short `transient_chirps_stationary`, gating causes minimal/zero signal loss. On `persistent_80s_sinusoid` and `slow_40s_chirp`, any loss reported in the `Signals Lost to Gating` column directly measures the risk that a long, high-SNR physical signal shifts local background features enough to trigger the regime monitor — confirming why **transient and persistent search modes must remain explicitly separated**.

## 2. Previously Examined O1/O2 LIGO Development Epochs (No O3 Holdout Touched)

| Event | Det | Epoch Type | Mode | Duty Cycle | Excl. (hr) | v0.1 FAR (Before -> Surviving) | v0.2 Post-Veto FAR (Before -> Surviving) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `GW150914` | H1 | `stable_confirmed` | `causal_trailing` | `91.2%` | `0.041` | `0.47% -> 0.26%` | `1.42% -> 0.78%` |
| `GW150914` | H1 | `stable_confirmed` | `offline_symmetric` | `90.8%` | `0.043` | `0.47% -> 0.52%` | `1.42% -> 1.31%` |
| `GW150914` | L1 | `stable_confirmed` | `causal_trailing` | `73.7%` | `0.123` | `0.95% -> 0.96%` | `0.95% -> 0.96%` |
| `GW150914` | L1 | `stable_confirmed` | `offline_symmetric` | `71.3%` | `0.134` | `0.95% -> 1.00%` | `0.95% -> 0.66%` |
| `GW170814` | L1 | `stable_confirmed` | `causal_trailing` | `95.7%` | `0.020` | `0.24% -> 0.25%` | `0.47% -> 0.50%` |
| `GW170814` | L1 | `stable_confirmed` | `offline_symmetric` | `95.3%` | `0.022` | `0.24% -> 0.25%` | `0.47% -> 0.50%` |
| `GW170104` | L1 | `nonstationary_drift` | `causal_trailing` | `96.7%` | `0.016` | `1.90% -> 1.96%` | `1.66% -> 1.72%` |
| `GW170104` | L1 | `nonstationary_drift` | `offline_symmetric` | `96.0%` | `0.019` | `1.90% -> 1.98%` | `1.66% -> 1.73%` |
| `GW170729` | V1 | `nonstationary_drift` | `causal_trailing` | `87.0%` | `0.027` | `7.57% -> 1.86%` | `7.57% -> 1.86%` |
| `GW170729` | V1 | `nonstationary_drift` | `offline_symmetric` | `85.9%` | `0.029` | `7.57% -> 1.26%` | `7.57% -> 1.26%` |
| `GW170818` | H1 | `nonstationary_drift` | `causal_trailing` | `53.6%` | `0.218` | `6.16% -> 0.88%` | `15.40% -> 3.10%` |
| `GW170818` | H1 | `nonstationary_drift` | `offline_symmetric` | `50.9%` | `0.230` | `6.16% -> 0.47%` | `15.40% -> 1.40%` |

## 3. Limitations & Recommended Next Step

1. **Gating vs. Recalibration Trade-off:** Flagging a shifted epoch (`GW170818 H1`, `GW170729 V1`) protects against uncalibrated false alarms, but reduces effective duty cycle until a Phase 2 local recalibration / regime-reset mechanism is implemented.
2. **Persistent Signal Sensitivity:** Single-detector regime monitoring cannot distinguish an 80-second continuous narrowband astrophysical signal from a slow instrumental spectral shift without cross-detector coherence or a dedicated persistent-signal search mode.
3. **Next Recommended Step:** Review Phase 1 measurements before designing **BSD v0.3 Phase 2** (post-change-point local recalibration with strict timescale separation and multi-detector asymmetry checks).

## 4. Reproducibility Commands

```powershell
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe experiments\run_v03_phase1_regime_monitor.py
```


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
