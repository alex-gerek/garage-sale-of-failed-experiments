> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

# Saved-map temporal peak persistence — 28 November 2026

Descriptive analysis only. No detector, gate, calibration or production behavior changed. Protocol, full report, frequency pairs and counts, case metrics.

## What was inspected

252saved1-second maps:216two-tone variants,24matched singles,12matched noise controls sharing12base noise/carrier/global-phase units.25frames/map,hop0.125s. All6300frames scanned across the full frequency axis for local maxima>=4 and pairs with an interior valley<=0.8*weaker peak. No accepted-cluster/anomaly/truth filter in blind extraction. Near2..3Hzpairs are a predeclared structural subset; all separations are also retained. The independent160+160negative maps were not saved and are not included.

Central9frames1.25..2.25s are used equally for signals and controls below. True-carrier matches (both errors<=0.5Hz) are evaluation-only annotations, not inputs to the tracker.

## Near the actual two tones

- Previously correct24cases: carrier-associated pairs occur in2..6central frames,median4.13/24have the SAMEfrequency pair in at least3consecutive frames.
- Previously unreturned187cases:140have at least one carrier-associated frame,median1(range0..6).24/187have an exact3-frame run;28/187if each frequency can shift<=1Hz per hop. These are not newly calibrated detections.
- Example88/90Hz: appears in5/9central frames but longest exact run3. With the same noise/carrier/global phase and second-tone amplitude0.5,88/90appears2/9and holds2frames; the original average returned no pair.

## Identical blind search in controls

For ANYnear2..3Hzpair anywhere on the map:19/24single-tone controls have a pair in at least one central frame;5have exact2-frame runs,1has3. Noise:7/12have at least one pair frame;2have exact2-frame runs,none3in this small set. One-tone carrier-anchored near-pair annotations show7/24with any frame and1with a3-frame exact run.

For unrestricted pair separation,ALL252records have at least one3-frame exact pair somewhere,including12/12noise controls. Permissive<=1Hz-step paths can last even longer in noise. Existence of stable arbitrary pairs is not a two-tone signature. These candidate patterns are not false-alarm rates of an adopted detector; controls are small and correlated across variants.

## Wrong peaks can be stable

Four earlier wrong134/139Hzpairs (true134.5/136.5) appear5,5,2,3of9central frames,with longest exact runs3,3,1,2. Their single-tone control also contains134/139in4central frames,longest2. Noise has139Hzalone above4in2central frames but lacks a qualifying134Hzpartner. Thus persistence does not eliminate the noise/leakage ambiguity.

The earlier wrong86/89pair (true86/88) lasts5central consecutive frames,6over the full map. Its second frequency is still wrong by1Hz. A persistence-only3or5frame rule would keep that error.

## Stability versus jumps

Exact trajectories repeat frequency bins; permissive trajectories allow1Hz per-component steps and may stitch branches. Per-frame strongest-pair selection is different: it can jump between unrelated frequency regions. For near pairs in the24correct group,8of79adjacent strongest-pair transitions move>1Hz in at least one component; among187previous no-pair cases66of236do. These aggregate shared variants,not independent transitions. Largest jumps reflect different selected structures,not physical oscillators moving hundreds ofHz.

One-second windows overlap87.5%. Three consecutive frames span0.25s between centers and1.25s of union support; five span0.5s and1.5s. They are not3or5independent confirmations. This descriptive longest-path study is retrospective,not streaming-latency or source-identity validation.

## Preservation and next decision

Separate verificationPASS:252maps,6300frames,205439retained pair-gate records,3024exact/jitter recurrence checks;529parent artifact hashes unchanged. Full frequencies,times,paths,gate lists,control comparisons and both figures retained. Figures visually inspected. No waveforms or maps regenerated,no tuning,exclusions,O3,commit,push,mainmerge,release orZenodo.

Possible next question: a truth-blind persistence rule that avoids both transient noise and stable wrong companions. It needs its own fixed operating criteria,independent calibration and new controls. No such rule is adopted or validated here; two peaks are not two reconstructed source waveforms or music stems.


---

# Saved-map temporal peak persistence — descriptive protocol

28 November 2026. Owner requested temporal frequency-pair stability on two-tone,one-tone and noise controls WITHOUT detector changes. Consult BSD-23/24: mean spectra can suppress transient peaks, and one repeated139Hzfeature gives wrong pairs. New question is persistence/drift on the SAME saved maps, not a new signal-search benchmark. All viewed inputs are development evidence. No new waveform generation, map reconstruction, threshold fitting, detector deployment, O3, commit or push.

## Input and availability boundary

Read only W1(1-second) NPZ traces from matched run20261128T115035Z_bf957291:216two-tone variants,24matched single-tone controls,12matched noise controls;252maps share12independent noise/carrier/global-phase base units. Complete maps have511interior frequency bins1..511Hz,25frame centers0.5..3.5s,hop0.125s. Parent phase/ratio/grid matrix and energy normalization unchanged. The160independent noise and160independent one-tone negative-control maps were NOT saved; they are not part of this temporal analysis. Analysing them later would require separately recorded exact-hash regeneration/unchanged map computation. Do not represent36matched controls as320independent controls.

## Fixed truth-blind per-frame diagnostics

For EVERY saved frame over the full frequency axis, find strict local maxima of normalized excess power Z using the same scipy find_peaks default as the earlier diagnostic. Keep maxima with height>=4. Enumerate all unordered distinct peak pairs with at least one interior frequency bin (index gap>=2) and an interior valley<=0.8*smaller peak. Pair score=min(two heights); do NOT add an anomaly,accepted-cluster or true-frequency filter. These are descriptive spectral structures, not detector claims. Save every retained peak/pair and the rejected-gate counts; one frame can contain many pairs.

Run two predeclared structural views: ALL separations and NEAR pairs with separation2..3Hz inclusive. Near is a morphological category scanned over ALL carrier positions, not a supplied true frequency or a calibrated search for two known tones. It enables like-for-like comparison of nearby peaks in controls; full-range findings remain visible. Do not choose a category after inspecting results.

Track exact-bin persistence: same sorted frequency pair in consecutive frames, no skipped frames. Track permissive drift persistence: directed links only between adjacent frames if both sorted component frequencies move at most1Hz; choose longest path ending at each pair, ties by smallest sum of absolute component steps then lexicographically smaller previous pair. The path may branch/stitch candidates; this is not physical component identity. Save best exact and best permissive paths, frequencies, per-step shifts and per-frequency span. Select longest path overall, then highest weaker-endpoint height, then lexicographic endpoint. No gaps bridged. A lost pair ends a track.

Also select the highest-score pair PER FRAME (ties by sorted frequencies) and report its jumps across adjacent frames, including large jumps. This answers whether blindly choosing strongest structures hops around; absence breaks the transition. Do not conflate it with the best retrospective longest path, which is selected after viewing the full sequence.

## Evaluation-only annotations and reporting

Only AFTER blind pair enumeration/tracking, annotate two-tone candidates with one-to-one matching to both true carriers within0.5Hz. For single-tone controls annotate pairs containing one peak within0.5Hz of their single true carrier; the other peak is potentially extraneous, not a recovered source. Noise has no carrier annotation. Keep whole-map blind persistence counts for all three groups.

Report full25frames and fixed central9frame centers1.25..2.25s for every group; the latter matches prior analysis and is applied identically to controls. It is an evaluation interval, not an input to blind full-map peak enumeration. For each case record frame counts, exact observed pair frequencies, longest exact/jitter run, longest carrier-associated run and strongest-pair jumps; attach the original24strict-success/5wrong/187no-pair group only after extraction.

Summarize run-length thresholds1,2,3,5descriptively for ALL and NEAR pairs, not as chosen classifier gates. Longest runs from highly overlapping windows are NOT independent confirmations. One-second windows overlap87.5%; a K-frame track has center span(K-1)*0.125s and union support1+(K-1)*0.125s. Frequency constancy of noise peaks can occur from shared samples. Small matched controls do not certify a false-claim probability. Twelve bases,shared variants,chosen amplitudes and known stationary generator limit inference.

For the5previous wrong pairs additionally report persistence of the exact frequencies that were previously returned (134/139 four times,86/89 once), and inspect the same pair on their noise and single-tone maps even when those controls have no accepted cluster. No frequency matching is used to create the general blind tracks.

## Preservation and verification

Fresh UTC/UUID output folder, archived protocol/script, parent hashes, all frame lists/track summaries,caseCSV,frequencyCSV,aggregate tables,plots and report. No maps or parent reports overwritten. Independently check pair gates,tracking recurrences,frequency-step constraints,frame/time arithmetic,counts and parent hash integrity. Retain null/negative outcomes. Figures describe selection rules and truth annotation. Any new persistence-based decision rule would need a separate protocol,independent calibration and new false-claim evaluation; none is adopted here.
