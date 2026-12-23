> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## Tracker v2 (tracker_v2.py, hybrid_e2e.py, 2026-11-23), dev only
Pitch scores (RPA / RCA / VR / VFA, n=9; A on the mix = 0.402 / 0.457 / 0.576 / 0.354):
- steady-partial suppression before the search (IF wobble weight): 0.340–0.401, rejected (a held sung note is steady over 100 ms too).
- **A on the split 3.3 vocal** instead of the mix: 0.480 / 0.539 / 0.632 / 0.336.
- **YIN on the split 3.3 vocal**: 0.523 / 0.648 / 0.740 / 0.408 (more octave errors and false voice).
- consensus (YIN on split vocal kept where A on the mix agrees within 50 c): 0.314 / 0.333 / 0.342 / **0.110**.

End to end through the hybrid (Other SI-SDR change / voice-in-Other change vs split 3.3, worst track):
| tracker | comb g0.35 | comb g0.45 | wob8-30 g0.45 |
|---|---|---|---|
| A on mix | −1.6 / −6.0 (from Hybrid) | | −0.01 / −0.9 |
| A on split vocal | −1.92 / −8.9 (worst −4.1) | −1.46 / −7.6 | +0.01 / −1.4 |
| YIN on split vocal | −2.06 / −9.0 (worst −4.2) | −1.98 / −7.9 | +0.03 / −1.3 |
| consensus | −0.92 / −4.7 (worst −3.2) | −0.86 / −4.2 | +0.00 / −0.7 |
| oracle (reference f0, no gate) | +0.66 / −11.0 | | |

Reading: better pitch accuracy alone does not turn into a better Other. The cut is asymmetric: a comb on a frame WITHOUT voice removes real instrument partials and costs more SI-SDR than a right cut gains. The oracle never cuts on unvoiced frames; even the consensus tracker (VFA 0.11) still loses ~0.9 dB, with one track at −3 dB. Nothing shipped.

## Diagnosis: the loss is voicing, not pitch (hybrid_diag.py, 2026-11-23, dev n=10)
Tracker = YIN on the split 3.3 vocal; plain comb cut from split's Other, no gate. Other SI-SDR change / voice-in-Other change vs split 3.3:

| variant | dOther | dLeak | worst track |
|---|---|---|---|
| oracle (ref pitch, ref voicing) | +0.66 | −11.0 | +0.00 |
| ref pitch @ tracker voicing | +0.54 | −9.3 | +0.00 |
| **tracker pitch @ ref voicing** | **+0.49** | **−8.9** | **+0.00** |
| false-voice frames only | −2.55 | +2.7 | −4.85 |
| tracker as is | −2.07 | −9.3 | −4.38 |
| tracker, cut only 1-5 kHz | −0.49 | −2.5 | −2.86 |

With the tracker's own pitch on the truly voiced frames the hybrid already gains +0.49 dB on every track (none worse) and cuts leakage by 9 points: **the pitch is good enough**. The whole loss comes from false voice: YIN on the split vocal calls 33–63 % of frames voiced where the reference has 0–33 % (Metro: 0 % voiced, 40 % called voice). Neon Rain, the one track with little false voice (13 %), gains +1.56 dB with the tracker as is. The work item is a **voicing detector** (is the lead voice singing in this frame?), not a better pitch tracker.
