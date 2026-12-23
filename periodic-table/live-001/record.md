> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

### 2026-11-22-live-001: the metrical ladder on live recordings (issue #29)

- **State:** planned. Written before any ladder run on these recordings.
- **Question:** does the frozen ladder (`pts/ladder.py`) put the listener's beat on its ladder for real musicians, in rooms, streets and old 78s, and does it stay empty where there is no steady beat?
- **Material:** 17 live recordings in `data/material/live/` (sources and licences in `SOURCES.txt`; the audio stays out of git): a folk dance band, a jig, four street and village bands, bagpipes and drums, three jazz records of 1923, a work song, body percussion, a beach celebration recorded on the move, a Macedonian tambura improvisation, a Bulgarian krivo horo, and two free-rhythm controls (a violin improvisation and a taksim soundcheck). Lex's sung pair (free, with claps, claps only) will be added before tapping if it is recorded in time, under the same protocol.
- **Excerpts:** one 30 s excerpt per recording, starting at 30% of its length, but never before the music starts (20 s for the folk festival) and never running past the end. Peak 0.89, 50 ms fades. A random order with seed 20261122 and names hidden, as in step 2026-11-13-tapping-001. **Blinding is only partial:** Lex chose these recordings and knows their kinds; the detector output stays hidden until all labels are in.
- **Labels:** the tapping protocol of 2026-11-13-tapping-001 with its clarification, plus one bound learnt from that day's rhythm-tapping passes: a pass is valid only if the spread (coefficient of variation) of its kept intervals is at most 0.15. The steady passes of 2026-11-13 reached at most 0.149; the passes that followed the drum rhythm gave 0.164 to 0.294.
- **Scoring, once, after all labels are in:** the frozen ladder runs on each 30 s excerpt (what was tapped) and, as a secondary result, on the whole recording from the music start. The first 20 s of the folk festival (room sound only) is an extra negative.
- **Hypotheses:**
  - H1: the tapped beat is on the excerpt's ladder (within 3%) on at least 80% of the verified tracks. Live tempo drift and 30 s excerpts make this harder than the synthetic check (0.965);
  - H2: the ladder is empty on the two free-rhythm controls and on the room-only segment;
  - H3, reported without a target (too few cases): where the source states the meter (3/4 waltz by tag, 6/8 jig, 4/4 "When the Saints", 4/4 jazz, an uneven krivo horo), the first grouping above the tapped beat against that meter.
- **Decision rule:** if H1 or H2 fails, the failures are analysed and a defect issue is opened; the core is not changed on this material without a new held-out check.
- **Addition on 2026-11-25, before any tap or run on the live material:** one prediction is added to H3 with a target. On the krivo horo (`tsalapishko_krivo_horo_gerganov.ogg`) the ladder finds no grouping by 2 or by 3 directly above the tapped beat. Grouping by 2 or 3 there would be a wrong meter; no grouping is the honest answer for a crooked bar. The live hypotheses H1, H2 and this one are now on the prediction scoreboard as "waiting".


### 2026-11-22-live-001, addition on 2026-11-27 (before any tap)

- Lex recorded the sung trio on 2026-11-27 (Samson Meteor USB microphone, REAPER, 48 kHz, 24-bit, mono; about 94 s each): `lex_voice_free.wav` (voice alone, music from 8 s), `lex_voice_claps.wav` (voice with claps on the beat, claps from 4 s, singing from 8 s), `lex_claps_only.wav` (claps only, the song sung silently, claps from 7 s). Sources and SHA-256 are in `data/material/live/SOURCES.txt` and the excerpt key; the audio stays out of git.
- **Deviation from the plan:** Lex does not know the words and sang reading karaoke lyrics on screen. If the lyrics were highlighted in time, the karaoke set the tempo, and `voice_free` is singing at a given tempo rather than free singing. The two free-rhythm controls (violin improvisation, taksim) are unaffected.
- Three short test takes (7.4 s and 1.1 s, and a project copy without audio) were made while setting up REAPER and are not used.
- The excerpts were cut again with the same tool and seed (20 recordings now); no tap existed. The earlier 17-recording excerpts are kept outside git, next to the new ones.
- **Tool fix during tapping (2026-11-27, before scoring):** the tapping server accepted at most 4 passes per track. On one track the passes did not agree four times, so a fifth pass and the "No steady beat" answer could not be saved ("Could not save"). The limit is raised to 8 passes (server and page); no saved pass was changed. `score_live.py` now orders passes numerically (string order would put pass 10 before pass 2). Labelling rules are unchanged.
- **Labels (2026-11-27):** Lex tapped all 20 excerpts. 15 verified, 1 ambiguous (two levels), 3 no steady beat (a work song, bagpipes, the violin improvisation), 1 incomplete (`lex_voice_claps`: 8 passes, only one steady; its passes start with fast taps on the claps and skip beats). The track with the most passes (6) ended as "no steady beat": the singer stops and restarts. Lex recognised her own tracks, so blinding did not hold for those three.
- **Score, run once:** `20261127T102058Z-live-64a2df2cc33c` (code at 64a2df2).
  - **H1 fails:** the tapped beat is on the excerpt's ladder in **6 of 16** labelled tracks (target 80%); on the whole recording in 8 of 16;
  - **7 of the 16 excerpt ladders are empty** although the listener tapped a steady beat: Lex's claps only (1.25 s per beat, 48 BPM; the whole recording gives 47 BPM, on the ladder), two 1923 jazz records, the beach celebration recorded on the move, the krivo horo, Lex's free voice, and one more 1923 record;
  - where the ladder is not empty but misses, it skips the listener's level: the waltz tapped at 65 BPM against a ladder of 198.6 only (the whole recording adds 66.1); the jig at 112 BPM against 705.9 and 220.4; the tambura at 98.8 BPM against 387.1 and 189.1;
  - **H2 holds in part:** the violin improvisation and the room-only start of the festival are empty; the taksim soundcheck is not (54.2 BPM), and the listener tapped a steady 105 BPM in it (four passes, two agreeing);
  - **H3 / krivo horo: not testable.** The listener tapped an even pulse (0.77 s) and the excerpt's ladder is empty, so there is no level above the beat to judge. The whole recording's ladder (353.7, 185.3, 92.7, 30.9 BPM) does not hold the tapped 77.6 BPM.
- **Decision, by the rule fixed before the run:** H1 fails and H2 fails in part, so the failures go to a defect issue (#41) and `pts/ladder.py` is not changed on this material. The live set is development data from now on. On the scoreboard: the live-beat prediction is **false**, the empty-controls prediction **partly** true, the krivo horo prediction **not testable** (kept, out of the true and false counts).

---

### 2026-11-27-ladder-diag-001: why the ladder misses on live music (issue #41), diagnosis only

- **Written before the run.** This is a diagnosis on development data (the live set, already scored once), not a test: no hypothesis is accepted or rejected here and `pts/ladder.py` is not changed.
- **Reading of the code first:** the seed is searched between 0.25 and 2.0 s (240 to 30 BPM) and levels may reach 4.5 s (13 BPM). So the slowest tapped beats (claps at 48 BPM, the waltz at 65 BPM) are inside the range by construction; "too slow for the ladder" is not the explanation, and the question becomes which test rejects them.
- **Part A, synthetic:** click trains of 30 s at 20 to 300 BPM, plain, with timing jitter (2% and 5% of the beat), with a slow tempo drift (3% and 6% over the excerpt), and with an accent every 3rd beat. For each: is the beat on the ladder, and which test rejects it if not.
- **Part B, live:** for every labelled excerpt whose tapped beat is not on its ladder: the seed's candidates and evidence; the four confirmation tests (significance, repetitions, stability in both halves, return) applied at the tapped beat itself; the accent t for groupings by 2 and 3 from each level towards the tapped beat; the tempo drift measured from the taps (median interval in the first against the second half).
- **Use of the result:** a list of causes, each with the tracks it explains. A fix is then written down here with its own held-out check (new tapped recordings) before any change to `pts/ladder.py`.


### 2026-11-27-ladder-diag-001, outcome

- **Run:** `20261127T143255Z-diag-78689d347713` (code at 78689d3).
- **Synthetic:** plain clicks are on the ladder from 35 to 300 BPM (the seed range ends at 30 BPM, by design); a slow drift of 3% or 6% and an accent every 3rd beat change nothing. **Timing jitter of 5% of the beat breaks the slow tempi:** at 40, 48, 60, 65 and 70 BPM the beat's peak falls below 5 sigma, and at 60 to 70 BPM the ladder reports only half the tempo (30.2 to 35.2 BPM). Sharp clicks smeared by jitter flatten the autocorrelation peak.
- **Live, 10 labelled excerpts whose tapped beat is not on the ladder; the cause at the tapped beat:**
  - **Stability in both halves is the only failing test (5 tracks):** waltz (halves 3.35 and 7.24, need 3.54), 1923 jazz (4.50, 2.88), beach celebration recorded on the move (2.70, 3.96), Lex's claps (2.49, 17.55: the first half of the excerpt is not yet steady), tambura (5.32, 2.55). The whole-excerpt peak passes in each (5.7 to 13.8 sigma).
  - **A grouping without an accent is not added (3 tracks):** the jig's tapped beat passes all four tests (9.7 sigma, halves 6.1 and 6.1) but the accent t is 1.51 (need 2.0); the waltz's 1.73; the tambura's 0.87 (and its grouping would lie 4% from the tapped beat).
  - **The onset envelope does not carry the tapped beat (3 tracks):** a 1923 blues record (3.2 sigma), the krivo horo (2.1), Lex's free voice (-0.5). The voice has no percussive onsets.
  - **Taksim control:** the tapped beat is absent from the signal (0.4 sigma); the listener imposed a beat on free rhythm. The ladder's own 54.2 BPM there is a separate question (H2).
- **Two hypotheses from the planning discussion are not supported:** the lowest reportable tempo is not the cause (all tapped beats are inside the range and their peaks are found), and the ladder does not use a background estimated from the track, so a contaminated null cannot be the cause.
- **Candidate fixes, not yet planned or run:** (1) confirmation by the calibrated surrogate p of step calib-001 instead of the fixed sigma rules, which calib-001 found conservative; (2) an onset envelope smoothed in proportion to the candidate lag, against jitter; (3) groupings without an accent reported as a separate role, scored apart; (4) a non-percussive feature (harmonic change) for voice and soft onsets. Each needs its own plan here and a held-out check on new tapped recordings.
