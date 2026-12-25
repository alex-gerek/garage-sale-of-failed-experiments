# 11. The Two Sieves

![Comic in seven panels: two sieves are supposed to hold back the music and let the voice fall through. The voice stays in both. The second one fails even after learning its patterns from the true music.](11_sieves.svg)

---

# The full explanation

**In short.** Music repeats: the same chord, the same beat, the same bar. So perhaps the music in a song is made of a few patterns, and what does not fit is the voice. We tried two well-known mathematical sieves built on this idea. Both left more voice in the music than our own program did at that time. The first one did not get by with a few patterns but used well over a hundred. The second one learned its patterns from the true music, which no real song offers, and it failed as well. That second test was worth its time: it told us not to build the expensive part.

**What you can reuse:** a check that shows quickly how many patterns the method really uses for your sound, and a way to test a method with perfect help before you build it.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. In this story, "our program" means Snip as it was in those weeks. It is only the bar that the sieves had to jump. The page gives differences from it and not its own values.

## 2. Sieve 1: few patterns plus the rest

**The idea** is called robust principal component analysis. It was published in 2011 and tried on singing voices soon after. Take the map of the sound, with frequency upwards and time to the right, as one large table of numbers `M`. Split it into two tables:

`M = L + S`

- `L` has **low rank**: it can be put together from a few patterns. That should be the music.
- `S` is **sparse**: almost everywhere zero. That should be the voice.

The computer looks for the pair that makes `rank-like size of L + λ · size of S` as small as possible. Exactly: the sum of the singular values of `L`, plus `λ` times the sum of the absolute values in `S`. The number `λ` sets the price of the voice table. Theory suggests one over the square root of the longer side of the table. We took this value and 1.5 times it, both fixed before the run, and wrote our own solver.

**The test.** We replaced only one part of our program, the middle range of pitch where the voice is hardest to catch, and left the rest alone. 35 mixes with a known voice and known music, equally loud. We leave out the exact settings of the map, because they belong to Snip.

**The result.** Difference between the medians, sieve minus our program, in dB. More voice left is worse, lower quality of the music (SI-SDR) is worse.

| Songs | Voice left, λ × 1 | λ × 1.5 | Quality of the music, λ × 1 | λ × 1.5 |
|---|---:|---:|---:|---:|
| A, 12 songs | +6.1 | +9.2 | −2.7 | −4.8 |
| A, 6 later songs | +6.1 | +8.7 | −2.1 | −4.0 |
| B, 12 songs | +3.8 | +6.2 | −0.9 | −1.9 |
| B, 5 later songs | +1.7 | +3.2 | −0.2 | −1.4 |

To be adopted, a sieve would have had to leave *less* voice without hurting the music. Neither did, on any set.

## 3. Why sieve 1 failed

We counted the patterns. The table had about 280 rows, so 280 patterns can rebuild anything at all. The "few patterns" of `L`, counted down to a thousandth of the strongest one, were **124** (median) with the first setting and **261** with the second.

That is not a sieve any more. With so many patterns, the voice could be put together too. The voice left in the music shows that much of it went into `L`.

This is a statement about the sieve and not about music. We counted the patterns in the part that the sieve *called* music. How many the true music needs, we did not measure.

*What we think lies behind it:* in our map, one sung note covers many columns in time. Then the voice is not "almost everywhere zero", and the idea loses its second leg. The direction fits: with the larger `λ`, which makes the voice table more expensive, even more voice stayed in the music. We did not test a much smaller `λ` or another map, so this is a likely reason and not a proven one.

## 4. Sieve 2: made to measure

**The idea** is called non-negative matrix factorisation. It also builds the sound from patterns, and one can *choose where the patterns are learned*. Most songs have moments without a voice: the beginning, a breath, a guitar break. There the mix is pure music.

1. Learn 48 patterns of the music in the moments without a voice.
2. Keep them fixed. For the whole song, add 24 free patterns for everything else. That should be the voice.
3. Give each spot on the map to the voice in the ratio `V² / ( V² + A² )`, where `V` and `A` are the parts built by the voice patterns and the music patterns.

(Map: 48 kHz, Hann window of 4096 samples, step 1024. 100 rounds of learning with the Kullback-Leibler measure for each of the two steps.)

**The hard part** would be a detector that finds the moments without a voice in a finished song. Before building it, we asked: is it worth it? In a test song we have the true voice, so we can simply *tell* the sieve where nobody sings. As "nobody sings" we counted every moment where the true voice was at least 30 dB weaker than the music. That is the first help. For the second help we went further and let it learn its 48 patterns from the **true music** of the whole song. It still had to take the mix apart by itself.

**The bar,** fixed before the run, on both sets: the quality of the music at least 1.0 dB better than with our program, and at most 1.0 dB more voice left. 14 whole songs from 12 singers or bands, each of the 12 with the same weight:

| | Voice left, C | Quality, C | Voice left, D | Quality, D |
|---|---:|---:|---:|---:|
| Needed | +1.0 or less | +1.0 or more | +1.0 or less | +1.0 or more |
| Told where nobody sings | +1.4 | +0.2 | **+5.1** | **−1.5** |
| Learned from the true music | +2.4 | +0.6 | **+7.1** | **−2.1** |

(Differences from our program in dB. C: 6 songs from 4 of the singers or bands. D: 8 songs from 8.)

The sieve was not bad everywhere. For 4 of the 12 the quality of the music was better than with our program. But in 10 of the 12 it left more voice, and it passed the bar on neither set.

## 5. Why sieve 2 failed

**What the test shows:** the shortage of good moments was not the main limit. With the true music as a teacher, the sieve still did not pass, and it left even more voice than before. So the limit lies in this form of the sieve: 48 and 24 patterns, one map, this way of sharing.

**What we suspect:** patterns that can build many kinds of music can also build parts of a voice. A better teacher makes them richer, and a richer sieve holds back more of everything. That would explain why the voice left went *up* with the better teacher. We did not test it.

How much of a song was free of voice (from 5.5 % to 40 %) did not tell us where the sieve would do well.

## 6. What we changed

- Both sieves were closed in this form.
- **The detector for moments without a voice was not built.** It could only have guessed what we had already told the sieve exactly.
- Testing with perfect help became a habit. [The Perfect Pitch](07_pitch.md) and [The Fussy Paintbrush](05_paintbrush.md) tell what came of it.

The first test took 4 seconds of solving per mix. The second one ran for 1 hour 38 minutes.

## 7. Use it in your own work

These are our recommendations.

1. **Count the patterns.** If a method promises "low rank", look at the rank it delivers. 124 of 280 is a warning before you listen to anything.
2. **Give the method perfect help first.** If a method needs information that is hard to get, take it from the truth in a test. If it fails even then, the search for the information cannot help this method.
3. **Go one step further than the realistic help.** Learning from the true music told us that better lessons alone would not save this sieve.
4. **A failure with help closes one form of a method.** Write down the form: the number of patterns, the map, the way of sharing.
5. **Look at the singers one by one.** Four of twelve did better in one number. An average hides that, in both directions.

## 8. Limits

- Two values of `λ`, one number of patterns, one kind of map for each sieve. Other versions of these methods, and later ones, were not tested. This page does not say that the methods are useless.
- Sieve 1 worked in the middle range only, sieve 2 on the whole sound. The two tests used different songs and different versions of our program. Their numbers must not be compared with each other.
- Sets A and B contain songs made with a music generator, C and D recordings of real singers. All were development songs.

## 9. Where the numbers come from

They come from the journal of Snip and were checked against it. The differences were computed for this page from the values there. The journal and the code are closed, so a reader cannot check them here.

Panel 5 shows, for sieve 1, the two sets of 12 songs with the first `λ`. Panel 6 shows the count for the same setting. The grains are a drawing.

The published ideas: E. J. Candès, X. Li, Y. Ma and J. Wright, "Robust principal component analysis?", 2011; P.-S. Huang, S. D. Chen, P. Smaragdis and M. Hasegawa-Johnson, "Singing-voice separation from monaural recordings using robust principal component analysis", 2012. The solver and the sieves in our tests are our own code, and so are the mistakes.

Pages of the experiments: [Low rank plus sparse](../../snip/stage1-011/README.md), [A learned dictionary of the accompaniment](../../snip/ceiling-001-nmf/README.md).
