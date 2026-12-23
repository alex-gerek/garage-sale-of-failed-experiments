> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

### 2026-11-26-leak-002: stem leakage on full tracks, and frames weighted by the drums (issue #38)

- **State:** planned. Written before any run of the new estimators.
- **Previous step:** 2026-11-26-leak-001 (60 s excerpts; limit -25 dB, H2 and H3 failed, nothing adopted). Its cause: on real drums the chance level of the share is -39 dB, because drum energy sits in few frames.
- **Two estimators, both fixed now:**
  - **A, full track:** the estimator of leak-001 unchanged, on the whole common length of the two stems instead of 60 s. Expected gain: about 10 log10(4) = 6 dB for a 4-minute track;
  - **B, full track, weighted (generalised least squares):** every frame of every band is weighted by the inverse of the target's own power there, smoothed by a running median over 11 frames (plus 1e-3 of the band's median power). Drum hits get little weight, the quiet frames between them get much. The gain per band is g_b = sum_t w D V* / sum_t w |V|^2. The statistic for the p-value is the weighted explained share; the leak estimate is the unweighted energy of g_b V relative to the target's band energy, minus its chance level (median over the shifted witnesses).
- **Unchanged from leak-001:** STFT 2048/512 at 48 kHz, 16 log bands 100 Hz to 12 kHz, K = 199 circular shifts between 2 s and length - 2 s, detection at p <= 0.01, linear and masked leaks at -50 to -20 dB of the target's band energy. New seed 20261127.
- **Material and split status:** the same 7 Suno songs and 42 cross-song pairs as leak-001. They are **development data** now: leak-001's result motivated this step. No parameter of A or B was fitted on them (the median window, 11 frames, and the floor, 1e-3, are fixed by reasoning, not tried). A held-out confirmation needs new stem sets (for example the extended tracks Lex will generate, which come with stems).
- **Hypotheses (the targets of leak-001, now asked of A and B):**
  - H1: without a leak, at most 2 of 42 pairs detected;
  - H2: linear leaks detected in at least 90% of pairs at -35 dB, masked leaks at -30 dB;
  - H3: median absolute error of the linear estimate at most 1 dB at -40 dB and above;
  - H4 (exploration): the within-song matrices on full tracks with the estimator that passes.
- **Decision rule:** the first estimator that meets H1 to H3 (A before B, as the simpler) goes into `pts/` as `pts/leakage.py`, with its measured limit and a note that its validation used development data; a held-out check on new stem sets follows before any PHARMAKON use. If neither meets them, the measured limits of both are reported and nothing is adopted.

### 2026-11-26-leak-002, outcome

- **Run:** `20261126T144633Z-final-16b0271af642` (code at 16b0271, 7410 s), one run.
- **Estimator A (full track, unweighted):** H1 holds (0 of 42 without a leak; chance level -43.6 dB, against -39 dB on 60 s). H2 fails for linear leaks (26 of 42 at -35 dB) and holds for masked leaks (40 of 42 at -30 dB). H3 fails narrowly (median absolute error 1.10 dB at -40 dB; 0.41 at -35). Measured limit: **detection from -30 dB** (41 of 42 linear, 40 of 42 masked), level within about 1 dB from -40 dB. Five dB better than on 60 s, close to the 6 dB expected.
- **Estimator B (weighted by the target):** H1, H2 and H3 all hold on the cross-song ground truth: detection 90 to 95% from -40 dB, median error under 0.1 dB, chance level -97 dB.
- **But B disagrees with A on the real stems.** Voice in the drum stem, A against B: GRAVITY -23.9 dB against -92.5 dB, Pure voltage -25.0 against -43.2, EVERYTHINGS ALRIGHT -36.8 (p = 0.005) against -98.4 (p = 0.39). A agrees with the 60 s estimator of leak-001 (-21.8, -21.5, -29.8 dB).
- **Why:** B gives almost no weight to the frames where the drums are loud. A separator leaves another source mostly in the time-frequency cells where the target is loud (its mask passes them), so B looks only where real leakage is not. The ground truth wrote the leak evenly over time (linear) or through a mask independent of the drums, so it could not reveal this. The validation passed; the validation was not representative.
- **Decision (a deviation from the pre-registered rule, recorded as such):** by the letter of the rule B would go into `pts/`. It is **not adopted**, because the evidence above shows it would mismeasure the leakage it is meant to measure. A is not adopted either (H2 and H3 failed). Nothing goes into `pts/` from this step.
- **Lesson for the ground truth:** a leak must be written the way a separator leaves it, concentrated where the target is loud. Next step (to be pre-registered): masks drawn with a probability that grows with the target's own power in each cell; A and B both tested on it, together with the uniform leaks used here.
- **What stands from this step:** with A on full tracks, voice in the drum stem is measured at -23.9 dB in GRAVITY and -25.0 dB in Pure voltage (inside A's reliable range) and -36.8 dB in EVERYTHINGS ALRIGHT (detected, below the reliable range).
