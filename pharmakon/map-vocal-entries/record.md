> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## Track Map vocal entries/exits (tm_vocal.py, 2026-11-24): no usable detector
Whole tracks, 0.25 s hop / 1 s window. Truth = vocals stem ON by the stem_events rule (p95 − 20 dB, states >= 4 s); stems line up with the mix (level corr 0.90–0.98, lag 0). Candidates from the product split 3.3 run on the whole track (cache `work\tm_cache\dev`, split audio kept as float16): split vocal level (vs own p95 / vs mix / vs split Other), split vocal vs mix in 300–4000 Hz, YIN voiced share and aperiodicity of the split vocal per 1 s; plus the earlier mix feature fm+share+flux (vocal_feature.py).

Dev (n=11), mean frame AUC: vabs 0.55, vrel 0.56, vo 0.50, vb 0.54, yv 0.52, ap 0.50, **mix fm+share+flux 0.69**. Several tracks are inverted (Don't ruin it vabs 0.28, Pocket Blues 0.18). Thresholded into ON/OFF states (>= 4 s), vocal entry/exit F-measure at ±2 s is at most 0.26 (vrel −14 dB: P 0.25 / R 0.28; yv 0.3: 0.20). Not usable for the map. Extra/test not run (no dev winner).

Why (Don't ruin it timeline): voice is OFF in the drops, where a synth lead plays in the vocal band; split 3.3 puts that lead into the vocal bus, so the split vocal is LOUDER and as periodic without voice (−28 dB vs −35 dB in the verses). The split vocal is "the melodic centre lead", not "the voice".

Verdict over both goals: the common root is that PHARMAKON's own features cannot yet tell a sung voice from a melodic synth / lead instrument (frame AUC <= 0.70 on every cue: fm, hnr_hi, centre, formant, wobble, energy, periodicity). Every downstream use (comb cut, voicing gate, Track Map lane) inherits it. Paused 2026-11-24; reopen only with a genuinely new voice-vs-synth cue, scored first as a classifier on the voice/false pool (target AUC >= 0.85) before any end-to-end run.
