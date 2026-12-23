> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# GW170814 miss diagnosis: confirmed mechanisms and limits (2026-11-27)

Protocol. Source30849e8. Machine-readable decomposition. No new detector or calibration runs: read only the already saved records and exact three processed event-window arrays. No O3, new event, retuning or masking.

## Main correction: a window maximum is not necessarily the known event

| Site | Largest standardized score anywhere in4s | Largest score satisfying the original near-reference gate | Frozen threshold | Decision |
| --- | --- | --- | --- | --- |
| H1 |1.144807 |1.144807 |2.590544 |Miss, before veto |
| L1 |8.892396 |8.892396 |2.240084 |Detected; survives veto |
| V1 |3.619174 |0.664365 |4.006891 |Miss, before veto |

The V1 global winner is a long500ms-scale narrowband cluster spanning local2.4375..3.8125s,369..377Hz, peaklocal3.125s/374Hz. Reference local time is1.5s; the peak is1.625s late. It does NOT satisfy the original near_reference Boolean. The strongest V1 medium-scale cluster (z3.411794,peak3.15625s/376Hz) is also away from the reference. The largest near-reference V1 cluster has z0.664365 on the125ms scale.

Therefore the previous statement that V1's window p=5/496=0.01008065 is close toFAP0.01 must not be interpreted as almost recovering GW170814. That rank belongs to the off-time window winner. Lowering the threshold after seeing the known event could nominate that other structure without demonstrating recovery of the event. Its physical origin is not established here.

The fixed diagnostic gate is the PARENT gate: interval intersects local[1.0,2.0]s and35–250Hz. It is loose association, not identification of a gravitational wave or a newly calibrated ROI detector. No new regional p-value/significance is claimed.

## H1: the failure is after seed clustering and before candidate acceptance

H1 has131 seed-qualified clusters in the full window,21 satisfying the reference gate. Its strongest short-scale cluster is near the reference, local1.501953..1.537109s,48..208Hz,20bins; raw score123.224760 becomes z1.144807.

The conversion is z=(raw-background_median)/background_spread. H1's short-scale values are median68.621237,spread47.696722. The fixed z threshold2.590544 corresponds to raw score192.181715;123.224760 is insufficient. Medium-scale H1 raw36.047195 is below its raw boundary88.317264. Its strongest long-scale cluster is off-time/498Hz and even its standardized score is negative; the near-reference long-scale cluster is weaker.

This confirms the software mechanism without asserting that any particular raw cluster is the physical event. H1 was not unavailable, DQ-dropped or vetoed into a miss. Fragmentation/spectral response/noise may help explain its weak cluster statistic physically, but no causal intervention isolated these factors.

## L1: all three scales cross their frozen thresholds

L1 standardized maxima are8.580261(short),8.892396(medium),2.778833(long), all above2.240084. The maxima satisfy the reference gate and accepted candidates survive the original vetoes.

On the medium scale, H1/L1 background medians are31.827591/31.436325 and raw acceptance boundaries88.317264/87.882687, but observed raw maxima are36.047195/255.509778. Thus the directly observed difference is a much stronger clustered statistic in L1, not just a slightly different global threshold. This arithmetic comparison is not proof of the physical origin of that difference and does not justify using one site's calibration for another.

## V1: heterogeneous background and off-time narrowband structure

V1 normalization spreads are175.296(short),103.824(medium),219.478(long), larger than H1/L1's corresponding spreads. A large raw955.333 long-scale score becomes only z3.619174 against that background; the required raw boundary is1040.428.

Saved PSD-fit block median ASD over35–250Hz:
- H1:7.51948e-24 strain/sqrt(Hz).
- L1:7.27526e-24 strain/sqrt(Hz).
- V1:2.12770e-23 strain/sqrt(Hz), about2.83xH1 and2.92xL1.

These are descriptive spectral medians of a separate early PSD block, not event SNR or confidence intervals. They do not establish how much the actual wave projects onto each detector, nor isolate why a given event cluster is weak. The late374Hz feature must not be labelled instrumental/astrophysical solely from its shape.

## Figures and checks

Score decomposition.
Full-window winner locations.
Saved background ASD.
Raw acceptance-boundary table.

All472 saved raw cluster standardizations were independently recomputed to absolute tolerance1e-12; every per-scale/global maximum agrees with saved summaries. Input/source records and three event-array hashes match. Full-window plots display30–400Hz; gray/white reference gate and red global-winner boxes are diagnostic only. Where the same cluster wins both categories, outlines overlap. Shared visible-bin5/99.5percentile contrast does not alter data/detection.

No physical response causal explanation, new significance, detection criterion or software repair is established. Existing L09/L10 adaptive-calibration limitations are unaffected. Data/figures derive from GWOSC/LIGO/Virgo measurements underCC BY4.0; see the parent report for attribution. Original/local waveform arrays remain outsidegit.

## Research conclusion and next work

The saved replay now supports a more precise map: H1's strongest nearby structure does not reach the accepted background-tail score; L1 crosses on all scales; V1's apparent near-threshold maximum is from a later different-frequency feature, while nearby structures are much weaker.

Before making claims about causes of misses or overall efficiency, predefine any further diagnostic comparisons (window alignment, spectral conditions, fixed resolution) and calibrate/report all variants rather than selecting the best-looking output. This stage changes interpretation, not the detector, and cannot establish physical novelty.


---

# GW170814 cluster-map diagnosis — 27 November 2026

Full report and maps · Predefined protocol · Independent CSV/JSON check.

Unchanged H1/L1 event maps reproduce all286qualified raw clusters. Independent graph traversal verifies520components including singletons; all six normalized maps and1,345seed pixels are checked. Original source/input hashes match. No detector modification, calibration or new detection claim.

On the short scale, the strongest reference-associated H1 cluster has20cells and raw score123.225, below192.182; L1 has57cells and464.724, above174.589. Within the actual predefined reference cell region the largest component holds48.79%/76.58% of H1/L1 seed excess. Both sites touch12components (10qualified): simple component count does not establish H1 fragmentation. Medium-scale H1 also has less total seed content. Scattered seeds cannot all be identified as parts of the physical event.

Local temporal normalization differs between sites/regions, but no causal self-normalization loss is established. The report proposes an explicit one-missing-time-frame seed-link variant and a separate paired normalization control. Neither is implemented or accepted. Any detection variant requires full new background normalization/threshold calibration and independent evaluation; regional sums must not be compared with the old cluster threshold as if they recovered H1.

Four-second grid miss results remain unchanged. O3, original strain, other events, detector mathematics, article and CodeQL drafts were not touched. DNA-window idea remains deferred. Research aim: understand the measured mechanism, preserve failures and formulate tests rather than tune a known event into success.


---

# GW170814 window-grid diagnostic — 27 November 2026

The predefined four-phase check completed in H1 and L1. H1 remains missed at every phase; L1 remains detected before and after vetoes. The event-only original-calibration comparator gives the same classification. No detector settings were adopted or changed.

Full report and phase plot · Protocol · Independent saved-record verification.

The check verified1,280target-window decisions and1,160raw event-cluster standardizations under both calibrations. Zero phase reproduces the parent. Actual off-source exposure is600or604s per phase; rates are not pooled. These overlapping variants are not independent trials or an efficiency estimate.

This tests four-second grid placement plus window-local preprocessing/context. Integer-second shifts preserve the fine STFT hop phase and therefore do not test all possible STFT alignments. Physical causes remain unisolated. The original H1 miss remains a useful limitation; L1 recovery is robust to these tested shifts. No new astrophysical discovery, real-data FAR guarantee or adaptive repair is established. Original sources/history are preserved; no O3 access or new event.


---

# GW170814 bounded current-code real-data replay (2026-11-26)

Specified before execution. One additional known O2 event, three instruments. Previously examined epoch; repeatability/control, not blind discovery, population efficiency or independent confirmation.

- Source8f78ca5b141ea656957dc69aa275daac4d71eeb0, no detector/preprocessing/veto tuning.
- ONLY existing H1/L1/V1 GW170814 GWOSC4KHZ_R1 files, GPS1186739814..1186743910. Check SHA256 against results/ligo_experiment_003/data_provenance.json. Original files outside git.
- Exact historical exploratory partition: PSD1186739816..1186740056 (60windows), CalA1186740080..1186741360 (320), target1186741540..1186742180 (160), CalB1186742360..1186743908 (387). Each4s window has1s context. Verify block footprint separation; stop on missing windows rather than stitching gaps.
- Existing adapted_ligo_whitened: PSD fit to PSDblock ONLY,1e18 scaling, zero-phase30–380Hz Butterworth, antialias4096->1024Hz decimation. No hard frequency-bin mask and no added waveform.
- Frozen MultiResolutionDetector,FAP.01,norm_fraction.30,seed0;707 calibration observations ->212normalization/495threshold. CalB is AFTER the target: explicitly offline analysis, not causal adaptive deployment.
- Known reference1186741861.5; on-sourcewindow80 GPS1186741860..1186741864. Exclude padded overlaps with +/-16s from off-source;151off-source,8guard and1event window.
- Preserve raw decisions, empiricp and candidates. Apply the ORIGINAL reversible VetoConfig(glitch=True,line=True), preserve pre/post counts and reasons.
- Miss diagnosis: save full-precision per-scale raw/standardized maxima and ALL seed-qualified raw clusters on window80, including subthreshold ones. A below-threshold score explains the software decision, not its entire physical cause. Do not assume antenna response, sensitivity or spectral noise is proven causal.
- Coarse foreground coincidence ONLY: deduplicate by window IDs and require peak-time matching (50msH1-L1,65msVirgo pairs), separately raw/post-veto. No time-slide background, waveform-delay inference, FAR/significance, adaptive Workstation or historical calibration variants this step.
- Compare raw/post-veto event flags, scores, thresholds and off-source counts with the saved historical report; explicitly note changes or recipe agreement. Original saved array hashes absent; cannot verify historical bitwise execution.
- Save fresh UTC/UUID directory, input/source/protocol/driver hashes, quality/injection annotations, full timeline/candidate/diagnostic records, figures and independent verification. Original and processed event waveform files stay ignored underdata/derived; hashes saved.
- Block O3/manifest, nonallowlisted raw data, historical writes and network. Import historical helper module ONLY; never call its main/report writers. Record failures.
- Display fixed event +/-0.5s,30–380Hz with common disclosed visible-bin contrast; no detector score/threshold change. Show selected raw below-threshold boxes separately from accepted candidates.
- Data providerGWOSC/LIGO/Virgo, CC BY4.0:https://gwosc.org/events/GW170814/ and https://gwosc.org/acknowledgement/. Project MIT does not supersede data license.
- Save/push the evidence on development per owner standing request; no main merge, tag/release or Zenodo operation. Article drafting deferred.
