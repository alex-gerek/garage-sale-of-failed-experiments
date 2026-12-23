> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

### 2026-11-26-seam-002: seam protocol v2, development on studio material (issue #34)

- **State:** planned. Written before any run of the new features.
- **Why a v2:** the pilot (2026-11-26-seam-001) used live recordings as the null, and their background moves more than the joins did. Lex does not remember which archive tracks were extended, so the ground truth will be new Suno tracks with written-down extend times (material request, section 7). The protocol for them must be frozen before they arrive.
- **The question, in two stages:**
  - **Stage 1 (is a join visible?):** at each known join, a feature is compared with the same feature at other places of **the same track**. Per join and feature: the largest value in ±2 s around the join, against the largest values in ±2 s windows centred on every second of the track that is more than 10 s from any join and not in the first or last 10 s. Conformal p per join. Per feature: the number of joins with p <= 0.05 against a one-sided binomial with rate 0.05; Holm correction over the five features at 0.05;
  - **Stage 2 (blind detection):** only if Stage 1 finds a visible feature; designed after Stage 1.
- **Five features, frozen in `seam_features.py` before any run** (mono mix; STFT 2048/512; values every 0.25 s):
  - `envelope`: change of the median log energy in 24 log bands (50 Hz to 16 kHz) over 4 s before and after, mean over bands of |difference| / (1.4826 x pooled MAD + 0.5 dB);
  - `floor`: the largest change over 8 bands (100 Hz to 16 kHz) of the 10th percentile of frame power (dB) over 6 s before and after;
  - `bandwidth`: change of the median ratio of energy above 16 kHz to 8 to 16 kHz (dB) over 6 s before and after;
  - `level`: change of the median total energy (dB) over 2 s before and after;
  - `click` (the short-scale idea of the Blind Signal Discovery detector): from an STFT of 512/128, the median over 4 to 16 kHz of how far one frame's log power rises above both of its neighbours. A join without a crossfade is a one-frame broadband spike; a drum hit decays over several frames.
- **Development sweep (this step):** Suno mixes in Lex's archive (unique files of at least 90 s with a Suno version suffix, excluding separator outputs and speed-changed copies; extend status unknown). Two fake joins per track at seeded times (seed 20261126, at least 20 s from the ends and 30 s apart). Conditions: none (fake joins on untouched audio); splice (audio after the join replaced by audio of the same track at least 30 s away) with no crossfade, 5 ms and 50 ms crossfades; low-pass after the join at 16 and 12 kHz; high shelf above 4 kHz of +1, +2 and +4 dB; level step of +0.5, +1 and +2 dB; white noise at -70, -60 and -50 dB re track RMS.
- **What the sweep is for:** the sensitivity of each feature to each kind and size of join, so that the real result can be read ("no feature saw the joins" means "the joins are smaller than these limits"). No feature is changed after the sweep; the protocol freezes all five.
- **Hypothesis to check the method:** with no join written, each feature has p <= 0.05 at about 5% of the fake joins (at most 10%).
- **Development run:** `20261126T145945Z-dev-f91c371fc8cf` (code at f91c371, 3820 s), one run. 21 Suno mixes, 42 fake joins per condition.
- **Outcome:**
  - **calibration holds:** with no join written, 1 to 3 of 42 fake joins have p <= 0.05 for each feature (2 to 7%; target at most 10%);
  - **what the features see:** a low-pass at 12 kHz after the join, seen by `bandwidth` in 28 of 42 (67%); at 16 kHz, 8 of 42 (19%). Splices of the same track, seen by `floor` in 9 to 12 of 42 (21 to 29%) and by `level` in 7 to 11 (17 to 26%); a splice without a crossfade by `click` in 6 of 42 (14%), with a 5 or 50 ms crossfade not (0 to 5%);
  - **what they do not see:** level steps of +0.5 to +2 dB, a high shelf of +1 to +4 dB, and white noise down to -50 dB stay at the chance rate (2 to 14%). In music the medians of level and spectrum move by more than this within a few seconds anyway, so a join of this size is below the music's own motion at the same place in the track.
- **Reading for the real joins:** if Stage 1 finds nothing, Suno's joins are smaller than a 12 kHz bandwidth change and than an audible splice; it would not exclude small changes of level, tilt or noise. As planned, no feature is changed after the sweep: `PROTOCOL.md` and `seam_features.py` stay frozen (SHA-256 b7243441…).
- **Material status:** Lex generated a first extended track on 2026-11-26 (Paper Wings Ballad, Suno v6, extend from 1:29.0) but Suno does not allow the download without payment before 1 December. The extend times are being sent to Claude in the chat before any audio exists here.
