> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# Matched 2 Hz interventions — 28 November 2026

Source fc99a63915cc5137976ea493df1fb61fe6d803d6. Research only, unchanged production detector and unchanged diagnostic. Protocol, full report, paired contrasts, verification.

## New question

The previous5loose/4strict close-pair successes differed in noise, carrier and absolute phase. This follow-up holds those fixed within each of12freshbase units and varies only offset,relative phase and amplitude ratio. Gap2Hz,resultant root-energySNR18,duration1s,onset1.25s are fixed.18variants perbase=216matched cases; these are not216independent noise draws. Independent calibration and negative-control streams are separate; no thresholds or parameters changed after evaluation.

## Main results

Every two-tone case nominates an anomaly under both banks. Only the1splus-within-cluster-peaks arm estimates any pairs:29claims,24correct with both errors<=0.5Hz,25correct at<=1Hz;5/4wrong respectively.187cases have no eligible proposal. Other3arms have0pairclaims. This separates energy anomaly detection from frequency estimation; it does not reconstruct source waveforms.

| Fixed condition, W1D1 | Strictly correct /12base units |
| --- | ---: |
| Equal amplitudes, on-grid, relative phase0 | 12/12 |
| Same bases, equal amplitudes, off-grid, phase0 | 3/12 |
| Equal amplitudes, on-grid, phase90degrees | 4/12 |
| Equal amplitudes, on-grid, phase180degrees | 1/12 |
| Ratio0.5, on-grid, phase0 | 0/12 |
| Same bases, ratio0.5, off-grid, phase0 | 4/12 |

All other cells are retained in the report/heatmap. Off-grid estimates total7strict successes across108variants (12sharedbases); on-grid17/108. The fact that off-grid works in some matched cases corrects any reading of the older on-grid-only successes as a universal requirement. Four unequal-amplitude off-grid successes also refute treating equal amplitudes as necessary. These are interactions under the specified estimator, not a universal phase/amplitude law.

## Controls and limitations

Every arm has0false pair claims on160independent noise and160independent single-tone inputs. For each0/160, the two-sided95%upper bound is2.28%; no1%certification or zero population error claim. W1has2/160noise anomaly nominations; W0has0/160. Matched controls12noise and24single are reported separately and not pooled.

Fixed resultant energy changes individual component amplitudes with phase/ratio. Moving both carriers0.5Hz in colored noise changes their local noise level as well as alignment. Window comparison changes the frequency-median smoothing footprint. Strong fixed energy, one onset and12base draws do not establish robustness to weak mixtures, edge timing, other durations or real sensors.

No main-case failure occurs at anomaly acceptance or pair cutoff; absence of eligible structural/peak proposals is the bottleneck at the recorded stage. This does not isolate the causal share of STFT, normalization, clustering or the peak/valley gate. The next useful step is inspection of matched profiles/gates on the SAMEbase, not another uncontrolled sweep or production change.

Independent checks PASS:2calibrations,504trace maps,2288claimchecks,864matchingchecks,572regeneratedevaluation inputs,132pairedcontrasts.8direct production parity checks passed; old matching fixtures and216generator pairing/energy checks passed before fitting. These are scoped checks, not pytest passes or a scientific correctness proof. Timing and runtime with conditional-subset caveats are in the full report; strict successes have median absolute onset/end box errors0.1875s and midpoint error0s. Figures visually inspected. No run failures, excluded cases, retuning or reruns.

Local gzip records and504NPZmaps retain all outcomes; large binary traces remain gitignored with hashes. Production and previous evidence hashes unchanged. No O3/data/manifest access, scientific data download, commit/push, main merge, release or Zenodo. Results await review.


---

# Matched gap-2Hz decisions: successes, wrong peaks and no-pair gates

28 November 2026. Saved-data analysis only, unchanged methods and thresholds. Parent run20261128T115035Z_bf957291;216variants share12base units. Full report and figures, all24correct cases, five wrong pairs, 187no-pair cases.

## Correct pairs

24strict successes:12equal-amplitude/phase0/on-grid,4equal/phase90/on-grid,1equal/phase180/on-grid,3equal/phase0/off-grid,4ratio0.5/phase0/off-grid.17pairs exactly match both carriers;7have0.5Hzerror on both. Peak heights6.6984..38.5241in mean normalized excess-power units (gate4). Valley depth20.94..50.70%below the smaller peak; required20%. Some are only slightly beyond the dip criterion, not unambiguously distinct physical sources. The CSV retains every true/estimated frequency, peak prominence,height,depth,margin and condition.

## Wrong pairs

Four correlated variants on base04have true134.5/136.5Hz but choose134/139Hz (errors0.5/2.5Hz), with ratio0.5or0.25 and phase0or90. The repeated139Hzpeak already exists as a local maximum in the same-column noise control. Raw-power accounting confirms noise plus signal leakage plus their interference, not a separate injected139Hztone. It is nearby extraneous morphology, not pure rounding and not a distant-band jump.

For base04/ratio0.5/phase0 ONLY, a nearer137Hzmaximum exists but134/137fails the valley gate (ratio0.911), whereas134/139passes (0.546). In the other three errors,137Hzis not a qualifying local peak. The single-tone accepted cluster ends136.5Hz, excluding139Hz; adding the second tone expands the box to140.5Hz in this example, admitting the extra maximum. This is why the single/noise controls need not claim a pair even though their spectra contain that feature.

Fifth wrong case:86/88Hz ->86/89Hz, weaker/stronger amplitude0.25,phase0,on-grid. The1Hzerror passes the old loose rule but fails strict0.5Hz. All5wrong weak peaks are barely above the height gate (4.2586..5.1889). Raising the gate after looking at this separation would be tuning on development data, not a validated fix. Wrong peaks can have deeper valleys than correct pairs.

## No pair: exclusive stopping-point accounting

| First failed mean-spectrum gate | Number |
| --- | ---: |
| Fewer than two local maxima within an accepted cluster | 141 |
| At least two maxima, fewer than two at height>=4 | 8 |
| Two sufficiently high/spaced maxima, valley too shallow | 38 |
| Interior-bin spacing / later calibration or pair cutoff | 0 |

All187have an accepted long-scale anomaly. These are proposal-gate failures, not unavailable calibration or missing energy. 'No second maximum' describes the averaged representation, not proof of absent waveform information.

Important follow-up:100of the141single-peak averages have an individual saved frame with two carrier-associated peaks that satisfy the same height/spacing/valley gates; in the mean those peaks no longer separate. Across all187no-pair cases,140have at least one such frame. This identifies temporal averaging as a stage that can remove peak morphology in these records. Frame annotations used true frequencies AFTER inference; scanning many times can find noise peaks. No new blind frame-scanning method, false-rate calibration or recovered140/187performance is established.

## Checks and decision

216profile reconstructions and all29claim/no-claim decisions match the stored blind diagnostic. Gate counts sum187. Ten saved raw-power decomposition identities checked;529parent artifact hashes unchanged. Both figures visually inspected. No new waveforms, altered gates, exclusions, scientific rerun, O3, production changes, commit or push.

Next question: can a truth-blind diagnostic requiring temporally consistent peaks retain useful evidence while controlling one-tone/noise false claims? It requires a new fixed protocol and independent calibration/evaluation. Do not simply maximize over frames or raise a threshold on these examples and claim an improvement. Preserve the distinction between anomaly nomination, frequency estimation and waveform/source reconstruction.


---

# Matched 2 Hz comparison — frozen exploratory protocol, 28 November 2026

## Motivation and prior evidence

BSD-20/21 and the gap-2 review:5/72 estimates within1Hz,4/72 within0.5Hz; all stricter successes equal-amplitude and on-grid. Noise, carrier and global phase differed between the old factorial cells, so those associations were not causal effects. Registry overlap O7 covers the question. New information here is matched interventions with the same noise/carrier/global phase, fresh independent calibrations and evaluation streams. Previous data are development evidence and not reused as blind targets. Production and all historical artifacts remain unchanged. No O3/data/manifest access, network, commit/push, main, release or Zenodo.

## Frozen methods

Reuse exactly the archived blind-pilot scales, extraction and D0/D1 proposal functions, unchanged and hash-checked against its saved driver. Four outputs W0D0,W0D1,W1D0,W1D1; primary descriptive contrast W1D1 versus W0D1. W0 longest0.5s, W1 longest1s,hop0.125s; same kernels21/7 (different frequency footprint remains a confound). D1 proposes peaks inside accepted clusters; D0 uses disjoint accepted boxes. No frequency, source-count, amplitude, onset or phase truth enters inference. No new tuning, interpolation or peak rule.

Each W gets its own new284noise calibration (85A/199B,FAP.005). Each W/D gets199newnoise and199newone-tone maximum-pair nulls; strict rank198 atalpha.01 for each group, maximum cutoff acrossgroups. Missing proposal/cutoff=-infinity, serialized null, same explicit rules as the previous pilot. Freeze threshold/hash before evaluation. One calibration draw only; no population guarantee from a small control sample. Different cutoffs across methods are permitted; decisions use each method's own cutoff.

## Inputs and fixed matrix

1024Hz,4s,pink noise sigma1,alpha1,knee16. Main gap2Hz, one-second Tukeyalpha.15 envelope, onset1.25s and resultant root-energySNR18. Strength/duration/onset are FIXED here; weak mixtures and onset effects are not addressed.

12independent base units. Each has one noise draw, one even carrier in80..178Hz, and one global phase. Cross exactly offsets{0,.5}Hz x relative phases{0,pi/2,pi} x weaker/stronger amplitudes{1,.5,.25}:18variants/base,216mainpairs. Same base noise/carrier/global phase in everyvariant; relative phase is defined at onset and evolves for unequal frequencies. Each summed addition is normalized to resultantSNR18. Save component energies/cross terms: phase/ratio changes can change the required component scale. This estimates effects under FIXED RESULTANT ENERGY, not fixed individual component amplitude. Grid intervention shifts BOTH carriers by.5Hz while retaining gap2,noise and phase; colored-noise level changes with frequency, so this is a physical carrier shift relative to the grid, not an isolated FFT-coordinate operation.

Each base also supplies the exact noise-only record and one matched single tone at each offset (12noise,24single controls). Variants sharing a base are not independent; report paired transitions and denominators in BASE UNITS. Never pool216variants as216independent noise draws or use a naive binomial test over them. Additional160independent noise and160single-tone controls form separate held-out false-claim groups, not pooled with matched controls. Single-tone control generator matches the previous broad SNR8/18/36 distribution.

Streams SeedSequence([seed,index]): development40001; anomaly calibration40101; pair-calibrationnoise40201 andsingle40301; evaluationnoise41101 andsingle41102; mainnoise41201 (12units),mainparameters41202. No unintended cross-split hashes. Main variant inputs paired deliberately. Twelve carrier/global-phase draws are small and cannot establish a universal phase/grid law.

## Outcomes and stage diagnosis

At most one frequency pair/method/input; duplicated estimates invalid, exact duplicate proposals consolidated. Primary correctness: one-to-one BOTH frequency errors<=0.5Hz (inclusive); retain historical loose<=1Hz and all wrong/no-pair outcomes. Wrong pair is a claim failing matching on two-tone input; every pair claim on single/noise is false. No claim is not a correct rejection of an observable tone.

Within every phase/ratio cell, compare on/off-grid perbase:bothcorrect,on-only,off-only,neither. Within everygrid/ratio compare phases0vs pi/2 and0vs pi; withingrid/phase compare ratio1vs.5 and1vs.25. Keep everytransition and count only12bases per comparison. These are exploratory contrasts, multiple tests; no confirmatory p-value or adoption criterion. Also compare W methods on EXACT same records, retain gains/losses. Count whether a failure is no anomaly, no accepted longest-scale candidate, no eligible pair or wrong pair; avoid equating these stages.

Timing: perpair onset/end box and midpoint errors as in oldprotocol; same support[1.25,2.25]. Conditional success subsets differ; report n. Runtime bank and proposal timers as before, plus archive I/O separately if measured. Fixed boundary position means no new boundary generalization or streaming-latency claim.

## Preservation and checks

Unique UTC/UUID folder; frozen protocol,driver,dependency snapshots,source hashes,all calibration maxima/candidates,null scores, input metadata/hashes, all inference records and evaluation, pairedtransitionCSV, plots and report. Evaluation longest-scale NPZ holds waveform/complexSTFT/rawpower/background/Z/mask/labels; large traces stay local/gitignored with hashes. JSON is gzip from the outset to avoid GitHub size limits. Full shorter-scale maps not retained.

Before evaluation verify old matching fixtures, exact paired noise/onset/carrier/phase preservation, energy identity and no unintended parameter changes. Afterwards independent saved-data checks reconstruct calibrations,nullcutoffs,claims,matching,allpairedtransitions,regenerate waveform hashes and compare selected direct production outputs. Record errors, exclusions and interruptions; never enlarge the sample or change methods after seeing results. Update the knowledge map with scope/negative findings; no automatic production adoption, source reconstruction or stem-separation claim.
