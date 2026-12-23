> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# Known-envelope waveform-model smoke study —28 November2026

## What was tested

Eight already inspected development records from matched_gap2/20261128T115035Z_bf957291 were fitted as noise (M0),one sinusoid (M1),or two sinusoids (M2),plus a shared constant. Each record is4s at1024Hz. All models know the experimental one-second Tukey envelope and onset1.25s;frequencies20..450Hz,amplitudes and phases are unknown. No true carrier frequency enters the fitting routine. Labels were attached afterward. This is a conditional implementation probe,not a blind transient search,independent performance estimate or source-separation experiment.

A common stationary-noise weighting was estimated from284 separately generated historical calibration records,each verified against its original hash. Target and model columns use identical weights. Fixed-frequency coefficients are fitted jointly;continuous frequencies use multiple local starts. The frozen protocol and full driver are archived here. The objective is circulant weighted residual energy,not an exact likelihood or calibrated significance.

## Observations

| Known input | M1 frequency (Hz) | M2 frequencies (Hz) | M2 errors (Hz) | Q1-Q2 | Both within0.5Hz? |
|---|---:|---|---|---:|---|
| 88/90 equal | 90.1720 | 87.9507 / 90.0131 | 0.0493 / 0.0131 | 56.5911 | True |
| 88/90 ratio 0.5 | 87.8694 | 87.9611 / 90.0153 | 0.0389 / 0.0153 | 23.7505 | True |
| 88.5/90.5 equal | 90.6612 | 88.4117 / 90.5302 | 0.0883 / 0.0302 | 50.0453 | True |
| 86/88 ratio 0.25 | 85.9302 | 85.9302 / 406.3008 | 0.0698 / 318.3008 | 6.5764 | False |
| 134.5/136.5 ratio 0.5 | 134.3825 | 134.4525 / 136.5526 | 0.0475 / 0.0526 | 26.9573 | True |
| one tone:102 | 102.0563 | 102.0563 / 404.9783 | not applicable | 6.3247 | no tone-count decision |
| noise base00 | 51.6441 | 51.6441 / 386.1352 | not applicable | 6.6428 | no tone-count decision |
| noise base09 | 404.9783 | 404.9273 / 411.5292 | not applicable | 5.9303 | no tone-count decision |

Four of five two-tone examples have both fitted frequencies within0.1Hz of truth (the predeclared success tolerance is0.5Hz). In particular,the earlier erroneous134/139Hz claim becomes134.4525/136.5526Hz,near134.5/136.5Hz. Separate visible spectral maxima are therefore not necessary for frequency estimation in these known-envelope examples. This does not establish independent improvement or a universal resolution limit.

The86/88Hz weak-component example still fails:85.9302/406.3008Hz. The optimizer selected a distant nuisance component,not the88Hz tone. Numerical convergence does not establish that this is the global optimum,or distinguish a noise-driven optimum from missed initialization basins. We did not add truth-guided starts or retune after observing it.

M2 also improves the one-tone fit by6.3247 and the two noise fits by6.6428/5.9303. The failed two-tone example has gain6.5764,within that tiny control range. These three controls cannot define a threshold or false-positive rate. No number-of-tones decision was made,and no false-two-tone claim rate can yet be measured. M2 nuisance estimates on controls are retained explicitly,not presented as discoveries. Do not choose an apparent gap in these eight gains as a new decision rule.

## Numerical checks and runtime

All143local-start optimizations report convergence. Selected design condition numbers are1.00..2.70,below the declared1e8warning level. There were no interrupted fits or replaced examples. Independent reconstruction checked16model predictions/residual energies/normal equations,all143returned-start objectives,284background hashes and the PSD/weight calculation. Maximum relative normal-equation residual:1.74e-14. All529parent artifacts and19production source files retain their hashes. Four fixed-design fixture assertions also pass. These are numerical checks,not scientific validation.

Background generation/PSD:1.432s;grid precomputation:0.535s;complete driver:14.116s. Per-record M1+M2:1.124..1.338s,single-thread numerical environment. Host/library versions and per-model timings are in manifest/results. This is no benchmark against BSD.

## Limits and next decision

The known envelope/onset gives this method substantial information. Timing error and unknown boundary localization are not estimated:the model support is fixed by design. Stationary tones with that exact envelope are much easier than arbitrary transients,audio mixtures or changing real-sensor noise. The five two-tone cases include shared-noise examples,so4/5 is only a descriptive count,not independent binomial performance. The single/noise set is especially small.

The next useful stage is independently calibrated model selection,then untouched evaluation noise/single/two-tone inputs across amplitude,phase,spacing and envelope/onset mismatch. Keep tone-count accuracy and frequency accuracy separate. Multi-start convergence needs further stress controls. No production adoption is justified here. No BSD detector mathematics,app,historical results,O3,commit,push,release or Zenodo operation was performed.

## Files

- results.json:all model costs,coefficients,frequencies,truth evaluation,starts,statuses,timing.
- Eight NPZ files:original waveform,combined predictions and raw residuals (local artifacts;not individual source waveforms).
- background_weights.npz / background_hashes.json:independent weighting evidence.
- fixtures.json / verification.json:numerical checks and scope.
- waveform_smoke_summary.png and waveform_fit_and_residual_comparisons.png:descriptive plots.


Run: `results/waveform_model_smoke/20261128T153849Z_f9604231`.

Summary

Combined fits and residuals


---

# Waveform model fitting: eight known examples, implementation smoke study

28 November 2026. Owner approved trying the proposed one/two-tone waveform comparison on a few known examples. Consult BSD-23..26 and registry O7. New cue:fit phase-preserving raw samples rather than require separate spectral maxima. This is exploratory implementation/optimization/runtime evidence on ALREADY INSPECTED DEVELOPMENT INPUTS,not independent detection performance. No production BSD change, O3/data/manifest,commit/push,mainmerge,releaseorZenodo.

## Fixed sample and assumptions

Eight original matched W1trace waveforms: b00_two_0_0_1,true88/90equal; b00_two_0_0_0.5,true88/90weak; b00_two_0.5_0_1,true88.5/90.5off-grid; b05_two_0_0_0.25,true86/88previouslywrong86/89; b04_two_0.5_0_0.5,true134.5/136.5previouslywrong134/139; b09_one_0_0_1,true102only; b00_noise_0_0_1 and b09_noise_0_0_1. These labels choose smoke cases and score outputs ONLY;they are not optimizer inputs. Negative controls are two shared-base noise records and one single-tone record,not a calibrated false-rate set.

Use all4096rawsamples at1024Hz. The known experimental-design envelope is shared across models:one-second Tukeyalpha.15 onindices1280..2303 (nominal1.25..2.25s). This is a KNOWN-ENVELOPE/ONSET conditional task,not blind transient localization or unknown-envelope real-data inference. Do not fit/test exact support from each case’s truth. Frequencies20..450Hz,amplitudes and phases unknown. Fit0,1or2sinusoids multiplied by that common envelope plus an unrestricted shared constant offset.

## Independent background weighting

Regenerate284original anomaly-calibration noise waveforms (stream40101,unchanged archived blind generator),verify each hash against saved calibration_raw.json.gz. Estimate a common background spectrum by averaging perrecord Welch PSD(Hann1024,overlap512,constant detrend,spectrum density) on these independent background inputs. Interpolate onto4sFFTgrid,positivefloor1e-6*medianpositivePSD;inverse-square-root weights normalized by medianPSD. No target or same-base control data fit the noise weights.

Whiten raw target and EVERYdesign column with the SAME realFFT weights. Mean removal/constant offset handled identically. This is a circulant stationary-noise weighted least-squares approximation,not an exact likelihood or a validated real-sensor noise model. No foreground-trained whitening. A larger weighted fit gain is not automatically statistical significance.

## Frozen optimization recipe

At fixed frequencies solve sine/cosine coefficients jointly by numpy least squares (variable projection);do not successively subtract a fitted first tone and treat residual frequencies as a final answer. Optimize frequencies continuously;no requirement for two STFTpeaks. Precompute a0.5Hzsingle-frequency grid over20..450Hz. M1:refine up to5highest coarse local maxima with bounded scalar minimization in+/-0.5Hz,max80iterations,xatol1e-7;global best kept. Endpoints and global-grid best retained as candidates.

M2:starts from (a)bestM1frequency plus6best conditional coarse-residual joint-fit partners,(b)bestM1center plus symmetric separations{.25,.5,1,2,4,8,16,32,64}Hz,(c)allpairs of3bestcoarseM1maxima;deduplicate,startbound20..450,no exactduplicatefrequencies. At most18starts,deterministic ordering. Refine BOTHfrequencies jointly with bounded scipy least_squares,jac2point,max_nfev80,ftol/xtol1e-9,gtol1e-7. Frequency ordering is only for reporting. Coarse-residual scans are initializers,not final sequential estimates. Save every start,status,cost,evaluation count and returned frequencies,including failed/boundary/ill-conditioned solutions. Local multistart does not prove global optimality.

Accept no calibrated tone-count decisions in this smoke run. Report weightedQ0,Q1,Q2,explainedenergy and additionalgain Q1-Q2,condition numbers and optimizer convergence. A condition number>1e8is flagged as unreliable,not silently removed or interpreted as one tone. No BIC/chi-square cut or empirical significance threshold is improvised on these8examples.

## Checks, evaluation and stopping

Before sample fits,check noiseless1/2-tone design reconstruction at fixed artificial fixture frequencies unrelated to the smoke target carriers,offset recovery,permutation invariance and nested loss consistency. Same-sample2-tone fits should not be worse than the best included M1baseline;retain/report any failure. No frequency/onset/phase truth enters fitting. Evaluate2-tone sample frequencies AFTERfits:one-to-one sortederrors<=0.5Hz,also retain fullerrors. Single/noise M2frequencies are nuisance fits,not true2-tone discoveries or source reconstruction. Optimization/time failures count as failures,no case replacement.

Stop after these8cases;do not expand or retune based on the result. Report initialization/precomputation time,permodel/casewalltime,totalcalls and hardware/libraryversion,single-thread numericalenvironment. Save fresh UTC/UUIDoutputs,script/protocol,backgroundhashes/PSD,weightedlosses,allstarts,frequencies,linearcoefficients,raw/fitted/residualarrays andillustrative combined-waveformplots,source/parenthashes. Independent checks reconstruct objective/predictions and coefficient normal equations,frequency matching and background input hashes. This checks implementation,not the scientific validity of choosing a number of tones.

Next stage only after review:independent noise/single-tone threshold calibration and fresh held-out comparisons of tone count AND frequencyaccuracy,including envelope-mismatch controls and unknown onset. No threshold or production adoption here.
