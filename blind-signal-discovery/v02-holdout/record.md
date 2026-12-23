> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# Blind Signal Discovery (BSD) v0.2 — Final One-Shot Holdout Evaluation

> **Protocol Compliance:** This report documents the **single locked one-shot blind comparison** of frozen `v0.1-baseline` vs. frozen `v0.2` on the 4 previously untouched GWTC-1 holdout events (`GW170729`, `GW170809`, `GW170818`, `GW170823`). No code, parameters, or thresholds were modified after inspecting these data. Because `N = 4` low-to-moderate SNR BBH events (`netSNR 10.8–12.4`) is a small sample, this serves as a **limited final holdout check**, not proof of universal improvement.

## 1. Disaggregated Independent Background False-Alarm Performance

Pooled across all holdout observing epochs (`N = 4277` 4-s background segments = `4.752 hours` livetime):

| Pipeline | Per-Window FAP (FP/N) | 95% Exact CI | Triggered Windows/hr | Total Cands | Candidates/hr |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `v0.1 Raw` | `1.61%` (69/4277) | [1.26%, 2.04%] | `14.52` | `88` | `18.52` |
| `v0.2 Pre-Veto` | `2.76%` (118/4277) | [2.29%, 3.29%] | `24.83` | `241` | `50.71` |
| `v0.2 Post-Veto` | `2.57%` (110/4277) | [2.12%, 3.09%] | `23.15` | `218` | `45.87` |

## 2. Event-by-Event Blind Recovery on the 4 Untouched Holdout Events

- **Events recovered (`>= 1` detector):** `v0.1` = **`1/4`**, `v0.2 Pre-Veto` = **`2/4`**, `v0.2 Post-Veto` = **`2/4`**.

| Event | Net SNR | Det | v0.1 Bg FAR | v0.2 Post Bg FAR | v0.1 Rec | v0.2 Pre Rec | v0.2 Post Rec | v0.2 Post Other 32s |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `GW170729` | 10.8 | H1 | 0.24% | 0.24% | NO | NO | NO | 0 |
| `GW170729` | 10.8 | L1 | 1.66% | 0.95% | NO | NO | NO | 0 |
| `GW170729` | 10.8 | V1 | 7.57% | 7.57% | NO | NO | NO | 2 |
| `GW170809` | 12.4 | H1 | 0.95% | 0.47% | NO | NO | NO | 0 |
| `GW170809` | 12.4 | L1 | 1.36% | 3.74% | YES | YES | **YES** | 1 |
| `GW170809` | 12.4 | V1 | 0.24% | 0.00% | NO | NO | NO | 0 |
| `GW170818` | 11.3 | H1 | 6.16% | 15.40% | NO | NO | NO | 0 |
| `GW170818` | 11.3 | L1 | 0.24% | 0.24% | NO | NO | NO | 0 |
| `GW170818` | 11.3 | V1 | 0.71% | 0.47% | NO | NO | NO | 0 |
| `GW170823` | 11.5 | H1 | 0.71% | 0.47% | NO | NO | NO | 0 |
| `GW170823` | 11.5 | L1 | 1.18% | 1.90% | NO | YES | **YES** | 1 |

## 3. H1–L1 Coincidence & 500-Slide Background Summary (Post-Veto)

| Event | Post-Veto H1–L1 Pairs | XCorr Delay (ms) | 500-Slide Bg Coinc | Bg Coinc FAR (/hr) | Min Resolvable p |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `GW170729` | 0 | `—` | `3` | `0.0128` | `>= 0.00200` |
| `GW170809` | 0 | `—` | `20` | `0.1224` | `>= 0.00200` |
| `GW170818` | 0 | `—` | `86` | `0.3668` | `>= 0.00200` |
| `GW170823` | 0 | `—` | `7` | `0.0299` | `>= 0.00200` |

## 4. Merge Gate Assessment (`development/v0.2` -> `main`)

| Criterion | Status | Summary |
| :--- | :---: | :--- |
| **AC-1** (Synthetic 1% FAP control) | **PASSED** | `0.93%` per-window FAR (`N=1500`) |
| **AC-2** (Synthetic recall gain without regression) | **NOT PASSED** | `sinusoid +17.6 pp`, `pulse +2.1 pp`, `intermittent +4.6 pp`, but `linear_chirp -3.5 pp` & withheld `sinusoidal_fm -3.6 pp` |
| **AC-3** (Impulsive glitch rejection <15% FAR, pulse >=85%) | **PASSED** | Impulsive FAR `94.3% -> 7.7%`, broadband pulse recall `88.0%` |
| **AC-4** (LIGO artifact suppression without losing confirmed signals) | **PASSED** | `GW170608 H1` line & `GW170817 L1` glitch vetoed; `GW150914 H1/L1` & `GW170814 L1` preserved |
| **AC-5** (Real LIGO background FAR <= 1.5%) | **NOT PASSED (Holdout)** | Dev `0.58%` (`N=6412`, passed), Holdout `2.57%` (`N=4277`, inflated by nonstationary drift in `GW170818 H1` `15.40%` & `GW170729 V1` `7.57%`) |
| **Phase 3** (Sub-10 ms timing via controlled injections) | **PASSED** | `0.37–1.08 ms` MAE at SNR>=14; `GW150914` `+7.32 ms` (`r=-0.43`) |

**Recommendation:** **Do NOT merge `development/v0.2` into `main` automatically.** While v0.2 passed AC-1, AC-3, AC-4, and Phase 3 timing validation (and recovered `2/4` vs. `1/4` holdout events), **AC-2** (`-3.5 pp` / `-3.6 pp` cross-scale penalty on chirps/FM) and **AC-5 on nonstationary holdout epochs** (`2.57%` vs. `1.61%` for v0.1, driven by `GW170818 H1` background drift between early calibration and late validation windows) remain open scientific issues requiring explicit review before any merge decision.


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
