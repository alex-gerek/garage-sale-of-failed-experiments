> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## Fitted weights on own features (vdet_fit.py, vdet_fit_e2e.py, 2026-11-24): first step off the trade-off curve, not shipped
Option 1 agreed with Lex: L2 logistic regression written in numpy (Newton steps, balanced classes, NaN -> median + missing flag) on PHARMAKON's own frame features: ap, erel, eabs, cvo, ctake, gate and the 8 single cues along the YIN path (center, wobble, harm_count, formant, hnr_hi, note_len, onset_noise, salience), plus their means over 0.25 s and 1 s (43 inputs). Dev scored leave-one-track-out; then fitted on all dev and scored on extra once. No trained model from outside, test_reels untouched.

Classifier (YIN-voiced frames, label = reference voiced): single erel 0.676 dev / 0.665 extra; equal-weight gate 0.654 / 0.692; 14 features linear 0.754 / 0.727; **+ context, linear 0.780 / 0.780** (no overfit); pairwise products do not help (0.738 / 0.732). Precision 0.85 is never reached. Against the label 'cut helps' the context model reaches 0.739 dev / 0.681 extra (single features 0.45-0.61).

End to end (context model trained on label 'cut helps', cut on the top q of each track's YIN frames by model score; dOther / worst / dLeak / tracks >= 0):

| q | dev (n=10, leave-one-track-out) | extra (n=6, model fitted on dev) |
|---|---|---|
| 10 % | +0.11 / −0.27 / −1.5 / 8 | +0.19 / +0.11 / −1.0 / 6 |
| 20 % | +0.20 / −0.34 / −3.1 / 7 | +0.33 / +0.06 / −2.5 / 6 |
| 30 % | **+0.22 / −0.48 / −4.6 / 7** | **+0.48 / +0.06 / −4.3 / 6** |
| 50 % | −0.02 / −1.73 / −7.0 / 5 | +0.70 / −0.49 / −8.6 / 5 |

(Trained on 'ref voiced' instead: dev +0.05 at 20 %, worse.) For comparison the best hand threshold with leakage −4 points lost about −1 dB. Dev tracks that still lose at 20-30 %: Don't ruin it (−0.21 / −0.48, synth leads in the drops), Long Road Home (−0.34 / −0.36), Metro (−0.14, its lead stem is silent). Logs: work\vdet_fit.log, vdet_fit_e2e_dev.log, vdet_fit_e2e_dev_tracks.log, vdet_fit_e2e_extra.log.

Verdict: the first detector that moves the whole curve (Other up AND leakage down on average, on both sets, extra fully non-negative). Fails the shipping rule (every dev track >= 0), so not shipped and test_reels not run. Next candidate: a track-level safety (cut nothing on a track whose model scores stay low, e.g. Metro) and inspect the losing frames of Don't ruin it / Long Road Home.

## Track-level safety for the fitted detector (vdet_fit_safe.py, 2026-11-24): 8/10 dev, not shipped
Same model (label 'cut helps', dev leave-one-track-out, extra fitted on dev). Variants chosen without truth: global logit threshold, threshold + 30 % cap, track gate (cut nothing when the track's median logit over YIN frames is below g) + 30 %. Logs work\vdet_fit_safe_dev.log, vdet_fit_safe_extra.log.

| variant | dev dOther / worst / dLeak / tracks >= 0 | extra |
|---|---|---|
| quantile 30 % (before) | +0.22 / −0.48 / −4.6 / 7 of 10 | +0.48 / +0.06 / −4.3 / 6 of 6 |
| **gate −0.5, q 30 %** | **+0.16 / −0.36 / −3.1 / 8 of 10** | **+0.48 / +0.06 / −4.3 / 6 of 6** |
| abs logit 1.0 | +0.24 / −0.49 / −4.8 / 6 | +0.64 / −0.23 / −6.7 / 5 |
| abs logit 1.5 | +0.19 / −0.36 / −3.1 / 7 | +0.46 / +0.07 / −3.5 / 6 |

The gate removes the loss on Don't ruin it (median logit −1.93 → no cut) and costs nothing on extra. Still losing: Long Road Home −0.36 (86 % of the lost energy is on reference-unvoiced frames the model trusts: an instrument with voice-like cues) and Metro −0.14. Metro (Lex, 2026-11-24): there is no lead vocal; the voice is a wordless sustained "aaa" vocalise in another stem, so the lead-stem reference is empty and the voice has no consonants and a steady pitch (looks like a synth pad). On Metro the selected cuts lower the Other error energy overall (gain 482 vs loss 218) yet SI-SDR falls 0.14 dB: a metric-level loss rather than clear harm.

**Pre-registered before the test run (2026-11-24, Lex accepted 8/10 on dev):** detector = vdet_fit '+ context, linear' logistic model on label 'cut helps', fitted on all 10 dev tracks only; cut = plain comb at YIN-on-split-vocal pitch from split 3.3 Other on the top 30 % of each track's YIN-voiced frames by model logit, nothing on a track whose median logit < -0.5. Run once on test_reels.json with vdet_fit_safe.py test frozen; no change after seeing it.

**Test run (test_reels.json, once, frozen variant, 2026-11-24):** The Glass Architect +0.20 dB, Istanbul rave night +0.00, Black Sea −0.26; mean −0.02 dB, leakage +0.1 points, 2 of 3 tracks >= split 3.3, 20 % of frames cut. Log work\vdet_test.log. Diagnosis (no change to the detector): these are ~1 min Reels; in the 60 s excerpts the vocals are active only 13–30 % of the time, the lead stem has ~1 % confidently voiced frames, and split 3.3 leaks only 5–14 % voice into Other (dev 25 %, extra 41 %). So the test set had almost nothing to gain, and it shows the cost of false cuts on near-voiceless material (Black Sea −0.26 dB; the track gate did not stop it). Verdict: the test does NOT confirm the gain; nothing shipped. The one remaining untouched set is the December Suno batch (25 full songs); running the same frozen detector there is the fair second check, but it uses up that set.

Verdict (before the test run): strict rule (every dev track >= 0) still not met; nothing shipped, test_reels not run. Whether 8/10 with worst −0.36 dB is acceptable is Lex's decision, not a tuning question.
