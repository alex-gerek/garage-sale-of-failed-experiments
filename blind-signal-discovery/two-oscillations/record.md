> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# Two oscillations: detecting an anomaly versus distinguishing structure

27 November 2026. Source revision: cc68b93fee699307e3314fce1bd4c9fe403c1e6e. Research evidence only; no detector change adopted.

## Question and method

Can the unchanged detector flag unfamiliar structure in mixtures without receiving the component waveforms or their frequencies? Five fresh calibration seeds and 100 paired mixture units were used. Calibration and 1,000 held-out noise windows were independent. Ground truth was used only for evaluation. Each component had linear root-energy SNR 18; sums were not renormalized. These are strong synthetic controls, not real-data validation or an equal-resultant-SNR resolution experiment.

## Observations

| Condition | Anomaly nominations | Two disjoint candidate structures in the same scale |
| --- | ---: | ---: |
| Frequency separation 96 Hz | 100/100 | 100/100 |
| Frequency separation 2 Hz | 100/100 | 0/100 |
| Exact cancellation A minus A | 0/100 | 0/100 |
| Near cancellation A minus 0.95A | 0/100 | 0/100 |

Single-component controls and coherent additions were nominated in all 100 units per case. Independent held-out noise produced 2/1,000 nominations. This sample does not certify a universal false-alarm bound. Cases share noise within a unit and must not be pooled as independent trials.

Exact cancellation leaves the same bytes as the paired noise: there is no observable addition to detect. Near cancellation leaves a residual of SNR 0.9; its absence of nominations is a bounded sensitivity result. A plus A and a single component 2A also yield identical input and complete core output, so the record cannot uniquely identify those two source descriptions.

The two-structure criterion describes candidate morphology, not recovered sources. Loose carrier neighborhoods can both intersect one candidate, even in a single-component control. Two fixed frequency gaps do not establish a universal frequency-resolution boundary. Finite-duration leakage, colored noise, phase and resultant energy also matter.

## Verification and evidence

The independent checking script passed five calibrations, 2,000 measurement records, 2,565 candidate records, 3,420 regenerated inputs and 75 direct uncached parity checks. It checks calibration arithmetic, decisions, candidate bounds, morphology, input identities and energy cross terms. These are scoped checks, not a full pytest run or proof of scientific validity. Both figures were visually inspected. No measurement failure, excluded seed, retuning or waveform rerun occurred.

- Pre-execution protocol
- Full run report
- Independent verification
- Counts
- Count figure
- Representative maps

## Decision

Continue template-free anomaly research while distinguishing nomination, candidate morphology and source identification. This pilot adds no source separator and makes no physical discovery. The next useful study should predeclare a wider range of unseen structures and noise conditions, freeze the detector and thresholds, and retain false alarms and misses. No production, application, O3, release or Zenodo changes; results remain local, uncommitted and unpushed.


## Follow-up: precise definition and settings

See structure diagnostic supplement for the exact rule, STFT settings, per-seed thresholds, per-scale counts and limits of the causal explanation. No new waveform experiment or detector change.


---

# Two known oscillations, template-free anomaly detection — 27 November 2026

Pre-execution protocol, source cc68b93fee699307e3314fce1bd4c9fe403c1e6e. Scope: anomaly detection of mixtures, not source separation, inverse waveform reconstruction, novel physical discovery or an information-theoretic limit for all methods. The unchanged MultiResolutionDetector receives ONLY mixture observations and an independent background. Component identities, carriers, labels and timing never enter fitting or detection; they are retained for evaluation only. STFT/clustering/background assumptions remain explicit even without an exact waveform template.

## Fixed data and calibration

Five new seeds22101..22105. Perseed three independent RNG streams SeedSequence([seed,1])calibration284pink windows,[seed,2]held-out200noise windows,[seed,3,unit]20paired mixture units.1024Hz,4s,4096samples,noise.generate_pink_colored sigma1 alpha1 knee16. Calibration norm_fraction0.30,85A/199B,targetFAP0.005. Freeze calibrations/hashes before target detection. No score/threshold tuning,veto,adaptive,monitor,Union or real data. Windows generated independently here, unlike prior continuous-sequence studies; amplitude variants/cases share noise perunit.

Eachunit draws one new pinknoise vector,integer carrier f uniform96..176 inclusive,three phasesuniform0..2pi. Identical Tukey0.15envelope supported1.25..2.25s. A=sin(2pi*f*t+phaseA)enveloped then scaled root-energySNR18relative to sigma1. Bfarcarrierf+96,Bclosecarrierf+2,independentphases,each separately scaledSNR18. Scale before summing; NEVER renormalize the mixture. Save all component/mixture energies, dotproducts, actual residualSNR and inputhashes. Any energy-dependent detection difference is not automatically a frequency-resolution effect.

Nine cases perunit: Aalone,Bfaralone,Bclosealone,AplusBfar,AplusBclose,AplusA,exact_cancel(A-A),near_cancel(A-0.95A),equivalent_single(2A). Also analyze the exact noise alone. Components cancel by vector negation, not approximate sin(phi+pi). AplusA and equivalent_single are byte-identical observations under different source descriptions; exact_cancel equals noise alone. These identities must hold in inputs and fullcoreoutputs (exceptsampleID), not merely detection status.

The cancellation case is NO_OBSERVABLE_ADDITION, not a detector miss or abstention: nonzero latentcomponents produce zero net addition. Nearcancel has root-energySNR0.9; inphase has36. Record energy/cross-term identity ||A+B||²=||A||²+||B||²+2<A,B>. Do not present different resultant energies as matchedSNR comparisons or pool pairedcases as independent injections. No progressive knowledge-removal algorithm is implemented: the anomaly detector has no component knowledge from the start.

## Evaluation

Count full-window nominations and candidate intersections with evaluation-only time interval1.25..2.25s and carrier diagnostic bandsf±4Hz,far(f+96)±4,close(f+2)±4. These are diagnostic bands, not strict physical spectral support of a finite tapered tone. One candidate may cover multiple bands; that is NOT evidence that two sources were recovered.

For pair morphology record whether TWO accepted candidates within the SAME STFTscale have disjoint frequency boxes,eachintersects the shared time interval and respective carrierband. Distinct IDs or different scales alone do not establish two resolved structures. Save per-scale outcomes and candidate counts. Even disjoint structures are not recovered waveforms or known physical sources. Evaluate the same bands on pairednoise-only outputs for accidental associations.

Report9cases separately (100units/case),100pairednoise controls and1000independent held-outnoise windows. No aggregateefficiency including exactcancellation; expose its zeroresidual status. Report actual rootenergySNR,per-scale maximal scores,thresholds,p-values,nomination,candidates,association and morphology. Limitedfrequency/duration/SNR choices do not establish arbitraryunknown-signal sensitivity. Passing mathematical tests does not prove scientificcorrectness.

## Checks and preservation

Beforemeasurement fixedarrayfixtures verify coherent/equivalent/cancel identities and energy sums. Independently reconstruct A/Bcalibration,rawscorestandardization,rank,p-values,allnomination/candidateband/morphologydecisions and pairednoise counts from savedrecords. Regenerate allwaveforms/hashes; assert no cross-stream noise reuse exceptexplicitpairing; compare directuncachedrawoutputs on first3calibration,first3held-outnoise andfirstunit all9cases perseed. Identicalinput/coreoutput checks mandatory; no post-hoc search for a resolvable frequencygap or retuning to improve a score.

UniqueUTC/UUID outputs,exactprotocol/scripts/dependency/source/environment/dirtyrecords,fullrawmaxima/calibrations/measurements/parameters/energies/errors,independentchecks andfigures. Preserve priorresearch and known failures. No O3/data/manifest/network/realwaveformaccess,production/app/test changes,commit/push,merge/release/Zenodo. Initialstatus:fixed before measurement.
