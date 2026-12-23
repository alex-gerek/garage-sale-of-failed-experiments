> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## 38. Own stem separation: the kick belongs to the drums

**Ruler.** Suno stems of 7 of Lex's own tracks, grouped into the 4 buses (vocals, drums, bass, other), are the reference for PHARMAKON's own separator (`split_audio_to_stems`, used by split-and-master). Metric: SI-SDR per bus on a 60 s excerpt from 30 % into each track (`<local>/sep_bench.py`; the audio is private and stays outside the repository). A bus more than 40 dB below the mix in the excerpt is not scored. Reference row "no separation" (the mix used as every bus): vocals −15.0, drums −0.1, bass −2.6, other −9.3 dB.

**Problem.** 3.2 sent everything below 130 Hz to the bass (Butterworth low-pass) and separated drums only above it. The kick body went to Bass.wav and Drums.wav had no kick: drums −11.5 dB, worse than no separation at all; bass −3.8 dB, also below the no-separation row.

**Fix.** Below `STEM_BASS_HZ` = 150 Hz a full-band-resolution HPSS (4096-sample window, 17-frame / 17-bin medians, power-2 soft masks) splits the low end: percussive → drums (the kick), harmonic → bass (True-Mono as before). Above 150 Hz the 3.2 short-window path is kept (2048 window, medians 15, power 1.8, the same vocal stage). Tried and rejected: the long window over the whole band (drums −3.9, other −3.1, but vocals −9.1: it took consonants and short syllables for hits), and the same with the 3.2 HPSS re-applied for the vocal stage (vocals −9.0).

**Result** (mean of 7 tracks; vocals 6, one excerpt has none): drums −11.5 → **−4.4 dB** (better on 7/7), bass −3.8 → **−3.1** (7/7), vocals −8.2 → −8.4, other −3.6 → −4.0. Split-and-master's sound changes in the low end only. Not changed: the default single-file chain, which does not split.

**Also tried for the voice (not shipped):** bar-synchronous repetition on PHARMAKON's grid (accompaniment = per-bin median of the bars, globally or over the 4 or 8 neighbouring bars): vocals at best +0.1 dB, other −3.7 to −8.7 dB worse. Suno accompaniments vary too much from bar to bar for a repetition model. Next: a pitch-contour (harmonic comb) model of the voice.

**Voice by its pitch contour (research, not shipped).** Model: predominant f0 (harmonic summation over 8 harmonics, 80–1000 Hz, Viterbi with a jump penalty and an unvoiced state), vocal = Gaussian combs at h·f0, h = 1…20, above 150 Hz. On the mix: vocals −13.0 dB (worse than the current −8.4). Diagnosis on the same 6 excerpts:
- the comb model holds the voice: applied to the clean Suno vocal stem it keeps +3.8 dB SI-SDR;
- with the f0 tracked on the clean stem ("oracle f0") the comb pulls the voice out of the MIX at **−3.3 dB, 5 dB better than the current separator**;
- the f0 tracked on the mix matches the voice's f0 (within half a semitone) on only 30 % of voiced frames: the tracker follows synth leads and pads.
So the model is sound and the bottleneck is voice-f0 tracking in a mix. Next: make the tracker prefer a voice (pitch modulation, stereo centre, formant envelope, octave checks), scored by f0 agreement with the stem, then by vocal SI-SDR.
