> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

### 2026-12-12-ladder-005: ladder v4 — H kept, the harmonic-change seed dropped, a sub-frame seed, free-rhythm negatives in development (issue #41; draft)

- **State:** **draft pre-registration**, written on 2026-12-12 before any code of v4 exists. Nothing has been run for it. It waits for the second assistant's review and the owner's agreement. No counted run before both; no heavy run while another project's long run is going; daytime only.
- **Owner:** Claude (research lead). **Previous steps:** 2026-11-27-ladder-diag-001 (causes), ladder-002 (v2, not adopted), ladder-004 (v3, not adopted: F failed), 2026-12-12-level-001 (C0.6c: the seed doubles a period that falls between envelope frames; R0 frozen; stage B waits for this step).
- **Prior work checked in the registry (2026-12-12):** the ladder rows of PTS (ladder-001 to -004, level-001); PHARMAKON note 25 (tempo octave, synthetic only); the private sibling project's bar-period rule (the split-peak case behind C0.6c). Nothing here repeats an experiment.

#### Question and what is new

- **Question:** can a ladder that keeps v1's levels and adds only parts with no false ladders of their own put more tapped beats on the ladder of new live recordings, without false ladders on free rhythm?
- **What is new against ladder-004:** (1) the `harmonic_change` seed path is removed (it caused 4 of the 6 diagnosed F false ladders and both dev false ladders); (2) free-rhythm event trains are in the **development** negatives, so the constraint that missed V's failure in ladder-004 now sees it; (3) a new component D for the seed's doubling between frames; (4) the one look at check L also answers level-001 stage B.

#### Components (code in a new folder `experiments/2026-12-1x_ladder_v4/`; `pts/ladder.py` untouched until the decision)

v4 = v1 first, as in ladder-004: every level v1 reports is kept; each added level names the component that added it.

- **H (kept, not re-tuned):** the smoothed halves rule of ladder-004 at its frozen setting (SM = 0.02, Z_HALF = 2.5). On every set H gave no false ladder of its own (ladder-004 diagnosis).
- **D, sub-frame seed (new):** v1's seed rule (`pick_period` with the comb over 4 multiples and the shortest peak within 0.9 of the best) scores the comb at integer lags. When the period lies between envelope frames, its peak is split and its multiples drift by m/2 frames, while the double lands on whole frames and wins (C0.6c). D scores the same comb at sub-frame lags: each candidate peak is first refined by parabolic interpolation, and the comb reads the autocorrelation at m x (refined lag), m = 1 to 4, by linear interpolation. The rule (0.9 of the best, shortest first) and the confirmation are unchanged. D applies to the seed only and only where it changes the seed; the old seed is then still tested and kept if it is confirmed (v1 first).
- **Fv, fine spectral flux seed (optional arm):** ladder-004's V path (a) only (STFT 2048, hop 5 ms, compressed magnitude, rise over a 3-bin maximum of the previous frame, 80 Hz to 5 kHz), consulted only where the ladder is still empty. In ladder-004 it added Lex's claps on development (with H) and caused one of the six diagnosed F false ladders (39.3 BPM).
- **Dropped and recorded:** V's `harmonic_change` path; S (sparse event train; dropped by ladder-004's rule; its one dev false ladder); G (grouping by timbre pattern; no dev gain).

#### Development data (selection only; all inspected or new and declared development now)

- The ladder-004 development sets: dev click trains 7000 to 7599, J 8000 to 8299, dev grooves 0 to 199, dev negatives 2000 to 2119, generators 7600 to 7999, live set 1 (16 labelled excerpts; `track_11` restored by hash on 2026-12-12).
- Sets of ladder-004's held-out run, seen once and development from now on: N seeds 4000 to 4119 and **F seeds 4200 to 4319** (free rhythm).
- **New development free-rhythm negatives:** seeds 4400 to 4519 (`generators.free_rhythm` of ladder-004, never generated).
- **New development between-frames pulses:** seeds 4600 to 4799: click trains and grooves (the level-001 D4 instruments) whose beat lies on a whole, a half or a random fraction of an envelope frame, 40 to 200 BPM, accents every 1, 2 or 3 beats, jitter 0 to 2%.

#### Arms, constraints and selection (fixed now)

- **Arms:** A0 = v1 + H; A1 = v1 + H + D; A2 = v1 + H + Fv; A3 = v1 + H + D + Fv. v1 is reported beside them.
- **Constraints on development (each arm):** dev grooves coverage >= 0.95, median size <= 5, meter >= 0.70 and above the baseline; at most 2 of 120 dev negatives (2000 to 2119) non-empty; **at most 4 of the 240 free-rhythm dev negatives (4200 to 4319 and 4400 to 4519) non-empty**; no dev live track lost against v1 (true by construction; checked).
- **Selection rule:** among the arms that meet every constraint, the one with the most dev live tracks with the tapped beat on the ladder; then the most synthetic dev signals with the beat on the ladder (clicks, J, the generators, the between-frames pulses); then fewer parts (A0, A1, A2, A3). If no arm meets the constraints, the step ends here as a negative result and L stays sealed. The chosen arm is frozen and committed before any held-out run.

#### Held-out checks, one run after the freeze, v1 beside v4 (order fixed so that L is opened last)

- **R, regression** (sets seen before): ladder-001's S1 to S4 on the final grooves 50000 to 50199, `holdout_b`, the 2026-11-12 negatives and the 12 tapped tracks.
- **N2, fresh negatives:** seeds 5000 to 5119, the six families of 2026-11-12 in turn; v4 non-empty on at most 6 of 120.
- **F2, fresh free-rhythm negatives:** seeds 5200 to 5319 (`generators.free_rhythm`); v4 non-empty on at most 6 of 120.
- **B2, fresh between-frames pulses** (only if D is selected): seeds 5600 to 5799, the dev design; the beat on the ladder in at least 95%, and the seed is the beat or a confirmed level of v1's ladder, not a double absent from it, in at least as many signals as v1.
- **If R, N2, F2 (and B2) all hold, then L**, in the same run: the `taps.json` and excerpt hashes are checked first; v1 and v4 run once on each of the 18 excerpts.
  - **H4:** on the 13 verified tracks, v4 puts the tapped beat on the ladder on at least 2 more tracks than v1 and loses none;
  - **H5:** v4's ladder is empty on both unmetred controls;
  - **level-001 stage B, in the same run** (its script and amended checks): R0 frozen at `b38183c` chooses on the ladder that `pts` will hold after this step's decision (v4 if adopted, else v1); B0 beside it. Both ladders' results are reported.
- **If R, N2 or F2 (or B2) fails:** v4 is not adopted, and **the run stops before L**. L stays sealed, and whether to spend it on level-001 stage B with v1 alone goes back to the owner.
- **Decision rule:** v4's components go into `pts/ladder.py` only if R, N2, F2 (B2 if D is selected), H4 and H5 all hold. If only H4 or H5 fails, v4 stays an experiment; L is development data from then on, and the next live candidate needs a new blind set.

#### Validity checks (C0)

- C0.1: with every component off, v4 equals `pts.ladder.ladder` on the dev grooves and the dev live excerpts (bitwise in levels).
- C0.2: v4 keeps every v1 level on every signal of every set (a unit test, then checked in each run).
- C0.3: the input hashes (live set 1 excerpts against their key; L as above).
- C0.4: D on the level-001 C0.6b and C0.6c signals chooses the period, not the double, on and between frames; on whole-frame signals D's seed equals v1's within 0.5%.
- C0.5: no path under `tapping_live2` or `material/live2` is opened before the L stage (guard as in level-001).
- A failed C0 check makes a run invalid; it is kept, the cause is found, and no metric is read from it.

#### Limits known before the run

- One tapper; 13 verified tracks show only large effects (as in ladder-004).
- The dev live set is small and used for selection, so the dev gain is optimistic.
- H was frozen on ladder-004's development; keeping it here is not a fresh selection, and its held-out behaviour on F2 is the first test of H alone on free rhythm.
- D is new code in the seed, the most used part of the ladder; R and C0.4 guard against regressions.

#### Cost

- Development sweep: 4 arms on about 2,100 signals, estimated 60 to 100 minutes in one process (ladder-004: 82 minutes for 9 arms on 1,636 signals, most of them cheaper than this). Held-out run: about 20 to 30 minutes, plus a few minutes for L. Code and unit tests first, in a separate sitting.

#### Clarification 1 to ladder-005, 2026-12-12 (after the second assistant's review; nothing run)

- **1. R0 on v1 and on v4 are fixed separately, with a joint rule; L does not choose the base afterwards.** The draft let v4's adoption on L choose the ladder on which R0 is judged. Replaced by:
  - **B-v1:** level-001 stage B as amended (H-B1, H-B2, H-B3) with R0 and B0 on the v1 ladder;
  - **B-v4:** the same hypotheses, with R0 and B0 on the v4 ladder (B0 = v1's seed in both, today's rule);
  - **joint rule, fixed now:** (a) v4 adopted and B-v4 holds: `pts` gets v4 and the reference-level field; (b) v4 adopted and B-v4 fails: `pts` gets v4 and **no** reference-level field, whatever B-v1 shows (R0 is not validated on the ladder `pts` would hold); (c) v4 not adopted and B-v1 holds: `pts` keeps v1 and gets the reference-level field; (d) v4 not adopted and B-v1 fails: nothing is adopted. Both B-v1 and B-v4 are always reported. No case picks the better of the two after seeing L.
- **2. D, specified exactly** (a testable hypothesis, not a claimed fix):
  - candidates: the integer local maxima of the autocorrelation in [tau_lo, tau_hi), as in `pick_period`;
  - refined lag of a candidate p: lambda = p + delta, delta the parabolic shift from r[p - 1], r[p], r[p + 1] (zero if the parabola is not concave), **clipped to [-0.5, 0.5]**;
  - comb score at lambda: for m = 1 to 4, the centre is c_m = round(m x lambda) and the value is the **maximum of r over c_m - 1 to c_m + 1**; the ±1-frame window of `comb_score` is kept, only its centre moves from m x p to round(m x lambda). No point interpolation of r;
  - a multiple whose window does not fit in r (c_m + 1 >= len(r)) ends the comb there, and the score is the mean of the multiples that fit (as `comb_score` does); r has the same length as in `envelope_periodicity`;
  - the choice rule is unchanged: the shortest candidate whose score is at least 0.9 of the best; its period is lambda / fs (a refined lag may lie up to half a frame past tau_hi x fs; it is kept);
  - whether this removes the doubling of C0.6c is what C0.4 and B2 test.
- **3. How the ladders are combined, and B2 counted separately.**
  - v1's ladder is computed first, unchanged. **B0's seed is always v1's seed.**
  - D's seed s_D is computed beside v1's seed s_1. If s_D is within 3% of s_1, nothing changes. Otherwise s_D is added as a level if it passes v1's confirmation or H and is not within 3% of a level already on the ladder; divisions and groupings are then searched from s_D (v1's rule first, then H), and each new level is added only if it is not within 3% of an existing level. Near-equal levels (within 3%) are merged by keeping the level already there (v1's first, then the earlier-added).
  - If v1's ladder is empty and s_D is confirmed, s_D becomes the seed (role "seed", component "D"); Fv is consulted only if the ladder is still empty after v1, H and D.
  - **v4's seed** for B2 is s_D if it was added or became the seed, else s_1.
  - **B2, three counts, thresholds fixed now:** (i) the beat on v4's ladder (within 3%) in at least 95% of the pulses; (ii) v4's seed equals the beat (within 3%) in at least as many pulses as v1's seed; (iii) v4's seed is the double of the beat (within 3%) in **fewer** pulses than v1's seed if v1 has any such case, and in none if v1 has none. All three must hold. The "confirmed level of v1" allowance of the draft is withdrawn: a wrong double can be confirmed.
- **4. Every check that does not need L comes before it.** Order of the held-out run: C0 checks → level-001's R0 behaviour checks (C0.4, C0.6b, C0.6c, strict gates of `stage_b.py`) and H-B3 on fresh families 9400 to 9419 (for B-v1 and B-v4) → R → N2 → F2 → B2 (if D) → L. **Any failure before L stops the run with L sealed**, and the next decision goes back to the owner.
- **Reviewer's non-blocking notes, accepted:** 4/240 on development against 6/120 held out is a stricter selection bound and a looser test bound chosen in advance, not a guaranteed false-alarm rate. H is kept at its frozen setting; that no false ladder of its own was found before does not prove it has none, and F2 and the new development negatives test exactly that.
- **Cost, as the reviewer counted:** about 1 h 20 min to 2 h 10 min of computation, plus a few minutes for L; code, tests and fixes come on top.

#### Clarification 2 to ladder-005, 2026-12-12 (second review; nothing run)

- **Contradiction found by the reviewer:** in the C0.6c case the right period is already on v1's ladder as a division of the doubled seed. Under clarification 1, D's seed s_D would not be added (a level within 3% exists), so "v4's seed" would stay the doubled s_1, B2 would not count D's correction, and the search from s_D would not run.
- **Replaced by:**
  - D's choice is kept on its own: **s_D is v4's D-seed whenever it is confirmed (v1's confirmation or H)**, whether or not a level within 3% is already on the ladder. A match with an existing level only removes the duplicate (the existing level is kept as the rung); it does not cancel D's choice.
  - The search for divisions and groupings from s_D (v1's rule first, then H) **always runs when s_D is confirmed and differs from s_1 by more than 3%**; each level it finds is added only if not within 3% of an existing level.
  - The run saves, per signal, v1's seed, D's seed (confirmed or not) and the list of levels each component added.
  - **B2 judges D's confirmed seed** (counts ii and iii), even when its rung was already on the ladder; where s_D is not confirmed, v4's seed for B2 is s_1. Count (i) judges v4's ladder.
  - **B0 still uses v1's seed s_1** everywhere (level-001 and B2's comparison).
- With this, the second assistant sees no obstacle to closing the plan review. No new method or run was needed for the change.

#### Redaction before publication, 2026-12-12

- Before the public export, three files of level-001 held local paths: the `opened_files` list of stage A's `results.json` (absolute paths of the repository, the tapping folders and the metro stems), the crash traceback in the console of the crashed run (the Python package folder), and one unit-test string with a drive path. The paths were replaced by placeholders (`<repo>`, `<PTS_data>`, `<metro stems>`, `<python site-packages>`) and the test string by a neutral drive; the meaning is unchanged (C0.3 still shows no path into check L). The unredacted files remain in the local history (commit `8bb7789` and before).
- The export tool's scan matched a Windows user-folder path only when written with single backslashes, not in its JSON-escaped form (doubled backslashes) or with forward slashes; both forms are now caught too (internal tool, not exported).

#### Code for ladder-005, 2026-12-12 (owner's go-ahead for code and tests; nothing run on data)

- **Owner's decision (2026-12-12):** write and test the code today; the development and held-out runs come after the private sibling project's long run on 2026-12-13, in daytime, one heavy job at a time.
- **Written:** `experiments/2026-12-12_ladder_v4/` (`ladder_v4.py`, `generators_v4.py`, `checks_v4.py`, `dev_sweep.py`, `holdout.py`, `test_ladder_v4.py`, `README.md`). Level-001's `checks.py` gained an optional `ladder_fn` argument for C0.6b and C0.6c (default `pts.ladder.ladder`, behaviour unchanged, its 10 tests pass) so that the same checks run on the v4 ladder.
- **Unit tests:** 14 pass, synthetic only (seeds 123000 and up, in no registered set). They include C0.1 (all off = v1, levels to 1e-9 s), arm A0 = `ladder_v3.ladder(h=H)` exactly, C0.2 for every arm, C0.4 (D's seed is the period on and between frames on all C0.6b and C0.6c signals; on whole frames it equals v1's seed within 0.5%), D's seed kept when its rung already exists (clarification 2), the B2 counts, the selection rule, B0 = v1's seed on the v4 ladder, and the path guard.
- **One implementation error found by the tests and fixed before commit:** in ladder_v3's walk a level found by v1's rule *after* an H level was labelled as v1's (ext None) although v1's ladder does not have it. v4 now carries the H tag along the chain (labels only; the levels are identical to ladder_v3's, which the A0 test checks).
- **Implementation choices the plan left open (for review):**
  1. A walk (from v1's seed or from D's) passes through every level it finds, including one not added because a level within 3% exists.
  2. D's seed is confirmed like v1's seed (`confirm_period` with tau_lo = 0.25 s), then by H, as `ladder_v3._seed`; c_m = round(m x lambda) rounds half up.
  3. Fv is ladder-004's path (a) with v1's seed rule on the flux envelope; D is not applied to it.
  4. B0 on the v4 ladder is v1's seed-rule period when v1's rule or H confirmed it; a seed found by D or Fv (role "seed" only when v1's ladder was empty) is relabelled before level-001's rules run.
  5. The held-out run stops before L if **either** B-v1 or B-v4 fails a level-001 R0 gate or H-B3, as clarification 1 (point 4) reads literally, although a B-v4 failure alone would only block the reference-level field on v4.
  6. C0.1 runs on dev grooves 0-9 and the dev live excerpts in the sweep, and on final grooves 50000-50009 (set R) in the held-out run; N 4000-4119 is reported in development but is not a constraint (the plan lists none for it).
  7. H4 counts "verified" and "ambiguous" tracks as ladder-004's `score_L.py` did; stage B scores "verified" only, as level-001's `stage_b.py`.
  8. Between-frames pulses: kind = seed // 2 mod 3 (whole, half, random fraction), even seeds clicks and odd seeds grooves; flooring the frame count lets the tempo reach about 200.5 BPM.
- **Smoke timing** (non-registered seeds, single process): about 2.3 s per development signal for v1 plus four arms, and 0.8 to 2.2 s per held-out signal; one D4 signal with v4 and the rule data 0.8 s. Estimated: development sweep about 15 to 25 minutes on 7 workers; held-out run about 20 to 30 minutes (the two H-B3 sweeps run in one process, about 11 minutes). Below the earlier estimate of 80 to 130 minutes.
- **Next:** code review by the second assistant; then, after the sibling project's run, the development sweep, the freeze (a commit setting `FROZEN`), and the held-out run.

#### Code review of ladder-005, 2026-12-12: two errors fixed (nothing run on data)

- **Error 1, B0 (found by the second assistant on a mock ladder):** `v4_for_rules()` relabelled only seeds found by D or Fv, so a seed that v1's rule rejected and H confirmed kept the role "seed", and B0 answered where v1 gives no answer. This contradicts the plan (B0 = v1's seed everywhere) and item 4 of the implementation choices above, which is withdrawn. **Fix:** `b0_view()` relabels every seed whose component is not v1's rule (H, D, D+H, Fv, Fv+H); on the v4 ladder B0 is then exactly the seed of the unchanged v1 ladder. A test checks this on mock ladders for every component and on six synthetic signals against `pts.ladder.ladder`.
- **Error 2, C0 failures and adoption:**
  - On L, a lost v1 level (C0.2) only blocked adopting v4, after which outcome (c) "v1 + R0" could still be taken. Now a C0.2 failure on L stops the run as **invalid**, with the evidence saved and **no adoption decision**.
  - A failed level-001 R0 behaviour gate stopped with valid = True. Now it is invalid.
  - `stop()` takes validity explicitly. C0 failures are invalid runs (decision None); H-B3 failures and failed held-out checks before L are valid negative results ("nothing adopted; L stays sealed").
  - In the development sweep, C0.1 and C0.2 are now decided before any metric is computed. If either fails, the raw results are saved and no metric or selection is produced.
- **H4 counts verified tracks only,** as pre-registered (item 7 above is withdrawn); ambiguous tracks are reported apart. The decision rule is a separate function, `decide()`.
- **New tests for the corrected branches:** B0 view (mock and real ladders), H4 on verified only with ambiguous apart, the joint rule (a)-(d), a C0.2 loss on L, the R0-gate failure as an invalid run, the H-B3 failure as a valid negative with L sealed (both through `holdout.main()` with the expensive parts patched and the output in a temporary folder), and the development C0.2 count. 20 tests of ladder-005 and 10 of level-001 pass (30); synthetic only.
- Precision on the line above: the C0.2 loss on L is tested where it is detected (`l_summary` sets C0.2 false). The stop that follows in `main()` is the same `stop(..., valid=False)` call that the R0-gate test exercises; the L branch itself is not run in a test, because that would need L's files.

#### Code review of ladder-005 closed, 2026-12-12

- The second assistant closed the code review at `406ac61` with no blocking remarks and reran the tests itself (30 of 30 pass). The limit of the test of the L-stage stop is recorded above. Nothing was run on data; L is sealed.
- **Order of the runs (already authorised, no new go-ahead needed):** on 2026-12-13, after the private sibling project's long run has finished, in daytime: the development sweep, then a commit freezing the chosen arm (`FROZEN` in `ladder_v4.py`), then the held-out run. L is opened only if every check before it holds.

#### ladder-005 runs started, 2026-12-13

- 08:07 local time: the sibling project's long run has finished (reported by the session that runs it), no other heavy job is running, and the owner said to start. The development sweep starts now in the background at below-normal priority with 7 workers. Expected: about 15 to 25 minutes, then the freeze commit and the held-out run (about 20 to 30 minutes), all well before evening.

#### ladder-005 development sweep: outcome, and the freeze, 2026-12-13

- **Run** `20261213T130757Z-dev-6441ed9c094e` (3,203 s, 7 workers, below-normal priority; slower than the smoke estimate of 15 to 25 minutes, about 1.4 s per signal in the pool). **Valid:** C0.1, C0.2, C0.3 (live set 1 hashes), C0.4 and C0.5 passed.
- **Results** (development, so optimistic; v1 beside):

| | v1 | A0 (H) | A1 (H+D) | A2 (H+Fv) | A3 (H+D+Fv) |
|---|---|---|---|---|---|
| Dev grooves coverage / median size / meter (baseline 0.662) | 0.980 / 2 / 0.925 | 0.980 / 2 / 0.925 | 0.980 / 2 / 0.938 | 0.980 / 2 / 0.925 | 0.980 / 2 / 0.938 |
| Dev negatives 2000-2119 non-empty | 0/120 | 0/120 | 0/120 | 0/120 | 0/120 |
| Free rhythm 4200-4319 + 4400-4519 non-empty | 1/240 | 1/240 | 1/240 | 2/240 | 2/240 |
| N 4000-4119 non-empty (reported) | 0/120 | 0/120 | 0/120 | 0/120 | 0/120 |
| Live set 1, tapped beat on the ladder | 6/16 | 7/16 | 7/16 | 8/16 | 8/16 |
| Clicks / J / bars / claps / tones | 502 / 189 / 186 / 90 / 96 | 558 / 265 / 187 / 98 / 98 | 562 / 267 / 188 / 99 / 98 | 565 / 267 / 187 / 98 / 98 | 567 / 269 / 188 / 99 / 98 |
| Between-frames pulses: beat on the ladder | 200/200 | 200/200 | 200/200 | 200/200 | 200/200 |
| Between-frames pulses: seed = beat / seed = double | 181 / 14 | 181 / 14 | 188 / 8 | 181 / 14 | 188 / 8 |
| Constraints | — | yes | yes | yes | yes |

- Live tracks added: track_05 (H) and track_10 (Fv); none lost. Non-empty free-rhythm ladders: seed 4310 (sung tones, random timing; 308.4 and 149.2 BPM) for v1 and every arm, and seed 4283 (claps, random timing; 39.3 BPM) for the Fv arms, the same 39.3 BPM case that ladder-004's diagnosis had found on F.
- **What D did:** on the 200 development between-frames pulses the seed became the double in 8 instead of 14 and the beat in 188 instead of 181; every pulse already had its beat somewhere on the ladder. D also raised the dev groove meter from 0.925 to 0.938.
- **Selection rule:** every arm meets the constraints. A2 and A3 have the most live tracks (8); A3 has more synthetic signals on (+158 against +152). **A3 is chosen and frozen** (`FROZEN = "A3"` in `ladder_v4.py`, this commit). B2 therefore runs in the held-out run.

#### ladder-005 and level-001 stage B: held-out outcome, 2026-12-13

- **Run** `20261213T140202Z-final-3175630a2b55` (1,761 s, 09:02 to 09:31, 7 workers, below-normal priority), frozen arm A3. **Valid:** C0.1, C0.4 (D), level-001's R0 gates for B-v1 and B-v4 (C0.4, C0.6b, C0.6c; B0 fails C0.6c on both ladders, as in stage A, and is only reported), C0.2 on every held-out signal and on L, the taps.json hash and all excerpt hashes of L.
- **Checks before L (all hold):**
  - **H-B3**, fresh families 9400 to 9419: families with a flip-back, B0 17 and R0 11, the same on the v1 and the v4 ladder. Holds for B-v1 and B-v4.
  - **R:** final grooves coverage v1 0.965, v4 0.970; `holdout_b` 0.965 and 0.965; median size 3 everywhere; meter v1 0.888 and 0.955, v4 0.878 and 0.955 (baselines 0.622 to 0.731); tapped tracks 12/12 for both; R negatives 120/120 empty for both. Holds.
  - **N2** (5000 to 5119): v4 0/120 non-empty (v1 0/120). Holds.
  - **F2** (5200 to 5319): v4 1/120 non-empty (v1 0/120); the bound is 6. Holds.
  - **B2** (5600 to 5799): beat on v4's ladder 200/200; seed = beat, v1 181 and v4 185; seed = double, v1 16 and v4 14. All three counts hold. D's effect is smaller here than in development (14 to 8 there).
- **Check L (opened once, 18 excerpts; 13 verified, no ambiguous, 5 none):**
  - verified tracks with the tapped beat on the ladder: **v1 5/13, v4 6/13** (track_12 added: 64.4 BPM by H, tapped 64.9; none lost). **H4 fails** (it needs v1 + 2 = 7).
  - **H5 holds:** both unmetred controls (track_01, track_15) are empty for v4. Reported: one other "none" track (track_07) gets a v4 ladder (120.5 BPM, Fv+H); v1 gives none there.
  - Other v4 additions on verified tracks did not hit the tapped beat: track_02 (H; 240.6 and 80.2 BPM, tapped 61.2), track_04 (Fv; 78.2, tapped 62.1), track_06 (H; 226.7, tapped 56.4).
- **Level-001 stage B on L:**

| | B-v1 (v1 ladder) | B-v4 (v4 ladder) |
|---|---|---|
| Verified tracks with the tapped beat on the ladder | 5/13 | 6/13 |
| M1 (hit given coverage): B0 / **R0** / R1 / P / R2 | 2/5 / **5/5** / 5/5 / 3/5 / 5/5 | 2/6 / **6/6** / 6/6 / 4/6 / 6/6 |
| M2 (end to end): B0 / **R0** | 2/13 / **5/13** | 2/13 / **6/13** |
| H-B1 (R0 >= 0.70 x covered and >= B0) / H-B2 (R0 M2 >= B0) / H-B3 | hold / hold / hold | hold / hold / hold |

  - R0 chose the tapped level on every verified track whose tapped beat was on the ladder. B0 (the old rule's seed) chose a double or half on track_05, track_13 and track_16 (169.5, 38.0, 236.8 BPM against tapped 85.8, 74.8, 117.5). One R0 choice was flagged (track_08, a miss whose tapped beat is not on the ladder).
- **Decision by the pre-registered joint rule: outcome (c).** v4 is not adopted (H4 fails); `pts` keeps ladder v1, and **the reference-level field (rule R0, frozen at `b38183c`) is adopted** on the v1 ladder, because B-v1 holds. v4 stays an experiment. As pre-registered, check L is development data from now on; the next live ladder candidate needs a new blind set.
- **What this teaches:**
  - The three components each did what their synthetic tests promised: H and Fv reach soft or slow beats, and D halves the between-frames doubling in development (less held out). On 13 live tracks this added only one tapped beat. Most misses on L are not doublings. Either the ladder is empty (track_14) or it finds a different pulse, often about 4/3 or 3/2 of the tapped one (track_02, 04, 06, 09).
  - The reference rule matters more than the ladder's extra levels. On the same ladders, picking the rung nearest 0.6 s turned 2 hits into 5 (v1) or 6 (v4) of 13.
- **Next:** implement the adopted field in `pts` (a reviewed change linked to this entry and to level-001), and decide with the owner how to get a new blind live set before any further ladder candidate.
- **Review of the outcome closed (2026-12-13):** the second assistant checked the saved results, the counts, the adoption conditions and the code hashes, and found decision (c) consistent with the protocol; no blocking remarks, no audio recomputed. Its caution is recorded: R0 hits the tapped level whenever that level is on the ladder (5/5 on v1), but end to end the system finds the tapped beat on 5 of 13 live tracks, so **finding the pulse in live music remains open**. The adopted field is not yet in `pts`.

---

### 2026-11-29-live2-taps: the labels of check L are in (issue #41)

- **State:** labels done; **no ladder (v1 or v2) has been run on check L**, and none will be until the next ladder candidate is frozen (step ladder-002: L is held out for that candidate).
- Lex tapped all 18 excerpts blind (she had not heard the recordings, which Claude chose), on 2026-11-29 (37 saved passes, 08:45 to 13:33 UTC), with the live-001 protocol (spread bound 0.15, uneven cycles accepted).
- Labels by the protocol: **13 verified, 5 none** ("No steady beat"), 0 ambiguous, 0 uneven, 0 incomplete. The five without a steady beat are both unmetred controls (the sung and the violin Carnatic alap), and three that were expected to have a beat: the hostel music session in Albania, Beethoven's funeral march (1910s 78), and the Turkish oompah band.
- The tapped beats range from 51.3 to 143.1 BPM; 7 of the 13 are slow, under 65 BPM, as the plan wanted.
- The raw taps stay outside git (`<local>/taps.json`, SHA-256 `a70aee2bbdb88451a0bbcdf91ce99f90844c991394a622bb49b1d03b4a2a5aae`), so that any later change to the labels can be seen.
