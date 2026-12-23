> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## Whisper out of Drums (whisper_rule.py, 2026-11-24): drums cleaner, vocals not reliably, not shipped
After the product split (with the kick step), every Drums bin above 1.5 kHz gets a whisper probability from the physics of its 1/3-octave band and frame measured on the mix (duration capped at ±1 s, attack, decay, beat periodicity, 2-8 Hz modulation, flatness, slope, formant-peak prominence; vectorised feature maps, ~4 s per 60 s excerpt); that share of the bin moves to Vocals. Model: HistGradientBoosting, dev scored by a model trained on the other dev songs, extra by one trained on all dev. Logs work\whisper_*.log.

Drums / Vocals change vs the product split (mean, worst track, songs where both >= 0):
| variant | dev drums | dev vocals | dev both >= 0 | extra drums | extra vocals | extra both >= 0 |
|---|---|---|---|---|---|---|
| readable rule (duration > 190 ms and formant peak > 6 dB) | +0.08 / +0.02 | −0.14 / −1.41 | 5 of 10 | +0.10 / +0.02 | +0.04 / −0.15 | 4 of 6 |
| model (whisper vs drums cells), soft p | +0.25 / +0.10 | −0.28 / −3.14 | 5 | +0.22 / +0.03 | −0.22 / −0.54 | 1 |
| model (voice vs everything else in the bin), soft p^2 | +0.16 / +0.05 | −0.02 / −2.04 | 7 | +0.18 / +0.02 | −0.02 / −0.22 | 4 |
| same, moved to Other instead of Vocals | drums same | Other −0.36 / −1.28 | 1 | | Other −0.27 / −0.44 | 0 |

Drums get cleaner on every one of the 16 songs (+0.1 to +0.25 dB), but the moved material also holds noise that is not voice (synth noise, FX, cymbal tails), so the vocal bus loses on several songs (Metro −2 to −3.4 dB, Pure voltage up to −1.3 dB). Training against every other source instead of drums only halves the damage but does not remove it. Same asymmetry as the comb cut: a wrong move costs more than a right move gains, and AUC 0.84 is not precise enough. Moving to Other is worse (the whisper is voice). Not shipped. Left for the December data and the own-model work, as Lex planned.

### December idea: speech over a metronome, subtract what repeats (2026-11-25, not started)
Lex, listening to The Glass Architect from 0:33: the words in Drums are spoken (not whispered) over a metronome-like click whose pitch matches the voice, so pitch cannot separate them. A human separates them because the click repeats exactly (same timbre, level and spacing every time) while speech never repeats (formants move every 0.1-0.2 s, noisy consonants between vowels, irregular syllable rhythm, intonation drifts along the phrase).
- Idea (own maths): find the click period from the beat / onset grid, average the aligned repeats into a click template (median per STFT bin, REPET-style), subtract it at every repeat; what does not repeat is the voice candidate. Then confirm "voice" with the formant / passport physics already built (cep / LPC formants, 3-6 Hz syllable modulation, flatness of consonants) before moving anything to Vocals, because a wrong move costs more than a right one gains.
- Speech recognition (Whisper etc.) considered and rejected (Lex agreed): a third-party pretrained model breaks the own-maths rule, and it gives text and times, not which part of the sound is the voice. Its strength (Lex's point) is recognising that speech is there even under music; our own counterpart is passport step C (speech / singing / rap / shout on the December songs): a speech-presence detector from syllable rate, formant transitions and consonant bursts, without words.
- Data: Lex generated December songs with whisper and speech (10 so far, download after Dec 1). Do not tune on The Glass Architect (test_reels, already used). Develop on dev songs with spoken parts if any, check once on the December batch.
