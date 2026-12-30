# Index by project

131 failed experiments. See also: [by verdict](VERDICTS.md), [lessons](LESSONS.md), [glossary](docs/GLOSSARY.md).

## Snip

73 experiments.

### Background and repetition

| Experiment | Verdict | What happened |
|---|---|---|
| [Stereo centre as a voice cue](snip/stage1-001/README.md)<br>`stage1-001` | Did not work | The centre cue took music with it (instrumental SI-SDR only +1.9 dB on set A and -0.9 dB on set B validation) and made the combination worse than repetition alone. |
| [Similar frames as the background](snip/stage1-002/README.md)<br>`stage1-002` | Did not work | 7.0 dB more voice left and 5.1 dB less SI-SDR on set A development than with the fixed period. |
| [A second, chord-cycle period](snip/stage1-003/README.md)<br>`stage1-003` | Did not work | On set A development it left 3.1 dB more voice and lost 2.0 dB SI-SDR against the shorter period alone. |
| [Low-rank background (RPCA)](snip/stage1-011/README.md)<br>`stage1-011` | Did not work | 6.1 and 9.2 dB more voice left than the existing method on the main set, at two settings. On the other sets it was worse as well. |
| [Spread across repeats](snip/stage1-012/README.md)<br>`stage1-012` | Did not work | Weighted AUC 0.627 on the deciding set; the gate was 0.75. |
| [Four remedies for Snip's loss of clean voice](snip/stage1-019/README.md)<br>`stage1-019` | Helped, but not safely | The best change of the estimate gained 0.5 dB, another gained nothing, and a guard never acted on a real voice. The change of the lowest band helped most sets, but one song lost 1.02 dB against a limit of 1.0 dB. |
| [Lower crossover with a kick guard](snip/stage1-020/README.md)<br>`stage1-020` | Helped, but not safely | The guard fired 12 to 50 % of the time, even on voices without music, and kept only part of the gain. Some female voices lost 0.4 to 0.7 dB. |
| [Voice register and the low crossover](snip/stage1-021/README.md)<br>`stage1-021` | Did not hold up | The effect did not repeat: -0.21 dB voice left for the male family, -0.04 dB SI-SDR for the female ones. |
| [Cap one background with the other](snip/bgcap-001/README.md)<br>`bgcap-001` | Helped, but not safely | Less voice in the music (-0.81 and -0.67 dB) but more music in the vocals (+0.59 and +1.08 dB), in every group. |
| [A second pass over Snip's own result](snip/secondpass-001/README.md)<br>`secondpass-001` | Helped, but not safely | Voice left in the music fell by about 1.3 dB, but music in the vocals rose by 0.60 and 0.71 dB against a limit of 0.30 dB. Even the true instrumental as the background raised it by 0.55 and 0.41 dB. |

### Hand-made cues for the voice

| Experiment | Verdict | What happened |
|---|---|---|
| [Brightness slope as a voice cue](snip/stage1-005/README.md)<br>`stage1-005` | Did not work | The validity check failed: a dark tone under noise 30 dB quieter already read as voice-like. An exploratory check gave AUC 0.47, no better than chance. |
| [Consonants and breath against drums](snip/stage1-006/README.md)<br>`stage1-006` | Did not work | AUC 0.70 against a gate of 0.80. Used as a mask, it left 2.9 dB more voice in the high band. |
| [Are backing vocals the problem?](snip/stage1-010/README.md)<br>`stage1-010` | Did not work | They did not: median retention was 0.31 for the lead and 0.26 for backing vocals. All three hypotheses failed. |
| [Calibrate on stretches without a voice](snip/voice-free-001/README.md)<br>`voice-free-001` | Did not hold up | It predicted the profile on one set only (median rank correlation 0.74); on the second set it failed. |
| [Common motion of the harmonics, first version](snip/comod-001/README.md)<br>`comod-001` | No answer | The feature followed the position of the bin itself: it scored 0.96 on white noise. The step was stopped and its hypothesis was never tested. |
| [Common motion with the pitch taken from the mix](snip/gmix-001/README.md)<br>`gmix-001` | Did not work | Relative gain -0.0028 against a bar of 0.05. More than half of the frames called voiced in the mix (54 %) were not voiced in the voice itself. |
| [The same chain with a reference pitch](snip/gmix-002/README.md)<br>`gmix-002` | Did not work | Relative gain +0.0094, positive in 14 of 16 groups, but the bar was 0.05. |
| [Stereo relations as extra inputs](snip/stereo-001/README.md)<br>`stereo-001` | Did not work | Mean gain -0.0006 where a gain above zero was needed. The rule used here was later found unable to pass anything; under the corrected rule the family failed again. |
| [Fine timing inside long frames](snip/onset-001/README.md)<br>`onset-001` | Did not work | Mean gain +0.000017: positive, but far too small. |
| [Slow loudness modulation](snip/envmod-001/README.md)<br>`envmod-001` | Did not work | Mean gain -0.00006, ahead of the working mask in 4 of 16 groups. |
| [Relative speed of frequency change](snip/fsfrscreen-001/README.md)<br>`fsfrscreen-001` | Did not work | Relative gain +0.00049 against a bar of 0.05, although the cue covered 60.8 % of the remaining error. |
| [Voice lost when an instrument enters](snip/oldnew-001/README.md)<br>`oldnew-001` | Did not work | Supported in 2 of 9 groups. Those cells hold 2.23 % of the lost voice. |
| [A learned dictionary of the accompaniment (NMF)](snip/ceiling-001-nmf/README.md)<br>`ceiling-001-nmf` | Did not work | 1.4 dB more voice left than Snip on one set and 5.1 dB more on the other. The dictionary from the true instrumental also left more voice than Snip. |
| [Tones that move together, without a pitch](snip/together-001/README.md)<br>`together-001` | Did not work | Tested on artificial sounds only. The first version also accepted tones that moved at the same rate, but not together. With the repaired version, the share of accepted tones from the voice-like sound fell sharply beside a steady chord that was nearly as loud. It also accepted an instrument with vibrato. |
| [A dictionary of voice colours](snip/timbre-001/README.md)<br>`timbre-001` | Did not work | The dictionary was too coarse. The music came out worse with the correction than without it. |

### Broken measurements and rules

| Experiment | Verdict | What happened |
|---|---|---|
| [The screen that nothing could pass](snip/screencal-001/README.md)<br>`screencal-001` | No answer | No control passed. With the noise level measured here, the score could not rise above about 0.065, and the bar was 0.10. |
| [Is it always the same song that breaks?](snip/songtable-001/README.md)<br>`songtable-001` | No answer | Four of the changes broke a limit on every song, so they could not show which song is hard. The other two gave too few cases. |

### Harmonic fill

| Experiment | Verdict | What happened |
|---|---|---|
| [True pitch on top of Snip](snip/ceiling-002-harmonic/README.md)<br>`ceiling-002-harmonic` | Helped, but not safely | The required +1.0 dB SI-SDR on both sets was not reached. Filling the harmonics cut the voice left by about 16 to 17 dB, but the instrumental SI-SDR fell or stayed level. |
| [Harmonic fill with an estimated pitch](snip/hfmix-001/README.md)<br>`hfmix-001` | Helped, but not safely | Voice left fell by 11.4 to 11.6 dB on the two main sets, but the instrumental lost 2.6 to 3.1 dB SI-SDR and music in the vocals rose by 5.6 to 6.6 dB. |
| [A softer harmonic fill](snip/softfill-001/README.md)<br>`softfill-001` | Helped, but not safely | No strength passed. At the weakest one, 0.55 to 0.83 dB less voice cost 0.86 to 1.12 dB more music in the vocals. |
| [Fill only the prominent harmonics](snip/cellfill-001/README.md)<br>`cellfill-001` | Did not work | Choosing was worse than not choosing: 4.7 to 6.7 dB more voice left, on all 35 records at every threshold. |

### Models and training

| Experiment | Verdict | What happened |
|---|---|---|
| [Predict the voice from the whole spectrum](snip/stage1-013/README.md)<br>`stage1-013` | Helped, but not safely | Better ranking (AUC 0.710 and 0.629 against 0.651 and 0.590) but larger errors in value. |
| [Logistic model anchored to the mask](snip/stage1-014/README.md)<br>`stage1-014` | Helped, but not safely | The ranking of cells improved on both sets (AUC 0.705 against 0.651, and 0.723 against 0.590), but one set needed 0.75. The predicted voice shares were less accurate on both (mean error 0.108 against 0.099, and 0.244 against 0.229). |
| [One frozen test of the logistic correction](snip/stage1-015/README.md)<br>`stage1-015` | Did not work | Voice left rose by 0.8 to 3.6 dB on every set, and 10 of 35 mixes lost more than 1 dB SI-SDR. |
| [More context or convolution in the small network](snip/stage1-017/README.md)<br>`stage1-017` | Did not work | Neither beat the plain network (-0.20 and -0.12 dB). On the owner's live voice every model was worse than the existing mask on all 17 mixes. |
| [First model trained on live voices](snip/clean-pool-001-phase1/README.md)<br>`clean-pool-001-phase1` | Helped, but not safely | The averages on real songs improved, but the instrumental under the owner's voice lost 0.71 dB against a limit of 0.2 dB. |
| [Training shares and looped music](snip/clean-pool-001-phase2/README.md)<br>`clean-pool-001-phase2` | Did not work | The owner's-voice penalty did not move (-0.62 and -0.64 dB). Loops explained only part of the gap to generated songs. |
| [Is it because the voice was not sung to this music?](snip/clean-pool-001-aligncheck/README.md)<br>`clean-pool-001-aligncheck` | Did not work | Swapping singers cost nothing (+0.04 dB). The penalty stayed with the owner's recording (-0.89 dB). |
| [One sealed test, missed narrowly](snip/clean-pool-001-test/README.md)<br>`clean-pool-001-test` | Helped, but not safely | Eight of nine bars passed. The worst song family lost 0.561 dB SI-SDR against a limit of 0.5 dB, so the model was not used. |
| [Train on the finished sound](snip/objective-001/README.md)<br>`objective-001` | Did not work | +0.07 dB instrumental SI-SDR on one set and -0.02 dB on the other. |
| [Stop training early](snip/earlystop-001/README.md)<br>`earlystop-001` | Did not work | It left more voice (+0.86 and +0.76 dB) and lost a little SI-SDR on both outputs. |
| [Extra weight on the band averages](snip/bandloss-001/README.md)<br>`bandloss-001` | Did not work | +0.04 dB and +0.01 dB instrumental SI-SDR; the pattern inside the bands got worse. |
| [A small memory of the last moments](snip/tempctx-001/README.md)<br>`tempctx-001` | Did not work | On the second set both outputs lost 0.23 dB SI-SDR; on the first nothing changed. |
| [Training on voices over other songs](snip/remixsel-001/README.md)<br>`remixsel-001` | Helped, but not safely | All set averages passed (+0.27 dB), but one song got 0.553 dB more music in the vocals against a limit of 0.5 dB. |
| [Average two trained models](snip/ens2-001/README.md)<br>`ens2-001` | Helped, but not safely | SI-SDR rose by about 0.14 dB, but the voice left rose by 0.24 and 0.13 dB, and group limits broke. |
| [Training on voice alone and music alone](snip/cleansrc-001/README.md)<br>`cleansrc-001` | Helped, but not safely | SI-SDR about zero on both sets, and four songs broke their limits, the worst by 1.10 dB. A voice on its own was kept better. |
| [Almost twice as many singers](snip/expand-001/README.md)<br>`expand-001` | Helped, but not safely | SI-SDR gained 0.03 to 0.07 dB and the voice left rose by about 0.53 dB against a limit of 0.30 dB. |
| [Translate the clean-voice code into the mix code](snip/lexkey-001/README.md)<br>`lexkey-001` | Helped, but not safely | Relative gain 0.063, above the bar of 0.05, but it helped in only 8 of 16 groups. The rotation added about 0.007 over a plain shift. |
| [A corrector trained on the model's own errors](snip/ctxcorr-001/README.md)<br>`ctxcorr-001` | Did not work | Band errors grew in every group (1.4 to 2.3 times), and the voice left rose by 1.9 to 5.1 dB. |
| [Does any such corrector transfer to new songs?](snip/ctxcorr-002/README.md)<br>`ctxcorr-002` | Did not work | Still worse: errors 1.30 times larger without context and 1.6 times larger with it. |
| [A strongly regularised linear corrector](snip/ctxlin-001/README.md)<br>`ctxlin-001` | Did not work | Error 0.997 and 0.974 of the base; 79 % of the better gain came from one singer. |
| [Where a wider network gains](snip/capsplit-001/README.md)<br>`capsplit-001` | Did not work | Band averages gave 73 to 97 % of the improvement. |
| [Average the weights of two models](snip/landscape-001/README.md)<br>`landscape-001` | Did not work | The average was 64 % worse on real training data than the working model, and 3.1 % worse on held-out songs. |
| [Is natural-gradient training worth building?](snip/natgrad-001/README.md)<br>`natgrad-001` | Did not work | Early in training the exact direction promised a little more than the working one. The cheap approximation was not faithful enough (0.61 to 0.68, needed 0.7), and one exact step would take about 0.6 of the computation of a whole training. |
| [Whiten the inputs](snip/whiten-001/README.md)<br>`whiten-001` | Did not work | Training error fell by 11 to 12 %, but held-out error rose by 31.8 and 29.8 %. |
| [A network four times wider](snip/wide-001/README.md)<br>`wide-001` | Helped, but not safely | All set averages passed (+0.03 to +0.18 dB), but two songs broke three limits, by up to 0.84 dB against 0.5 dB. |
| [Recalibrate a timid mask](snip/maskcal-001/README.md)<br>`maskcal-001` | Did not work | The fitted curves were almost straight lines (slopes 0.95 to 1.00), and the finished sound of five test excerpts barely changed. That narrow check passed, but the full product test was not run, because its failure was clearly predictable. |
| [Fifteen recorded songs and mixes for training](snip/realsongs-001/README.md)<br>`realsongs-001` | Did not work | The music did not come out better. On one test set more music got into the voice, on the other more voice stayed in the music. |
| [Training with quieter voices](snip/quiettrain-001/README.md)<br>`quiettrain-001` | Did not work | The training error on these examples fell. On singers the network had never heard, a quiet voice gained less than we had asked, and on one set more voice stayed in the music. |
| [Two wider models that decide together](snip/widepair-001/README.md)<br>`widepair-001` | Did not work | On the excerpts where the first one had failed before, the pair still let too much music into the voice. By our rule the test stopped there. |
| [A small network of another shape](snip/convnet-001/README.md)<br>`convnet-001` | Did not work | On singers it had never heard, it separated worse than our present network, and more voice stayed in the music. |

### Recent corrections of the Snip mask

| Experiment | Verdict | What happened |
|---|---|---|
| [A stereo correction at the output](snip/stereoout-001/README.md)<br>`stereoout-001` | Helped, but not safely | Every set average improved (+0.28 to +0.41 dB instrumental SI-SDR), but three songs with real voices kept more voice in the music, up to +2.14 dB. |
| [Predict which voices the correction harms](snip/voicepos-001/README.md)<br>`voicepos-001` | No answer | The estimate itself was accurate. No natural record used for fitting was harmed, so no limit could be set. |
| [A fixed limit for that switch](snip/guard-001/README.md)<br>`guard-001` | No answer | Only 1 of 16 voices was harmed; at least 5 were needed to judge the limit. |
| [Is it worth building a time-and-frequency network?](snip/tfread-001/README.md)<br>`tfread-001` | No answer | No comparison in them showed a gain from the second direction alone, and the published models far exceed our computing limit. |
| [Neighbours in time and frequency together](snip/nbrscreen-001/README.md)<br>`nbrscreen-001` | Did not work | The advantage was +0.008 and +0.006; the bar was +0.010. Time alone and frequency alone each helped in all 16 groups. |
| [A small correction from neighbouring moments](snip/timebin-001/README.md)<br>`timebin-001` | Helped, but not safely | The order of cells improved (0.273 to 0.354), but music in the vocals rose by 0.537 dB against a limit of 0.50 dB. |
| [Where the drums enter the vocals](snip/drumleak-001/README.md)<br>`drumleak-001` | No answer | One of the two required sets had only three songs with drums, fewer than the four set as a minimum. |
| [Smooth the decisions over time](snip/flicker-001/README.md)<br>`flicker-001` | Did not work | Both ways left more voice in the music on all tested records. |

### Questions about songs and recordings

| Experiment | Verdict | What happened |
|---|---|---|
| [A compressor before the separation](snip/comptime-001/README.md)<br>`comptime-001` | No answer | The mild setting met our rule for a small change of the averages. The strong setting fell between the rule for harm and the rule for a small change, so for the strong setting there is no answer. |
| [Which instruments slip into the voice?](snip/instrleak-001/README.md)<br>`instrleak-001` | Did not work | No class that we tested met the rule on both sets of songs. A promising result on one set was not confirmed under the rule on the other. |
| [Do placement or repetition explain why backing voices stay?](snip/backing-001/README.md)<br>`backing-001` | Did not work | Both differences pointed the expected way on average, but both stayed below our bar. |
| [Take away a constant offset](snip/offset-test-001/README.md)<br>`offset-test-001` | Helped, but not safely | The clicks at the ends went away. But where digital silence stood beside the offset, the correction made a new one. |

## PHARMAKON

24 experiments.

### Mastering chain

| Experiment | Verdict | What happened |
|---|---|---|
| [First resonance meter](pharmakon/resonance-v1/README.md)<br>`resonance-v1` | Did not work | Several of its strongest finds lay almost exactly on musical notes, such as C7 at 2093 Hz. In clean test songs the same kind of meter gave only false alarms. |
| [Same loudness before the tape stage](pharmakon/tape-loudness-reference/README.md)<br>`tape-loudness-reference` | Did not work | The spread of distortion between tracks grew from 7.8 to about 11 dB. One track with very high peaks made the difference. |
| [One phase shift for kick and bass](pharmakon/legacy-sub-sync/README.md)<br>`legacy-sub-sync` | Did not work | On 30 synthetic runs the sub level fell by 0.45 dB on average and by 1.17 dB at worst. |

### Track map

| Experiment | Verdict | What happened |
|---|---|---|
| [Special handling of the last bars](pharmakon/map-edge-treatments/README.md)<br>`map-edge-treatments` | Did not work | All three lowered the benchmark: boundary score 0.97 fell to 0.86-0.92, and held-out labels 92 % fell to 81-84 %. |
| [Recognise a kick by its falling pitch](pharmakon/kick-pitch-sweep/README.md)<br>`kick-pitch-sweep` | Did not hold up | It worked on clean sounds and removed true kicks in real mixes: recall 0.68, 0.13 and 0.16. |
| [Is somebody singing? Read from the full mix](pharmakon/mix-vocal-presence/README.md)<br>`mix-vocal-presence` | Did not work | Best AUC 0.68 and 0.66 for presence, 0.62 and 0.64 for entries and exits. |
| [Vocal entries from the split vocal](pharmakon/map-vocal-entries/README.md)<br>`map-vocal-entries` | Did not work | The entry score was 0.26 at best. In some songs the vocal stem was louder without a voice, because a synth lead had moved into it. |

### Splitting a mix into stems

| Experiment | Verdict | What happened |
|---|---|---|
| [The low-band window for the whole range](pharmakon/long-window-everywhere/README.md)<br>`long-window-everywhere` | Did not work | Vocals scored -9.1 dB instead of -8.4 dB: consonants and short syllables were taken for drum hits. |
| [Subtract what repeats every bar](pharmakon/bar-repetition/README.md)<br>`bar-repetition` | Did not work | Vocals gained 0.1 dB at best and the rest lost 3.7 to 8.7 dB. |
| [Follow the pitch of the voice in the mix](pharmakon/pitch-contour-on-mix/README.md)<br>`pitch-contour-on-mix` | Did not work | Vocals -13.0 dB against -8.4 dB for the existing split. With the true pitch it reached -3.3 dB, but the tracker was right in only 30 % of voiced frames. |
| [Two quick fixes for the leaking voice](pharmakon/quick-leakage-fixes/README.md)<br>`quick-leakage-fixes` | Did not work | The first cost 0.3 dB for one point less voice. The second lowered the purity of the vocals from 19 to 16 %. |
| [Other ways to make the stems add up](pharmakon/simplex-variants/README.md)<br>`simplex-variants` | Did not work | Smoothing cost the vocals 0.25 and 0.70 dB. The full share made Other worse on 10 of 16 tracks, the softer share was worse on 5 of 16. |
| [Give the bass its upper harmonics back](pharmakon/bass-harmonics/README.md)<br>`bass-harmonics` | Helped, but not safely | Bass gained 1.07 dB on average, but Other lost up to 0.86 dB, and all stems were safe in only 6 of 10 songs. |
| [Protect bass notes from the kick gate](pharmakon/kick-gate-tracked-bass/README.md)<br>`kick-gate-tracked-bass` | Did not work | Worse on 3 of the first 4 songs, by up to 1.6 dB. With the true pitch it helped 9 of 10 songs. |
| [Move whispers from Drums to Vocals](pharmakon/whisper-out-of-drums/README.md)<br>`whisper-out-of-drums` | Helped, but not safely | Drums got cleaner on all 16 songs (+0.1 to +0.25 dB), but the vocals of some songs lost up to 3.4 dB. |

### Cutting the voice out by its pitch

| Experiment | Verdict | What happened |
|---|---|---|
| [Favour voice-like sound before tracking](pharmakon/voice-likeness-weighting/README.md)<br>`voice-likeness-weighting` | Did not work | Pitch accuracy went from 0.402 to 0.393. |
| [Cut the tracked voice from Other](pharmakon/hybrid-comb-cut/README.md)<br>`hybrid-comb-cut` | Helped, but not safely | Every variant that removed real leakage hurt Other on the development songs. With the true pitch it gained 0.66 dB and leakage fell from 24.7 to 13.7 %. |
| [A better pitch tracker](pharmakon/tracker-v2/README.md)<br>`tracker-v2` | Did not work | Pitch accuracy rose from 0.402 to 0.523, but Other still lost about 2 dB. The careful version lost 0.9 dB. |
| [Decide when the voice sings](pharmakon/voicing-detector/README.md)<br>`voicing-detector` | Helped, but not safely | The safe ones removed 0.1 to 0.4 points of leakage. Those that removed more made Other worse on most tracks. |
| [Limit how much each cut may take](pharmakon/per-bin-cap/README.md)<br>`per-bin-cap` | Did not work | Every variant was worse than the plain split on 9 of 10 tracks. |
| [A trained detector on unseen songs](pharmakon/fitted-detector-test/README.md)<br>`fitted-detector-test` | Did not hold up | Mean change -0.02 dB; one song lost 0.26 dB. On development songs it had gained 0.16 dB. |

### What makes a voice a voice

| Experiment | Verdict | What happened |
|---|---|---|
| [Voice or guitar, by the shape of a note](pharmakon/voice-vs-guitar-shape/README.md)<br>`voice-vs-guitar-shape` | Did not work | AUC went from 0.787 to 0.783. |
| [Human vibrato is uneven](pharmakon/vibrato-irregularity/README.md)<br>`vibrato-irregularity` | No answer | The question could not be tested: synths had vibrato in only 6 % of their clean frames and in none of the mix. Against instruments played by people, the unevenness of the rate did not help (AUC 0.51 clean, 0.59 in the mix). |
| [Harmonics that move together](pharmakon/coherent-fm/README.md)<br>`coherent-fm` | Did not work | It removed the false movement of synths (16 to 3 % of frames), but also most of the voice's own (51 to 17 %). The detector did not improve (0.902 to 0.901). |

## Blind Signal Discovery

20 experiments.

### Early versions

| Experiment | Verdict | What happened |
|---|---|---|
| [Version 0.2 on four untouched events](blind-signal-discovery/v02-holdout/README.md)<br>`v02-holdout` | Helped, but not safely | Version 0.2 found 2 of 4 events against 1 of 4, but false alarms per window rose from 1.61 to 2.57 %. |
| [Skip the time when the noise changes](blind-signal-discovery/v03-regime-gating/README.md)<br>`v03-regime-gating` | Helped, but not safely | It calmed noise storms, but detection of a steady 80-second tone fell from 100 to 30 %, and to 10 % in the other mode. |
| [Relearn the background after a change](blind-signal-discovery/v03-adaptive-phase2/README.md)<br>`v03-adaptive-phase2` | Did not work | Three of six criteria failed: surviving false alarms 2.17 % against 1.5 %, chirps after recovery 80 % against 90 %, and 4.97 % against 2.0 % on real data. |
| [The second adaptive design](blind-signal-discovery/v03-adaptive-phase2b/README.md)<br>`v03-adaptive-phase2b` | Did not work | Three of seven criteria failed. No clean chirp was recovered after the change, and two of three known recordings were missed. |

### Learning the background safely

| Experiment | Verdict | What happened |
|---|---|---|
| [The background learned the signal](blind-signal-discovery/adaptive-contamination/README.md)<br>`adaptive-contamination` | Did not work | Four injected signals entered the background sample. The threshold rose to 163.8 and six later signals were missed. With clean noise in their place it fell to 1.66 and five of six came back. |
| [Combined search after a noise change](blind-signal-discovery/post-shift-union/README.md)<br>`post-shift-union` | Did not work | It raised an alarm on 127 of 127 noise windows; one of its parts alone raised none. |
| [Refuse suspicious background blocks](blind-signal-discovery/tail-quarantine/README.md)<br>`tail-quarantine` | Did not work | It refused all three noisy backgrounds, lost 13 detections there and still let one contaminated block in. |
| [Let the background expire](blind-signal-discovery/background-age-limit/README.md)<br>`background-age-limit` | Did not work | Age alone missed an unannounced change. After relearning, late target signals in the line-noise case were found in 0 of 15 cases. |
| [Warn when the noise changes](blind-signal-discovery/warning-monitor/README.md)<br>`warning-monitor` | Did not work | It caught both kinds of change at once, but it also warned on stable noise in 2 of 5 runs. |

### The missed event

| Experiment | Verdict | What happened |
|---|---|---|
| [GW170814 in the Hanford detector](blind-signal-discovery/gw170814-h1/README.md)<br>`gw170814-h1` | Did not work | Hanford scored 1.14 against a threshold of 2.59 and missed it. Livingston scored 8.89 against 2.24 and found it. |
| [Bridge short gaps in a signal](blind-signal-discovery/gap-link/README.md)<br>`gap-link` | Did not work | The event stayed missed. Found signals did not change (17 and 30 of 30), and noise alarms went from 6 to 7 of 600. |
| [A slower background estimate](blind-signal-discovery/slower-envelope/README.md)<br>`slower-envelope` | Helped, but not safely | The event's raw score doubled, but its threshold rose by half too, and the event stayed missed. Alarms on steady noise rose from 5 to 8 of 600. |
| [Both versions at one alarm budget](blind-signal-discovery/common-budget/README.md)<br>`common-budget` | Did not hold up | Weak bursts: 33 against 34 of 300. Weak chirps fell from 187 to 160, while strong bursts rose from 264 to 289. |

### Two close tones

| Experiment | Verdict | What happened |
|---|---|---|
| [See two tones instead of one](blind-signal-discovery/two-oscillations/README.md)<br>`two-oscillations` | Did not work | At a gap of 96 Hz it separated 100 of 100 pairs; at 2 Hz none of 100. |
| [Estimate both frequencies blindly](blind-signal-discovery/blind-two-tone/README.md)<br>`blind-two-tone` | Did not work | The best setting found 97 of 432 pairs. At a gap of 2 Hz it was 5 of 72, and at 1 Hz none. |
| [What decides success at 2 Hz](blind-signal-discovery/matched-gap2/README.md)<br>`matched-gap2` | Did not work | 24 correct pairs, 5 wrong pairs and 187 cases without an answer. |
| [Trust peaks that last](blind-signal-discovery/peak-persistence/README.md)<br>`peak-persistence` | Did not work | Lasting pairs also appeared in 12 of 12 noise maps, and one wrong pair held for five frames. |
| [Fit the waveform directly](blind-signal-discovery/waveform-model/README.md)<br>`waveform-model` | No answer | Four of five two-tone cases were found within 0.1 Hz; a weak one was fitted at 85.93 and 406.30 Hz. The two-tone model also fitted noise better. |
| [When to believe in a second tone](blind-signal-discovery/second-tone-admission/README.md)<br>`second-tone-admission` | Helped, but not safely | 81 of 108 pairs accepted correctly and none wrongly, but only 10 of 36 when the second tone was four times weaker. One single tone was read as two. |
| [Repeat the calibration three times](blind-signal-discovery/second-tone-replication/README.md)<br>`second-tone-replication` | Did not hold up | The three thresholds (11.27, 12.83 and 12.35) changed 12 of 108 decisions, and each accepted 1 to 4 wrong pairs. |

## Periodic Table of Sound

14 experiments.

### Finding the beat

| Experiment | Verdict | What happened |
|---|---|---|
| [Second candidate for the beat rule](periodic-table/pulse-003/README.md)<br>`pulse-003` | Did not hold up | The occupancy check cost 31 to 72 beats and the ratio classes overlapped. Version 2 scored 188 of 200, the same as version 1. |
| [Beat or half-beat from frequency bands](periodic-table/bands-001/README.md)<br>`bands-001` | Did not hold up | The gain shrank from 98.1 against 93.4 % to 95.7 against 95.5 % once the generator's own drum convention was removed. |
| [Candidates against a listener's taps](periodic-table/tapping-001/README.md)<br>`tapping-001` | Did not hold up | The old rule matched 9 of 12 tracks, both candidates 7 of 12. |
| [The metrical ladder on live music](periodic-table/live-001/README.md)<br>`live-001` | Did not hold up | It contained the beat in 6 of 16 excerpts, and 7 ladders were empty. |
| [A calibrated chance level as an extra gate](periodic-table/calib-001/README.md)<br>`calib-001` | Did not work | It agreed with the old rule on all but 4 of 528 signals and would never have changed a fresh decision. |
| [Ladder v2: calibrated confirmation](periodic-table/ladder-002/README.md)<br>`ladder-002` | Helped, but not safely | Coverage under jitter rose from 63.0 to 88.0 %, but the target was 90 %. False ladders on fresh negatives rose from 0 to 2 of 120. |
| [Ladder v3: slow, sparse and soft pulses](periodic-table/ladder-004/README.md)<br>`ladder-004` | Helped, but not safely | On events with free timing it reported a false rhythm in 40 of 120 cases; the limit was 6 and the old version had 1. |
| [Ladder v4 on new live recordings](periodic-table/ladder-005/README.md)<br>`ladder-005` | Did not work | It found the tapped beat on 6 of 13 tracks, against 5 of 13 before; it needed 7. |

### Joins in generated audio

| Experiment | Verdict | What happened |
|---|---|---|
| [Hear a join from the background](periodic-table/seam-001/README.md)<br>`seam-001` | Did not work | The false-alarm rate was as promised, but the best score found only 45.3 % of the bandwidth joins (target 80 %), 1 of 95 noise joins and 1 of 95 tilt joins. |
| [Joins compared with the same track](periodic-table/seam-002/README.md)<br>`seam-002` | No answer | A 12 kHz low-pass was seen in 67 % of cases and splices in 14 to 29 %. Level steps, tilt and added noise stayed at chance. |

### Voice hidden in other stems

| Experiment | Verdict | What happened |
|---|---|---|
| [Use the vocal stem as a witness](periodic-table/leak-001/README.md)<br>`leak-001` | Did not work | Leaks were found reliably from -25 dB, not from the -35 dB aimed for (6 of 42 found there). |
| [Full tracks and weighted frames](periodic-table/leak-002/README.md)<br>`leak-002` | Did not hold up | Whole songs improved the limit to -30 dB. The weighted version passed every test, yet read -92.5 dB where the simple one read -23.9 dB. |
| [Leaks written where the target is loud](periodic-table/leak-003/README.md)<br>`leak-003` | Did not work | No estimator passed. At -30 dB the weighted one read about -85 dB, and the simple one was 8 dB too low on one leak type. |
| [Is the mix the sum of its stems?](periodic-table/leak-004/README.md)<br>`leak-004` | Did not work | The remainder was only 4.8 to 9.1 dB below the mix. |
