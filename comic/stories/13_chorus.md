# 13. The Chorus That Came Back

![Comic in seven panels: music repeats, so whatever repeats is taken for music. But the chorus comes back too. A meter for small differences between the repeats works on a test loop and is too weak on songs.](13_chorus.svg)

---

# The full explanation

**In short.** Music repeats itself, and this helps to tell it from a voice. But a voice can repeat too, in every chorus. We hoped that the two repeat in different ways: the synthesizer exactly, the singer with small differences. So we measured how much a sound varies from repeat to repeat. On a small test loop this worked. On songs it pointed in the right direction in 34 of 35 mixes, but so weakly that it was far below what we needed. In one song the ranking was even reversed: there the voice tended to vary less than the music.

**What you can reuse:** a simple measure for "how exact is this repeat", a way to test a clue before building anything with it, and a test loop that fooled us first.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. This test is from the early days. It used no network, only a formula.

That repetition helps to separate music from voice is an old idea, and it is not ours. A drum pattern or a synthesizer line returns every few seconds. If you lay the repeats on top of each other, the returning part becomes clear, and what does not return stands out. That is often the voice.

The weak point is easy to see: **the chorus comes back as well.** Where the voice repeats together with the music, this idea takes the voice for music.

## 2. The idea

A machine plays the same loop in the same way each time. A person never sings a line twice in quite the same way: the pitch, the moment and the pronunciation move a little. So the *spread* between the repeats might show who is who.

1. **Cut the sound into cells** of time and frequency with a Fourier transform.
2. **For each moment, find the moments of the song that sound most like it.** These are the repeats.
3. **Take the loudness of the same cell in all the repeats** and compute the quartiles: `Q25`, the median and `Q75`.
4. **The spread is** `(Q75 − Q25) / median`. If all repeats are alike, it is 0. The more they differ, the larger it gets.

A small spread should mean music, a large spread should mean voice.

## 3. First a test loop, and our own mistake in it

Before we touched any song, we built a loop in the computer. The loop itself should give a spread of 0. Then we added a tone that was shifted by up to 10 hertz at every repeat. It should give a clear spread.

The first loop **failed**, and the fault was in our test. It consisted of three steady tones, so every moment sounded like every other one. The program picked any moments it liked and not the true repeats. We also took the median over many almost silent cells, and that hid the moving tone.

We repaired the test before any song was read, and wrote the change down: eight different notes in a row, and a mean weighted by energy. Then:

| | Spread |
|---|---:|
| Exact loop | 0.0 |
| Tone that moves at every repeat | 2.7 |

So the formula did what it should.

## 4. The test with songs

We built 35 mixes from separate parts, so we knew the true voice and the true music in each cell. In all of them, voice and music were equally loud. The music came from 18 songs made with a music generator.

- **Live voice:** one recorded voice laid over this music. It was cut at random places, so it does not repeat together with the music.
- **The songs' own voices:** the same songs with the voices that the generator had made for them. Here the chorus can repeat with the music. One song was left out before the run.

We asked only in the hard places: cells in the middle pitch range where most of the sound already looked like repeating music. That is where the new clue was needed.

**The question** was a kind of quiz. Take one cell in which the voice is stronger and one in which the music is stronger. Does the voice cell have the larger spread? A coin is right in 50 of 100 cases. This number is known as AUC, the area under the ROC curve. Every possible pair counts, loud cells weigh more than quiet ones, and a tie counts as half. So "63 of 100" below is short for an energy-weighted AUC of 0.63. We did not draw 100 pairs.

We fixed in advance what we needed: at least **75 of 100** on the 12 songs with their own voices that we used for development. Below that, nothing more would be built.

## 5. What happened

| Mixes | Right in 100 |
|---|---:|
| Live voice, 12 songs | 67 |
| Live voice, 6 later songs | 70 |
| **The songs' own voices, 12 songs** | **63** (needed: 75) |
| The songs' own voices, 5 later songs | 61 |

The direction was right in 34 of 35 mixes. But the clue was weak everywhere, and weakest for the songs' own voices, for which we had invented it.

A second, simpler clue ran along for comparison: how fast the loudness of a cell changes from one moment to the next. It reached 51 to 61 of 100, close to the coin.

So the test was closed. We had prepared two ways to use the spread in the separation. Neither was run.

## 6. Why did it not work?

**What the numbers say.** An AUC of 0.63 means: in about 63 % of the weighted comparisons the voice cell had the larger spread. In the other 37 % or so it was the *music* cell. So the two groups overlap widely, and "exact machine, free singer" is too simple for these mixes.

**The clearest example** is one song with its own voice. There the AUC was 0.36, clearly worse than a coin. The ranking was reversed: by our measure, the voice tended to vary *less* than the music around it.

**What we suspect.** The voices of these songs were made by a generator. Perhaps it brings a chorus back almost as a copy. The one song fits this well. But we did not measure how alike the choruses are, so it stays a guess.

**What this does not explain.** The live voice did not repeat with the music at all, and even there the clue reached no more than 70. So copied choruses cannot explain the whole result. We did not separate the other reasons. Possible ones are other instruments in the same cell, effects that move slowly, or "repeats" that only sound alike and are not true repeats.

## 7. What we changed

- The spread was closed as a clue that decides alone. Whether it adds something as one clue among several, with learned weights, was not tested here.
- The open question became clearer. To find a voice that repeats, one needs a clue that says something about *voices* and not only about repeating. This is our conclusion, not a result of the test.

## 8. Use it in your own work

These are our recommendations.

1. **Test the clue before you build the machine.** One number for "can it tell the two apart?" took one short run and saved us two versions of a separator.
2. **Fix the needed value first.** "Right in 34 of 35 mixes" sounds like success. The needed value kept us honest.
3. **Direction is not strength.** A clue can point the right way almost always and still be wrong in every third pair.
4. **Ask in the hard places.** A clue that works where everything is clear already is not needed.
5. **Test your test.** If a loop of your own fails, look at the loop first. If you change it, do that before you see real data, and write it down.
6. **Do not assume that singers vary and machines do not.** With generated or copied vocals the opposite can happen.

## 9. Limits

- One formula for the spread and one way to find the repeats. If the repeats are found badly, the spread is wrong as well.
- All music was made with a generator. Music played by people was not tested. It never repeats exactly, so the idea may be even weaker there.
- One live voice. The 18 songs include several versions of the same song, so they are not 18 independent pieces of evidence.
- The needed value of 75 was our own choice.

## 10. Where the numbers come from

They come from the journal of Snip and the results of the run, and were checked against them. The journal and the code are closed, so a reader cannot check them here.

The bars in panel 5 are measured. The curves in panels 3 and 6 are sketches.

Page of the experiment: [Spread across repeats](../../snip/stage1-012/README.md).
