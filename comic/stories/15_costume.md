# 15. The Noise Costume

![Comic in seven panels: a voice hisses and a synthesizer does not, so a meter for bright sound should tell them apart. But a little quiet noise is enough, and the synthesizer reads like a voice. A second try with consonants and drums is better than a coin and still not good enough.](15_costume.svg)

---

# The full explanation

**In short.** In the high notes a voice stays bright, because it breathes and hisses. The synthesizers we had looked at were much darker there. So brightness should tell the two apart. Before we tried it on songs, we tested it on four sounds of our own, and it failed: a dark tone with noise 30 dB quieter gave the same reading as a voice. A look at songs agreed with this: 47 of 100, and a coin gets 50. A second test, with consonants against drums, reached 70 of 100. We had asked for 80. Used in the separation, it made the high part worse: more voice stayed in the music.

**What you can reuse:** a test with four sounds that can stop a bad idea in minutes, the reason why slopes and noise do not go together, and a warning about scores that count every small piece equally.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. These two tests are from the early days. They used formulas and no network.

At that time we had a rough first estimate of the voice. It contained the voice, and also parts of instruments that had slipped in. In the middle of the pitch range, where voice and synthesizers share the same notes, we could not tell which was which.

## 2. The first idea: look higher up

A sung note is not only a note. Above it there are overtones, breath and hiss. In an earlier study of ours, with separate tracks, we had measured how fast the sound gets weaker above about 1,500 hertz:

| | Loss per octave |
|---|---:|
| Voice | about 4 dB |
| Synthesizer and keys | about 13 dB |

An octave is a doubling of the frequency. So the voice falls gently and the synthesizer steeply. On separate tracks this clue was good: 91 of 100 (section 5 explains this number).

We already knew that in a finished mix it was nearly useless, because drums and everything else share the high range. Our hope was that our first estimate of the voice was cleaner up there than the mix.

The measure is simple:

1. Take a short moment of sound and compute its spectrum.
2. Divide the high range into narrow bands and take the mean power in each, in dB.
3. Fit a straight line through these levels, with octaves on the horizontal axis. Its slope is the reading.

Use the *mean* power per band and not the sum. Higher bands are wider, so a sum makes every sound look brighter than it is.

## 3. Four sounds before the first song

We wrote down in advance: before any song is read, the meter must pass a test with four tones made in the computer. Two fall by 4 dB per octave, like a voice. Two fall by 13, like a synthesizer. One of each pair gets some white noise, 30 dB quieter than the tone. The reading may be wrong by 1.5 at most.

| Tone | True slope | Reading |
|---|---:|---:|
| Like a voice | −4 | −3.96 |
| Like a voice, with noise | −4 | −3.95 |
| Like a synthesizer | −13 | −12.84 |
| **Like a synthesizer, with noise** | **−13** | **−3.90** |

The last one failed, and not by a little. With a bit of noise the dark tone read just like the voice.

By our own rule the test was over. The planned separation with this clue was never run.

## 4. Why did it happen?

This part is not a guess. It follows from the numbers.

A tone that loses 13 dB per octave gets quiet very quickly. White noise does not get quieter: it is equally strong in every band. In our tone, the overtones sank below the noise at about 3,000 hertz. From there on the meter no longer measured the tone. It measured the noise, and noise is flat. The line through both parts came out at −3.9.

So the clue asks "is there something broad and quiet up here?" and not "is this a voice?". The voice says yes because it breathes. But a bit of cymbal, some reverb or the hiss of a recording should say yes as well. A real mix is full of such things.

## 5. Did the songs agree?

The test was already closed. We looked at 12 mixes anyway, once and only out of curiosity, and marked the result as such.

**The question** was a kind of quiz. Take one moment in which our estimate really held mostly voice, and one in which it held mostly instruments. Does the voice have the gentler slope? A coin is right in 50 of 100 cases. This number is called AUC, the area under the ROC curve. We write 0.47 as "47 of 100". It is computed from all possible pairs; we did not draw 100 of them.

The result was **47 of 100**. Between the songs it went from 40 to 65. The instruments were often as bright as the voice, or brighter. This fits the test with the four tones. It does not prove that noise was the reason in each song.

## 6. The second try: consonants against drums

The next question was about sounds that are noise themselves. An "s" is noise. A hi-hat is noise too. When both come at the same moment, a splitter easily gives one to the other.

This time we did not trust one clue. For each small piece of the high range we measured five: how long it lasts, how fast it begins, how fast it fades, how flat its spectrum is, and whether there is a peak as the mouth makes it. We added two things we already had: our first estimate, and the distance to the nearest sung vowel. A small formula (logistic regression) learned how to weigh them. It was always tested on a song it had not learned from.

| | Right in 100 |
|---|---:|
| Coin | 50 |
| Our first estimate alone | 53 |
| Distance to the nearest vowel alone | 53 |
| **All together** | **70** |
| Needed, fixed in advance | 80 |

So there is information in these clues. But it was less than we had asked for.

We had planned to report what happens if this formula decides in the high range, even if the quiz failed. It made things worse: the middle value of 12 mixes for the voice left in the music got **worse** by 2.9 dB there. For this score, that is roughly a doubling of the energy ratio. It does not mean that every song had twice as much. Over the whole range the change was small.

**How can a clue be better and the result worse?** The quiz counts every piece the same. The separation is judged by energy, so loud pieces count more in the final score. We suspect that the formula failed above all on the loud ones, because it had learned from quiet and loud pieces alike. We did not test this explanation.

## 7. What we changed

- The slope was closed as a clue for sounds that are mixed with noise. One could measure single overtones instead, which stand out from the noise. For that one must first find them in a mix, and that is a hard task of its own.
- The formula for consonants was closed in this form. Another way to use the same clues was not tested here.
- The habit of testing with sounds of our own first has stayed.

## 8. Use it in your own work

These are our recommendations.

1. **Test a clue on sounds you made yourself, before the first song.** Build the case that should break it. For anything that measures a slope, this is quiet noise.
2. **Add noise at a level that really occurs.** Without noise, our meter was right to within 0.2. That alone would have looked like a success.
3. **When you fit a line, ask what it touches.** If the sound sinks below the noise, leave these bands out or say that there is no reading.
4. **A clue from clean tracks is only a hope.** Ours had 91 of 100 there.
5. **Let your score count what your goal counts.** If the result is judged by energy, a score in which every quiet piece has one vote can mislead you.
6. **Do not turn a clue into scissors at once.** "Better than before" in a quiz can still cut worse.

## 9. Limits

- The four tones have one pitch, one kind of noise and one noise level. We did not look for the level at which the meter begins to fail.
- The look at the songs was made after the test had been closed. It carries no weight of its own.
- 12 mixes from 12 songs. All music was made with a generator, and some songs are versions of each other.
- "Voice" and "synthesizer" have many faces. There are bright synthesizers and dark voices. The two slopes are middle values from our own tracks.
- One simple formula for the weights. A stronger one might get more out of the same clues.

## 10. Where the numbers come from

They come from the journal of Snip and the results of the runs, and were checked against them. The journal and the code are closed, so a reader cannot check them here. But you can build a test like the one in section 3 yourself. It needs no song and no code of ours. Your readings will differ a little, because we do not give every setting.

The readings in panel 3 and the bars in panels 5 and 6 are measured. The curves in panels 2 and 5 are sketches.

Pages of the experiments: [Brightness slope as a voice cue](../../snip/stage1-005/README.md) and [Consonants and breath against drums](../../snip/stage1-006/README.md).
