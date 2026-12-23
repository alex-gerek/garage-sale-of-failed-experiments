> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## Hybrid (hybrid_sep_eval.py, 2026-11-23)
Keep split 3.3; on frames with gate >= t remove the comb at the tracked f0 from split's Other ('drop': thrown away; 'move': added to split's vocal). Means, vocal SI-SDR / Other SI-SDR / voice share in Other:

| | dev (n=10) | extra (n=6) |
|---|---|---|
| split 3.3 | −5.18 / −3.49 / 24.7 % | −1.21 / −5.23 / 41.1 % |
| drop 0.45 | −5.18 / −5.08 / 18.7 % | −1.21 / −5.44 / 29.4 % |
| drop 0.55 | −5.18 / −4.49 / 20.5 % | −1.21 / −5.39 / 33.1 % |
| drop 0.65 | −5.18 / −3.90 / 22.5 % | −1.21 / −5.43 / 37.3 % |
| move 0.45 | −5.38 / −5.08 / 18.7 % | −1.13 / −5.44 / 29.4 % |

Leakage falls clearly on both sets (dev −6 points, extra −12 at 0.45) without touching the vocal, but Other SI-SDR falls too (dev −1.6 dB at 0.45, extra −0.2 dB): the comb also takes instrument energy that sits on the voice's harmonics, and on dev wrong-pitch frames cut real instruments. Moving the taken part into the vocal does not help the vocal (it is mostly not voice). Not shipped: Other gets worse on dev. Gains are largest where leakage is high (Iron Heart_fem 35.8 → 20.4 %, Paper Wings 37 → 29 %, Rap 40 → 28 %).

## Hybrid per bin (hybrid_bin_eval.py, 2026-11-23)
As 'drop 0.45', but each comb bin weighted by how voice-like it is in the mix: stereo-centre share^p, and/or IF wobble (phase-vocoder instantaneous frequency std over 9 frames ~100 ms; ramp 2..15 cents -> 0..1; synthetic check: steady tone 0 c, 1 % vibrato 8.8 c). Other SI-SDR / voice share in Other (vocal = split 3.3 unchanged):

| | dev (n=10) | extra (n=6) |
|---|---|---|
| split 3.3 | −3.49 / 24.7 % | −5.23 / 41.1 % |
| frame only | −5.08 / 18.7 % | −5.44 / 29.4 % |
| centre^2 | −4.77 / 19.3 % | −5.31 / 31.3 % |
| centre^4 | −4.61 / 19.7 % | −5.27 / 32.4 % |
| wobble | −3.71 / 21.9 % | **−4.85** / 35.7 % |
| centre^2 x wobble | −3.66 / 22.1 % | −4.88 / 36.5 % |

The wobble weight keeps instrument partials: Other loss on dev drops from −1.6 dB to −0.2 dB while leakage still falls 2.8 points; on extra Other even improves (+0.4 dB) with leakage −5.4 points. Centre weighting helps little (Suno instruments are often centred too). Not shipped yet: Other on dev is still 0.17–0.22 dB below split 3.3 (Long Road Home −0.3, EVERYTHING'S ALRIGHT −0.7, Don't ruin it −0.5).

## Hybrid sweep (hybrid_sweep.py, rows in hybrid_sweep_dev/extra.json)
Wobble ramp (2-15 … 10-40 cents) x gate (0.35/0.45/0.55); winner chosen on dev only. Dev is a smooth trade-off curve, no free lunch: every variant that cuts leakage costs Other SI-SDR (g0.35 w2-15: −0.29 dB / −3.1 points; g0.45 w8-30: −0.01 dB / −0.9 points; g0.35 w10-40: +0.02 dB / −0.5 points, the only one >= split, gain negligible). Extra improves on BOTH axes for every variant (e.g. g0.45 w2-15 +0.38 dB / −5.4 points; g0.45 w8-30 +0.21 dB / −1.8 points). No dev winner by the rule (Other >= split 3.3 with a real leakage cut), nothing shipped, test_reels still untouched. Reading: the cut is limited by the tracker; on dev the wrong-pitch frames land on instrument partials that also wobble (vibrato leads, chorus synths).

## Hybrid oracle (hybrid_oracle.py, 2026-11-23): the design is right, the tracker is the limit
Same cut from split's Other, f0 = consensus reference of the clean lead stem (unknown = no cut). Other SI-SDR / voice share in Other, change vs split 3.3:

| | dev (n=10) | extra (n=6) |
|---|---|---|
| tracker, best no-loss (g0.45 w8-30) | −0.01 dB / −0.9 pt | +0.21 dB / −1.8 pt |
| oracle, frame comb | **+0.66 dB / −11.0 pt** (24.7 → 13.7 %) | **+1.69 dB / −17.9 pt** (41.1 → 23.1 %) |
| oracle, wobble 2-15 | +0.48 / −5.7 | +0.97 / −8.4 |
| oracle, wobble 8-30 | +0.23 / −2.3 | +0.40 / −2.9 |

With the right pitch the plain comb cut improves Other on 15 of 16 tracks (Metro equal) and halves the leakage; the wobble weight is then only a crutch for wrong pitch and costs gain. Verdict: the hybrid (split 3.3 + comb cut from Other) is the product design; the work goes back to the tracker. Headroom: going from tracker to oracle = ~0.7 dB and −10 points of leakage on dev.
