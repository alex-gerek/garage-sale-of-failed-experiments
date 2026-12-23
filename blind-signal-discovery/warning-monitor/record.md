> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# Warning-only regime monitor findings — 27 November 2026

Pre-run protocol · Full report/figures · Independent checks.

Source `6f4ccfa`, unchanged default `BackgroundRegimeMonitor`, warning-only sidecar. Five new continuous-sequence seeds, six paired cases, frozen reference and search calibration. No background updates, candidate suppression or production integration.

## Measured behavior

- Both chosen changes (level step and persistent spectral line) start a new warning on the first affected four-second observation in all five sequences, with no active warning immediately before the change. This is window-based notification timing, not a live-runtime benchmark or general detection guarantee.
- Stable noise produces five flagged windows in four episodes, across two of five sequences (2525 monitor-eligible windows). Flagged windows are not independent alarms; the nominal KS cutoff does not certify a long-horizon false-warning rate.
- Sparse transients: six flagged windows and five episodes. Repeated transients: seven flagged windows and six episodes. A hypothetical warning gate would remove2/47 and2/304 existing support-associated search recoveries, respectively. No such gate was applied.
- An intended continuous tone and the noise-line case have identical waveforms and warnings. The monitor identifies altered measurements, not physical origin. The persistent case represents five sustained episodes, not2200independent signals. Do not absorb these features into background automatically.
- Supplemental paired gain check: all2580stable/2xlevel-step search scores,p-values and nomination decisions are exactly equal, although monitoring warns. Raw-data change need not imply a changed normalized search statistic; this is a property of this factor-two control, not arbitrary gain-response invariance.

Strict pilot screens for zero stable episodes and zero extra transient warning windows fail; the change-delay screen passes. These exploratory criteria do not prove a mathematical bug or establish a deployment tolerance. Keep the monitor as a provisional diagnostic annotation, not a validated noise classifier, gate or recalibration trigger.

## Protocol qualification

The pre-run text inconsistently requires alternating families within each transient schedule AND identical injected waveforms at shared positions. At344/704/784 these conflict; the script follows within-case alternation and different families occur at those shared positions. Audit record preserves the issue. Comparisons of each case with its stable base remain descriptive; sparse-versus-repeated differences cannot be attributed solely to cadence. No silent protocol edit, rerun or seed replacement.

## Verification and scope

Checks pass5reference models,5search calibrations,15480monitor/search/sidecar records each,53711candidate records and24000regenerated input-window records.105independent Hann/NumPyFFT feature checks,90production prefix comparisons,90900independent KSfeature comparisons (maxBonferronipdifference~1e-15),and32small exact-enumeration oracle checks. Reference/source hashes unchanged; every candidate payload and search result preserved by hashes. These are scoped checks, not full pytest passes or proof of scientific validity.

One verifier syntax-preparation error was caught before execution and retained separately; measurements were not restarted. Graphs visually checked. No measurement interruptions, retuning, excluded cases, O3/data/manifest/network/real-waveform access, production/test edits or publication. Continuous colored windows are dependent; five paired seeds do not establish a real sensor monitoring budget. L09/L10 remain open. New results are local.

Next: define an application-specific warning budget and distinguish generic measurement changes from changes relevant to detector calibration. Any revised rule needs fresh independent sequences and a consistent signal schedule; preserve persistent-signal ambiguity and all candidates.


---

# Frozen warning-only regime monitor: independent sequence pilot — 27 November 2026

Pre-execution protocol. Source6f4ccfac7444fb01c2b19785e4236536559ce7dd. ONE existing BackgroundRegimeMonitor in causal_trailing mode with unchanged RegimeMonitorConfig defaults: local12,KSalpha0.005,driftZ3.5,CUSUMk0.75,h12,internal offset1.8,STFT128,existingfourbands. No tuning, extra confirmation filter, restart after alarm, recalibration, candidate suppression, detector/app/test changes or automatic adoption. The monitor produces generic distribution-change WARNINGS only, never noise-origin labels.

## Frozen reference, search detector and information limits

Five new seeds20101..20105. Each seed generates one continuous800*4096sample pink trace at1024Hz,sigma1,alpha1,knee16,SeedSequence([seed,1]); split into800four-second observations without per-window RMS renormalization. This is a jointly FFT-shaped periodic-boundary stochastic model, notIIDwindows. Reference0..283 is shared across six paired cases; freeze its284x6feature matrix, medians/scales and hash before target monitoring. Production feature equations are logMAD amplitude,absQ99/MADtail ratio and median logbandPSD20..80/80..160/160..280/280..450Hz.

Fit an unchanged MultiResolutionDetector on exactly the same initial284samples, norm_fraction0.30,85A/199B,FAP0.005. Freeze this calibration; use it unchanged for every target284..799 and every case. This separate search FAP has no equivalence to monitorKSalpha despite the same numeric0.005. No veto/adaptive/Union path is evaluated.

Warnings are annotations attached to untouched search measurements. Save candidate lists and actual core thresholds/p-values before annotation and prove their serialized content is unchanged afterward, including when warnings occur. Do not gate detection, remove exposure or train on target data. Monitorwarmup is not search unavailability.

## Six paired cases and fixed signals

1.stable:basepink,zeroaddedsource,no truechange.
2.level_step:noise2*basefromwindow360through799,noaddedtestsignals.
3.spectral_line:base+3*sin(2*pi*110*t+phase)from360;globaltime t,phaseoncefromSeedSequence([seed,2]);labelled NOISE-law change.
4.sparse_transients:stablebasepluschirp/burstalternating at[304,324,344,364,384,704,724,744,764,784],nochange innoise law.
5.repeated_transients:stablebaseplusalternatingchirp/burst atlist(range(288,800,8)),nochange innoise law.
6.persistent_signal:EXACTLYsameobservationsasspectral_line,butthetoneislabelledanintendedpersistentSIGNAL,notnoisechange. Truthlabelsneverentermonitor. This constructed ambiguity demonstrates that identical measurements cannot reveal different causal labels; it is not a real-event novelty or population-identifiability claim.

Transientroot-energySNR18 relative to std(originalnoisewindow),linear notdB/matchedfilterSNR. Existingdefaultlinear_chirp and fixedburstGaussian4096/Butterworth4zero-phase35..350Hz,Tukey0.15support1.375..1.625s. CleanRNG SeedSequence([seed,3,index,family_key0chirp/1burst]); sameinjectioninput at sharedindices across transient cases. Persistenttone amplitude3,support[0,4]s/110Hz,notSNR18. All candidates/support associations are diagnostics, not physical identification.

## Warning accounting and fixed horizon

Monitorprocesses516targets,with11warmupwindows(global284..294); first eligible full12-window assessment is295,available after its end1184s. Each later assessment uses at most the last12targetwindows and frozen reference. Save local/global indices and actual prefix. Existing min_latency_seconds4 describes an observation duration, not the48s first-full-history startup. No reset or reference replacement.

Report perseed/case: eligible windows,warningwindows,contiguous warning episodes/onsets/durations,anywarning indicator over this fixed horizon,trigger channels(KS/medianZ/CUSUM),dominant features. Stable warnings are false warnings relative to the known stable noise law. Do not call every flaggedwindow a new alarm. Per-feature Bonferroni is not a repeated-time false-warning guarantee; no naive pooled-binomial CI or claim of0.5%monitorFAP.

For truechanges report warnings before360,whetherwarningalreadyactive359,firstpost-changeflag and firstNEWepisodeafter360 separately. Delayseconds uses assessmentwindowEND minus changeSTART; same-windownotification has4sdelay,notzero. An alreadyactivefalseepisode cannot be credited as new detection. Save absence of a newepisode asnull,notzero latency.

Fortransients report warning overlap with signal windows,monitor-warmup signals,extra/suppressed warningwindows relative to pairedstableinput,postsignal warning persistence,and how many existing support-associated search recoveries WOULD be lost if warnings were used as a gate. This is an explicitly counterfactual tally; actual detector decisions/exposure remainunchanged. Signal-associated warnings are not themselves proof of a noise change or false scientific signal.

Persistent-signal and spectral-line warnings/core outputs must be identical despite different evaluation labels. Anywarning there must remain an ambiguity/credibility annotation, not permission to absorb a persistent signal as background. Persistent warnings are not scored as proof that the monitor is wrong about changed input statistics.

Strict exploratory desiderata, fixed beforemeasurement:zero warningepisodes in all5stable sequences; every level/line change starts a NEW warningepisode by371 (enddelay<=48s) with no activeprechange warning; zero additional warningwindows induced by sparse/repeatedtransients relative to stable. Report each separately. Failure rejects an unqualified deployable interpretation; even allpassing is only a small fixed-pilot screen. No significance test, superiority inference or revision of these gates after outcomes. Persistent ambiguity prohibits automatic noise classification regardless of other gates.

## Independent checks and preservation

Reconstruct reference medians/MADscales/fallbacks and allsavedfeature-derived z,CUSUM,localmedians,KSstatistics/minp,warningflags,warmup and episodes. Check KSstatistic by direct empiricalCDF and exact finite-sample two-sided p via independent integer-lattice path counting (12vs284) with caching of possibleDvalues; this validates numerical arithmetic under the KSmodel, not its applicability to dependent windows. If libraryfloatp differs nearzero retain tolerance and separately verify trigger classification; do not silently change productionKS.

Manualfeature oracle uses directHann128/hop64 NumPyFFT(noSciPYSTFTcall),medianDC,quantiles andbandmedians for first3reference and first3target windows perseed/case. Save/compare fullcore raw maxima/calibration/p/acceptedcandidate decisions; annotatedoutput must retain exactcandidate arrays. Productionmonitorprefixchecks at lengths12/76/96 againstfullassessmentprefix prove nofuturedependence for those prefixes; pairedstable/line prechange and full line/persistent identity are mandatory. Regenerate all24000input records,verifyreference hashes unchanged; record5seedsasreplicationunits,not30independentcases.

UniqueUTC/UUID outputs,exactprotocol/driver/dependency/source/environment/dirtyhashrecords,reference/corecalibrationfreeze,fullfeature/core/monitor/annotation/timeline outputs,errors,independentverification andplots/report. No originalresultoverwrite,O3/data/manifest/network/realwaveforms,productionedits,commit/push,main/release/Zenodo. Initialstatus:fixedprotocolbeforemeasurement;noadoptionorrealmonitoringbudgetcertification.


---

# Corrected cadence and warning-impact control — 27 November 2026

Pre-run protocol · Full report and figures · Numerical checks · Paired impact analysis.

Source `cc68b93`; five new seed traces, eight paired cases, unchanged default monitor and frozen core. This corrects the shared-signal protocol inconsistency from the earlier pilot, which remains preserved. No automatic gating, model updates or production changes.

## Corrected comparison

Repeated grid has64injections per seed. Sparse uses13slots from that grid, with families set by global slot parity. Both schedules alternate and all65shared probes acrossfive seeds have exactly the same waveform, support and core output. Warning flags differ at1/65shared probes. A hypothetical warning gate would remove2shared recoveries in sparse context and3in repeated context. This is a clean monitor-history comparison, not a changed core sensitivity. Do not compare raw65/65versus315/320as a causal cadence effect because the extra probes are different examples.

## Warning versus measured detector impact

- Across5160paired targets (stable->2xstep and sparse->2xstepwithprobes), scores,p-values,nomination and support-association decisions are exactly unchanged. Monitor nevertheless warns on2200changed-level windows. The gain warning is not evidence of additional impairment for this normalized statistic.
- Noise-only stationary and2xstep cases each give25/2580search nominations. The spectral-line case gives2204/2580. Similar warning flags therefore accompany very different impacts. These are descriptive controlled cases, not a trained reliability classifier.
- Baseline25/2580~0.969%also exceeds nominalFAP0.005numerically. This study does not establish nominal0.5%control, diagnose the discrepancy or permit a pooledIIDtest on correlated windows/shared calibration draws. Gain invariance is not calibration validation.
- In eachpositiveprofile65/65known-support associations are observed. With the line present,40of65already exist in exact pre-injection noise; only25are new associations and10are positive-only window nominations. Stable and2xstep controls have0pre-existing noise associations and65new ones. Support overlap remains weaker than physical identification even when newly introduced by a synthetic signal.
- Retrospective fixed12-window future-noise counts after episode onsets:stable2/75,level0/60,line60/60. Ranges unioned and onset excluded. This small dependent-sample comparison is not predictive validation or an automatic impact gate.

Stablemonitor counts:21flagged windows/9episodes in4of5sequences; sparse18/8,repeated26/13. No monitorbudget inferred. Both truechanges startanewwarning at360inall5seeds. Persistent-signal/noise-line waveform ambiguity remains exact. A warning indicates a difference from the reference, not its physical cause or permission to absorb it into noise.

## Verification and scope

Independent reconstruction passes5reference models,5calibrations,20640monitor/search/sidecar records each,83536candidate records and32000regenerated input-window records.135manualNumPyFFTfeatures,120prefixcomparisons and121200integer-pathKScomparisons (maxp difference~1e-15). Corrected65shared identities,195positive/noise pairs,10gain comparisons and5future-exposure fixtures checked independently. Candidate/reference/source hashes unchanged. These are scoped experiment checks, not pytest passes or scientific validity proof.

All40cases retained, no measurement/preparation failures, interruption, retuning or exclusion. Figures visually checked. No O3/data/manifest/network/realwaveforms,production/test changes, publication or adoption. Five paired seed units,twochosennoisechanges,SNR18families and a fixed horizon limit inference. L09/L10 remain open. New stage is local.

Decision: retain generic warning annotations and actual search outputs separately. Do not convert every warning into calibration rejection or count every positive association as identification of the injection. An operational impact rule requires a newly frozen application-specific budget and independent validation, including persistent-signal ambiguity and source-purity conditions.
