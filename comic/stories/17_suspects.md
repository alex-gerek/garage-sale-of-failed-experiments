# 17. The Wrong Suspects

![Comic in seven panels: some voice was left in the music. The backing singers are suspected, then an instrument that comes in while a note is held. Both are tested, and neither can be found guilty.](17_suspects.svg)

---

# The full explanation

**In short.** After taking the voice out of a song, we could still hear a quiet voice in the music. It sounded like the backing singers. So we measured lead and backing voice separately in 18 songs. The backing singers were not the main source: about the same share of both voices had stayed, and the rest of the lead was much louder. Two weeks later we had a second suspect, the moment when an instrument comes in while a voice holds a note. That did not hold either: the effect was there in 2 of 9 groups, and in 4 it pointed the other way.

**What you can reuse:** a way to measure how much of each voice is left, a fair comparison for "it always happens at this moment", and two questions to ask before you build a repair.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. No splitter is perfect. Some voice stays in the music, and sometimes one can hear it.

When you hear such a rest, your head offers a culprit at once. The first test is from the early days, before there was a network. We had heard a quiet, sung whisper in the music and thought of the backing singers. That was easy to believe:

- they are often quieter than the lead,
- they are often placed to the sides of the stereo image,
- and they may repeat together with the music.

The second test came later, with the network. A held note seemed to break off just as a guitar came in.

## 2. How to question the first suspects

We took 18 songs for which lead, backing voices and music exist as separate tracks. We mixed them, took the voice out, and looked at the music that was left. Then we asked for the three amounts that explain it best:

`what is left = a · music + r1 · lead + r2 · backing`

This is an ordinary least-squares fit. `r` is the share of the amplitude that stayed: 0 means that the voice is gone, 1 means that nothing was removed. We tested the fit first on noise with known shares, 0.3 and 0.8. It gave back 0.300 and 0.800.

Before the run we wrote down what "guilty" means: the backing share must be larger by at least 0.15 in the median, and larger in at least two thirds of the songs.

## 3. What we found

| Middle value of 18 songs | Lead | Backing |
|---|---:|---:|
| Share that stayed in the music | 0.31 | 0.26 |

- The middle value of the difference was −0.01. The backing voices had the larger share in 9 of 18 songs. That is a draw.
- The rest of the **lead** was clearly louder than the rest of the backing voices, because the lead is louder to begin with.

So in these songs, most of the voice left in the music came from the lead.

We had also prepared two explanations, in case the suspects were guilty:

- **Is it the width?** The backing voices did sit wider in the stereo image. But width said less about how much stayed than we had asked for.
- **Is it the repeating?** The backing voices did not repeat more than the lead in the median. So this explanation failed as well. But one number stood out: *among* the backing voices, those that repeated more with the music also stayed more. This was not what we had set out to test, so it is only a trace. It leads to [story 13](13_chorus.md).

What we had really heard, the test does not say. A quiet rest of the lead is possible.

## 4. The second suspect

A held note, then a guitar comes in, and the voice seems to break. There is an idea in hearing research, "old plus new", which says that our ear treats such a moment as: the old sound goes on, and something new was added. Perhaps our program was not that clever.

An earlier test had already spoken against it: sudden beginnings in the music as a whole lost no more voice than quiet stretches. So we said before the run that a small effect or none was more likely. This time we looked at the exact scene:

1. **The voice goes on.** It sounds without a break before and after the moment, and its pitch stays within one and a half semitones.
2. **An instrument enters.** In one narrow band of pitch, the music was clearly quieter than the voice and then suddenly rises.
3. **The comparison.** Take other moments in which the voice goes on in the same way, but nothing enters. Use the same band, and the same balance between voice and music.
4. **A blind alley, on purpose.** Move the entry times by half a song and measure again. If the "effect" is still there, it was not the entry.

"Guilty" needed three things: at least 1 dB more loss than in the comparison, no such loss in the blind alley, and both in at least 9 of 12 groups of songs by the same singer.

## 5. What we found this time

Nine groups had enough such moments.

- In **two of nine** groups, more voice was lost after an entry, and the blind alley was empty. That is what we had called guilty.
- One more group lost clearly more. But there the blind alley showed the same, so it does not count.
- Two groups lost a little more, less than the 1 dB we had asked for.
- **Four groups went the other way:** the voice lost less after an entry.

We had asked for nine. And such moments held only about 2 % of all the lost voice, hardly more than their part of the voice itself. Even a perfect repair at these places could not have changed much.

We give the outcome and not the single values, because Snip is closed.

## 6. Why were we wrong?

**What the numbers say.** In these 18 mixes, the backing voices were not kept more than the lead. The second suspect was rare, and its effect changed direction from group to group. Neither test tells where the voice that we heard came from.

**Why did it feel so convincing?** We did not test that. Our guess: one notices a leak at moments that stand out, and remembers those. The many dull places where the same amount is lost do not make a story.

**What stays unknown.** Why some groups lost more after an entry and others less.

## 7. What we changed

- No repair for backing vocals and none for entries was built. That is the real gain of both tests.
- The trace about repeating voices was followed up later. It became story 13.

## 8. Use it in your own work

These are our recommendations.

1. **Before you repair a cause, measure its share.** Ask two questions: does more go wrong there than elsewhere? And how much of the whole lies there?
2. **"More than elsewhere" needs a fair elsewhere.** Compare with moments that are alike in all points except the suspected one.
3. **Shift the times and measure again.** It costs one more line of code and catches effects that are everywhere.
4. **Loud and frequent are two things.** The share that stayed was equal, but the lead was louder. Say which one you mean.
5. **Write down what "guilty" means before you look.** With 3 of 9 groups above the line, it is tempting to begin explaining.
6. **Trust your ear that something is wrong,** and not your first idea why.

## 9. Limits

- Test one: 18 songs, all made with a music generator, some of them versions of each other. In one excerpt the lead track was nearly silent, and in one song lead and backing tracks were almost the same. Without these two the result does not change (this check was made afterwards).
- The share says how much stayed on average, not how disturbing it sounds.
- Test two: 12 groups, 9 with enough data. In one of the nine, only 5 % of the voice at such moments found a fair partner for the comparison. Its number says little.
- What counts as an entry is our own rule. The scene we had heard may well exist, in songs or at volumes that we did not test.
- The two tests looked at two different versions of our program.

## 10. Where the numbers come from

They come from the journal of Snip and the results of the runs, and were checked against them. The journal and the code are closed, so a reader cannot check them here.

The bars in panel 3 are measured. They belong to an early version. Panel 5 shows the outcome for each group and no sizes.

Pages of the experiments: [Are backing vocals the problem?](../../snip/stage1-010/README.md) and [Voice lost when an instrument enters](../../snip/oldnew-001/README.md).
