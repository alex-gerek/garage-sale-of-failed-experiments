# 21. The Meter That Loved Noise

![Comic in seven panels: a meter is built to find out which tones dance with the voice. It loves the voice, but it also loves the music without a voice, and then pure noise. Its own steps alone could make the score.](21_meter.svg)

---

# The full explanation

**In short.** When a voice moves up or down, all its tones move together. We built a meter that asks of a small piece of sound: does it move with the voice? It passed its first tests. Then a short try on a real song gave a warning: the meter was almost as happy with the music alone, without any voice. So we gave it pure noise, and it scored 0.96 out of 1. That high score did not show that anything in the sound moved with the voice. The places where we had told it to look could make the score by themselves. We stopped the experiment before the real run. Whether the idea was good, this experiment cannot say.

**What you can reuse:** three cheap tests for any new measurement, and a small program that shows the mistake in a few seconds.

## 1. The idea

A sung note is a stack of tones: the lowest one, and others at two, three, four times its frequency. If the singer's pitch rises by one percent, every tone in the stack rises by one percent. They move like one body.

An instrument that plays at the same time often moves in another way, or not at all. (Not always. A guitar can bend a note, and a violin has vibrato too.)

So where voice and music overlap, one could ask: does this small piece of sound move with the voice? If it does, perhaps more of it is voice. The idea is old and well founded. We wanted to know how much it says in real songs, for [Snip](../../README.md#what-is-snip), our closed stem splitter. How Snip works is not part of this story.

## 2. The meter

It needs to know the pitch of the voice, moment by moment. For the test we took it from the clean voice. Then:

1. For each tone of the voice, calculate where it should be right now.
2. A spectrum is a row of narrow channels, like a chest of drawers for frequencies. Open the drawer nearest to that place.
3. Measure the exact frequency of the sound in this drawer. (One can read it from how fast the phase turns.)
4. Do this for a short time and compare: does the measured frequency go up and down like the pitch of the voice?

The score is a correlation. 1 means "moves exactly with the voice", 0 means "no connection".

Do you see the mistake? We did not.

## 3. It passed its first tests

Before any song, we tested it on sounds made by a computer.

- A stack of tones that moves like a voice: almost 1. Right.
- A stack of tones that stands still: almost 0. Right.
- And in the short try on a real song, a clean voice: almost 1. Right.

Then came the one reading that nobody had made a condition. In the same song we also measured the music *without* the voice, at the same places. It should have been clearly lower. It was almost 1 as well.

There were two explanations. Perhaps an instrument played the same melody as the singer. Or the meter was broken.

## 4. The noise

Noise has no melody. Nothing in it moves with a singer. So we took white noise, let the meter follow an invented voice, and got **0.96**.

That decided it. The instrument with the melody was not needed as an explanation. The meter was broken.

## 5. What had happened

The voice moves, so the place where we look moves: now this drawer, now the next one, then back. And each drawer can only contain frequencies near its own place. Whatever sound there is, noise too, the measured frequency is always *about* the frequency of the drawer.

So the readings went up and down with the voice, because **we** went up and down with the voice. Our own steps alone could make a high score.

Why did the still tone pass? If one strong tone fills a drawer and the drawers next to it, all of them report this one tone, and the reading stands still. This works for the low tones of a sound. They move by only a few hertz, so we stay in the same drawer or next to it. For the high tones the same movement of the voice is many hertz wide. We walk past many drawers, and our steps win again. Our test sound had only strong, low tones. So the meter could react to a sound, and in this friendly case it did.

## 6. See it yourself

The code of Snip is closed. So we wrote a small, separate program for this page: [21_meter_toy.py](21_meter_toy.py). It has other settings than ours, but it makes the same kind of mistake. It needs Python with numpy and runs for a few seconds.

| The invented voice moves by | The voice itself | A still sound | The same still sound, only its 5 lowest tones scored | White noise | Not listening at all |
|---|---:|---:|---:|---:|---:|
| 25 cents up and down | 0.99 | 0.12 | 0.01 | 0.86 | 0.98 |
| **50 cents** | **1.00** | **0.85** | **0.05** | **0.96** | **0.99** |
| 100 cents | 1.00 | 0.96 | 0.17 | 0.99 | 1.00 |

(100 cents are one semitone, one key on the piano. White noise was tried five times, and the results agree to two decimals.)

Look at the last column. There the program does not listen. It takes the middle of each drawer as "the measured frequency" and never opens the sound. It gets 0.98 to 1.00. **If a meter gives a high score without a sound, its high score says nothing about the sound.**

The still sound shows how one can be fooled. It always has 20 tones. If the meter scores only the 5 lowest, the result is near zero in the first two rows, and the meter looks healthy. That is how our first check could pass. If it scores all 20, the same sound gets 0.85 in the middle row.

That noise gets 0.96 here as well is a coincidence of the settings. It does not confirm our number. It only shows how the mistake works.

## 7. What we decided

- We stopped before the real run. It would have taken less than an hour and given a full table of numbers. They would have looked fine, and meant nothing.
- We did not repair the meter quietly and go on. A new meter is a new experiment with its own rules, written down first.
- The new rules said: pure noise and still sounds must give a score near zero, *while the voice moves*. Otherwise nothing is measured.

A new meter passed these tests on the same day. What became of the idea after that is a story for another time.

## 8. Use it in your own work

These are our recommendations.

1. **Test a new measurement on noise first.** It must score low there. This takes seconds.
2. **Then test it on nothing.** Replace the data by something that cannot contain the answer, and keep everything else. What is left is the score of your own method.
3. **Then test it on the wrong thing:** here, music without the voice. If right and wrong get the same score, the score is worth nothing, however high it is.
4. **Be careful when the same knowledge goes in twice.** Our pitch curve decided where to look *and* was the thing we compared with. Then agreement is no surprise.
5. **Choose test sounds that are hard, not friendly.** A few strong, low tones that stand still were a wrong sound that the meter could recognise.
6. **Be suspicious when all is well.** 0.96 is a wonderful number.
7. **Make a short try before the long run,** and look at more than the one number you hope for.

## 9. Limits

- This experiment says nothing about the idea. It was never tested here.
- The short try was the first minute of one song. That was enough for a suspicion. The noise gave the proof.
- 0.96 belongs to one setting of the invented voice, 50 cents up and down. With smaller movements the score was lower, but still far too high.
- The toy is our own illustration, made for this page on 2026-12-30. It is not the original test.

## 10. Where the numbers come from

The 0.96 in panel 5 is from the diagnosis in the journal of Snip. The journal and the code are closed, so a reader cannot check it here. The words "almost 1" and "almost 0" stand for measured values that we do not give.

The bars in panel 5 and the table in section 6 are from the [toy](21_meter_toy.py). Everybody can check them. Panel 6 is a drawing.

Page of the experiment: [Common motion of the harmonics, first version](../../snip/comod-001/README.md). In our open project PHARMAKON we had tried a related idea before: [Harmonics that move together](../../pharmakon/coherent-fm/README.md).
