> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

### 2026-11-26-leak-003: leaks written where the target is loud (issue #38)

- **State:** planned. Written before any run.
- **Why:** in leak-002 the weighted estimator B passed a ground truth whose leaks were spread evenly in time, but on real stems it contradicted A by up to 70 dB. A separator leaves another source mostly in the cells where the target is loud. The ground truth must contain such leaks.
- **Two new kinds of leak**, both made in the STFT domain of the witness V and returned to audio by the inverse STFT (then scaled to the level L):
  - **wiener:** V times the soft mask |D|^2 / (|D|^2 + |V|^2), where D is the target (the drums of song A) and V the witness at their natural levels. This is the mask a separator would use to pass the drums, applied to the voice;
  - **loud cells:** V kept only in the cells where the target's power is above the median of its frequency bin, elsewhere zero.
- **Also run again, for one table:** linear and independent-mask leaks as in leak-002, and no leak. Levels -40, -35, -30 and -25 dB of the target's band energy. Estimators A and B unchanged (imported from leak-002). Same 7 songs and 42 pairs (development data), new seed 20261128.
- **Hypotheses:**
  - H1: at most 2 of 42 detections without a leak, for each estimator;
  - H2: on wiener and loud-cell leaks, B reads at least 10 dB too low at -30 dB (median), which would confirm the cause found in leak-002; A reads within 3 dB;
  - H3: A detects wiener and loud-cell leaks at -30 dB in at least 90% of pairs.
- **Decision rule:** an estimator goes into `pts/leakage.py` only if, for every leak kind, it has at most 2 of 42 false alarms, detects at least 90% at -30 dB and reads within 3 dB at -30 dB (median); and if on real stems it agrees within 3 dB with the 60 s estimator where both detect. The -30 dB target is the limit A reached in leak-002, set here knowing that result; what is new is the two kinds of leak. If it passes, it is adopted with the measured limit and marked as validated on development data, and a held-out check on new stem sets follows.
- **Amendments before the first data run** (from a synthetic check only: impulsive synthetic drums, gated noise as the voice; no stem analysed):
  - the synthetic check showed that **A also reads a wiener leak too low** (-40.5 dB for a leak written at -30 dB; B -77.7 dB). One gain per band over the whole track cannot describe a leak that exists only where the target is loud: it measures the part that is coherent on average. So the real values of leak-002 (about -24 dB in GRAVITY) are likely underestimates;
  - **estimator C is added:** one complex gain per band and per quartile of the target's cell power (16 x 4 gains), the same shift null and chance-level subtraction. On the same synthetic signals: linear -30.0, independent -30.7, wiener -34.7, loud cells -30.6 dB for leaks written at -30 dB; chance level -44.6 dB (A: -50.6 dB). No further tuning was done;
  - the real-stem check of the decision rule is made concrete: target = the drum stem of each song, every other stem as witness, full tracks, all three estimators computed in this run, against the 60 s values of leak-001, median absolute difference over the pairs that both detect;
  - C uses a multithreaded FFT (scipy.fft) for speed only.
- **Interrupted run:** `20261126T171045Z-final-f360bae2cf0a` (code at f360bae) stopped when the computer restarted by accident on 2026-11-26. It wrote only progress lines, no results; nothing from it was inspected. Its folder is kept. The run is repeated unchanged (same code, same seed) on 2026-11-27 under a new run ID.


### 2026-11-26-leak-003, outcome

- **Run:** `20261127T090128Z-final-2ede313c2142` (code at 2ede313, unchanged since f360bae; 11682 s), the repeat of the interrupted run.
- **H1 holds** for all three estimators: 0 of 42 detections without a leak.
- **H2 holds for B and fails for A:** at -30 dB B reads wiener leaks at -84.5 dB and loud-cell leaks at -86.9 dB (the cause found in leak-002 is confirmed); A reads them at -38.0 and -32.3 dB, so A is within 3 dB on loud-cell leaks but 8 dB low on wiener leaks.
- **H3 fails:** at -30 dB A detects wiener leaks in 14 of 42 and loud-cell leaks in 35 of 42 (target 38).
- **Estimator C** reads closest (wiener -33.6, loud cells -30.7 dB at -30 dB) and agrees best with the 60 s values on real stems (median 1.6 dB over 10 pairs; A 2.2 dB, B 21.8 dB), but its 64 gains raise the chance level: at -30 dB it detects only 24 of 42 linear and 8 of 42 wiener leaks; from -25 dB it detects 42 of 42 linear, independent and loud-cell leaks and 29 of 42 wiener leaks.
- **Decision, by the rule fixed before the run:** no estimator passes; nothing goes into `pts/`.
- **What this says about the real stems:** a leak of the kind a separator leaves (a soft mask of the target applied to the voice) is read 5 to 8 dB too low by A and about 4 dB too low by C. So the voice in the drum stems of GRAVITY and Pure voltage, measured at about -24 dB by A, is **at least** that strong and probably several dB stronger; the exact level is not measured.
- **Next (not run):** an estimator that is local in time and frequency (a gain per short block and band, pooled with a penalty), and a ground truth from a real separator's mask rather than an ideal one. Both are separate steps under issue #38.
