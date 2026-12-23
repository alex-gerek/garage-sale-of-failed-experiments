> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## 47. Split: the four stems add back to the mix (masks on the simplex)

**Measured first.** The four stems of the split did not add back to the mix: on 16 tracks (60 s excerpts) the difference mix − (sum of the stems) was only 23.4 dB below the mix on average, 17.4 dB at worst. Two causes: Vocals took the full vocal mask of the harmonic Mid while Other gave up only 0.85 of it, so the stems held the mix plus 0.15 × Vocals; and the harmonic Side below 150 Hz went to no stem (Bass is True-Mono). Split-and-master sums the stems at unity, so the centre / voice part came out about 15 % (≈ 1.2 dB) over the balance of the original mix.

**Fix.** Each STFT cell is one point on the simplex (shares ≥ 0, sum 1): in the harmonic Mid, Vocals take `STEM_VOCAL_SHARE` (0.85) × the vocal mask and Other takes the rest; the low harmonic Side goes to Other. The stems now sum to the mix to float precision (184 dB below it; 120 dB after a 24-bit export).

**Measured (SI-SDR against Suno stems, 16 tracks):** unchanged on every track and every bus (Other is the same signal; Vocals is 1.41 dB quieter and SI-SDR is scale-invariant). Variants tried and not taken: Vocals with the full mask and Other = harmonic − Vocals (Other −0.15 dB mean, worse on 10 of 16); mask smoothing averaged in Fisher–Rao (√) or Aitchison (log-ratio) geometry (Vocals −0.25 / −0.70 dB); a softer share (Aitchison power 0.7: +0.10 dB mean but worse on 5 of 16). Demo 1 split-and-master: −0.43 / −11.18 → −0.46 / −11.25 dBTP / LUFS. Listened by Lex (instrumental track): the new version sounds less harsh, with the lead instruments forward and the background lower, as in the original mix.

Tests: `tests/test_stem_split_simplex.py` (the stems sum back to the mix > 90 dB; Vocals and Bass stay mono; a wide low end lands in Other).
