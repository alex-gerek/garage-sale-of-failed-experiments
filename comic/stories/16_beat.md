# 16. The Better Beat

![Comic in seven panels: a program taps along to music and sometimes picks the wrong beat. Listening to low, middle and high drums apart seems to help, until we take two habits out of our own test drummer. Then the best scores are almost equal.](16_beat.svg)

---

# The full explanation

**In short.** Our program for finding the beat sometimes tapped twice too slowly or twice too fast. We hoped that it would do better if it heard low, middle and high drums apart. On 1,920 test pieces from our own generator it did: 98.1 % right instead of 93.4 %. Then we saw that our generator had two habits in how it played the hi-hat, and both gave the answer away. Without them the best scores were almost equal: 95.7 against 95.5 %. Only the weaker of our two methods still gained something, and it merely caught up with the stronger one. On the same day, another improvement met the same fate: five more hits on sounds we knew, none on new ones.

**What you can reuse:** a way to take the habits out of a test one by one, a second generator as a judge, and the reason why a large and "significant" gain can still be worth nothing.

## 1. The problem

[Periodic Table of Sound](https://github.com/alex-gerek/periodic-table-of-sound) is our open project about measuring sound. One of its questions: where is the beat?

That music repeats is easy to measure. But it repeats on several levels at once: every half beat, every beat, every two beats, every bar. All of them are true repeats. Only one is the beat, the one to which most people would tap a foot. If a program takes the wrong level, it says 60 beats per minute instead of 120, or 240.

## 2. The idea

A drum kit is spread over the pitch range: the kick is low, the snare is in the middle, the hi-hat is high. Our program squeezed everything into one curve of "something begins here". Perhaps the parts say more than the sum.

- **One curve:** the whole sound.
- **Three curves:** low (30 to 150 hertz), middle (150 to 2,500) and high (4,000 to 11,000), together with how they fit each other. The one curve was kept as well.

From each curve we took the same simple numbers: how alike the sound is after a quarter, a half, one and two steps, and how uneven the hits are. Two simple methods learned from these numbers: logistic regression, and a vote of the seven most similar examples. We tested in five rounds, split by the set of drum sounds. So the drum sounds and the noise of a test piece had never been heard in training.

## 3. The test pieces

For a fair test one must know the true beat. So we wrote a small generator that plays the drums.

Each piece came in two versions. The pattern was the same, but once with a slow beat and once with a beat **twice as fast**. The program got two possible steps, the long one and the short one, and had to say which was the beat. Twenty sets of drum sounds, 48 patterns and two speeds make 1,920 pieces.

Nothing in the question said that the kick marks the beat. That was a point we had thought about.

## 4. What happened

| | One curve | Three curves added |
|---|---:|---:|
| Right answers | 93.4 % | **98.1 %** |

For each side this is the better of the two methods. The three curves corrected 109 pieces and spoiled 18. A usual test for such pairs (McNemar) gave a large value, 63.8. It is too optimistic here, because many pieces are relatives of each other, but the direction was clear.

It would have been a good moment to stop.

## 5. The two habits of our drummer

Before we built anything on it, we asked *what* the program had found. The new knowledge came through the hi-hat. And we had written the hi-hat ourselves.

**Habit 1: a louder first hit.** Our generator played the first hi-hat of every beat louder than the others. So the high curve simply showed the beat.

**Habit 2: the speed.** Our hi-hat played two or four hits per beat, always. Call the long step 1. Then the hits are 1/2 or 1/4 apart if the beat is slow, and 1/4 or 1/8 apart if it is fast. A distance of 1/8 occurs *only* with the fast beat and 1/2 *only* with the slow one. The program did not have to find the beat. The hi-hat told it.

We took the habits out, one after the other:

| Test pieces | One curve | Three curves added | Corrected / spoiled |
|---|---:|---:|---:|
| As first written | 93.4 % | 98.1 % | 109 / 18 |
| All hi-hats equally loud | 95.1 % | 97.8 % | 67 / 17 |
| **And with the same distances for both beats** | **95.5 %** | **95.7 %** | **61 / 56** |

The rows have 1,920, 1,840 and 1,760 scored pieces. Without the habits, some pieces sound the same with both beats, and nobody could tell which one was meant. They were left out.

In the last row the best scores nearly match, and 61 against 56 is about what chance does. But the best score is not the whole story. Here are both methods in the last row:

| Without the two habits | One curve | Three curves added |
|---|---:|---:|
| Vote of the seven most similar | 95.5 % | 95.5 % |
| Logistic regression | 90.7 % | 95.7 % |

The three curves still helped the weaker method. It caught up with the stronger one and did not get past it. For the stronger method they brought nothing. There are also single patterns where they helped or did harm (section 9).

## 6. The same day, the same lesson again

Another part of the work was the rule that chooses the beat in the program itself. The first new version had been a real step forward, and we wanted to mend its last errors. Version 2 looked good on the pieces we had worked with: 510 of 520 right instead of 505.

Then we wrote a second generator, with other drums, other patterns, echo and other noise. It was stored together with version 2 before either of them had been run. It was used once:

| 200 new pieces | Right |
|---|---:|
| Old rule | 153 |
| Version 1 | 188 |
| Version 2 | 188 |

The five extra hits had not come along. Version 2 corrected one piece and spoiled one.

There is good news in this table as well: the large step from the old rule to version 1 **did** survive the new generator. That is why such a test is worth the trouble. It can also say yes. But these were still sounds from a computer. How the rules did against a person who taps along is [another experiment](../../periodic-table/tapping-001/README.md).

## 7. What we decided

- The three curves were not built into the program. It stayed simpler.
- Version 2 brought nothing we could measure.
- Our first sentence in the journal was "the bands carry no information about the beat". That was too much. We corrected it: with these features, these two methods and this generator, the best score did not gain.

## 8. Use it in your own work

These are our recommendations.

1. **Your test generator has habits, because you have.** List them before you trust a gain: what is always louder, always faster, always first?
2. **Ask where a gain comes from.** If it all comes through one channel, look at how you made this channel.
3. **Take the habits out one by one** and measure again each time. The table shows which one did what.
4. **A test for chance does not find a habit.** Our gain followed something in the generator that repeats in every piece. Such a gain can look very safe, and still go when the habit goes.
5. **Use a second generator, written differently,** and freeze it before you look. New random numbers in the old generator keep the old habits.
6. **Keep what survives.** Version 1 did.

## 9. Limits

- A hi-hat that marks the beat is not wrong. Real drummers often do it, and then it is a real clue. Whether it helps in real music must be tested with real music. We did not do that here.
- One generator, four beats in each bar, two simple methods, twenty sets of drum sounds. The 1,920 pieces are relatives of each other, so the test for chance is too optimistic in all rows.
- The rows do not contain exactly the same pieces (section 5). This may be one reason why the one curve gets better from row to row.
- The large table compares the better method on each side, and that is not always the same one.
- Equal in total does not mean equal everywhere. In the last row, the three curves solved some patterns that the one curve got wrong, and failed at others that it got right. The original report says the bands did not help where the one curve failed. For single patterns its own table shows otherwise.

## 10. Where the numbers come from

The project is open, so you can check them:

- Three curves: [page](../../periodic-table/bands-001/README.md), [original record](../../periodic-table/bands-001/record.md) and [files](../../periodic-table/bands-001/files/) with the generator, the program and the results of all three rows
- Version 2: [page](../../periodic-table/pulse-003/README.md), [original record](../../periodic-table/pulse-003/record.md) and [files](../../periodic-table/pulse-003/files/) with the second generator

The numbers in panels 4 to 6 are measured. Panel 5 shows the wrong answers, which is 100 minus the values in section 5. The drum patterns are drawings.
