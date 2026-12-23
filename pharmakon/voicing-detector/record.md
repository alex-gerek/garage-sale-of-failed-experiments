> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## Voicing detector (vdet_cache.py, vdet_eval.py, vdet_e2e.py, 2026-11-23): no winner
Pitch = YIN on the split 3.3 vocal; a detector keeps a subset of its voiced frames and the plain comb is cut from split's Other only there. `vdet_cache.py dev|extra|test` runs split 3.3 once per track (cache in `work\vdet_cache`); `vdet_eval.py` scores features as classifiers; `vdet_e2e.py <set> [2]` scores detectors end to end (exact same numbers as hybrid_diag, ~1 min per set: the comb mask is built once per track and a detector only switches STFT columns).

Features (all own maths): ap = YIN aperiodicity on the split vocal; erel = split vocal vs mix frame energy (dB); eabs = split vocal level vs its own 95th pct; gate = cue rank sum along the YIN path; hnr_hi; cvo = comb energy in split vocal vs split Other; ctake = comb energy the cut takes vs Other's frame energy.

Classifier, dev, YIN-voiced known frames (base precision 0.27): AUC vs reference voicing ap 0.60, **erel 0.68** (0.70 smoothed over 1 s), eabs 0.60, gate 0.65, hnr_hi 0.59, cvo 0.64, ctake 0.44. No feature reaches precision 0.85 with recall above 5 %. Smoothing over 0.25–4 s does not help.

Two facts found on the way:
- The reference voicing is strict: the lead stem is active in 50–80 % of frames, the consensus reference marks 10–33 % voiced (only clean, confident notes). Metro's "lead vocal" file is silent (its voice is in another stem), so its reference is 0 %.
- Direct label "the cut in this frame lowers the Other error": true in 85 % of reference-voiced and 30 % of reference-unvoiced YIN frames. Against this label every feature is near chance (0.37–0.61); hnr_hi is inverted (0.37: clean harmonics in the mix mean an instrument, and cutting them hurts).

End to end, change vs split 3.3 (Other SI-SDR dB / worst track / voice-in-Other points / share of frames cut):

| detector | dev (n=10) | extra (n=6) |
|---|---|---|
| tracker as is | −2.07 / −4.38 / −9.3 / 47 % | −0.12 / −2.68 / −18.5 / 49 % |
| ref voicing (oracle) | +0.49 / +0.00 / −8.9 / 14 % | +1.48 / +0.12 / −15.5 / 25 % |
| cut-helps (oracle bound for any frame detector) | +1.28 / +0.57 / −9.9 / 23 % | +2.07 / +0.37 / −17.0 / 35 % |
| erel >= −9 / −7 / −5 dB | −1.04 / −0.52 / −0.11 (leak −5.9 / −3.8 / −1.7) | |
| ap <= 0.03 | −0.89 / −2.33 / −3.3 | |
| gate >= 0.7 | −0.47 / −2.32 / −2.3 | |
| cvo >= 6 | −0.08 / −0.42 / −1.2 | |
| erel >= −7, min run 25 frames (0.3 s) | +0.04 / −0.12 / −1.0 / 1.6 % | −0.01 / −0.19 / −0.8 |
| ctake <= −6 | +0.10 / −0.02 / −0.4 / 8 % | +0.04 / −0.10 / −0.4 |
| ctake <= −7 | +0.08 / +0.01 / −0.1 / 6 % | +0.04 / −0.01 / −0.1 |

(25 detectors in round 1, 8 combinations in round 2; logs `work\vdet_e2e_dev.log`, `vdet_e2e_dev2.log`, `vdet_e2e_extra2.log`.)

Verdict: no detector wins. Every row is on the same trade-off curve as the earlier sweeps: what is safe (all tracks >= 0) cuts almost nothing (leakage −0.1 to −0.4 points), what cuts real leakage loses Other on most tracks. The headroom is real (oracle bound +1.28 dB dev / +2.07 extra), but per-frame features of split vocal, mix and cues cannot see it. Nothing shipped; test_reels still untouched (no dev winner).

Reading: a binary frame decision is the wrong lever. Inside a frame where the voice really sings, an instrument often shares the comb; outside, an instrument with a clean harmonic series is indistinguishable by these features. The one signal that points the right way is ctake: a cut that takes only a small share of Other's energy is safe.
