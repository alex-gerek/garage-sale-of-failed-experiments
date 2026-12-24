# 7. The Perfect Pitch

![Comic in seven panels: a tuning fork may listen to the clean voice, so it can tell us the note. With its help much of the voice leaves the music, but too much music comes along. A weaker version stays inside the limits in just one case.](07_pitch.svg)

---

# The full explanation

**In short.** Some of the voice stays in the music, and we wanted to get it out with the help of the melody. Before building anything clever, we asked what would happen if somebody told us the note. In a test that is possible, because we can read it from the clean voice. The answer: a lot of voice left the music, and too much music went with it. Even with this reference note, only one of eight cases stayed inside our limits. A good note is worth a lot. For this simple rule it was not enough.

**What you can reuse:** the test with borrowed information, which can save you from building an expensive part, a way to turn a yes-or-no test into a curve, and a table that separates two kinds of errors.

This story comes before [The Fussy Paintbrush](05_paintbrush.md). It shows why we came up with the brush at all.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. As with every splitter we know, a little of the voice stays in the music.

A sung note is a ladder of tones: the note itself and its multiples. If you know the note, you know where the rest of the voice can be. Finding the note in a full song is hard, and we had already worked on it in another project ([The Melody Hunter](06_hunter.md)). So first we wanted to know whether a better note would be worth the work.

## 2. The trick: let it cheat

Our test songs are our own mixes. We have the clean voice and the clean music, so we can read the note from the clean voice, moment by moment. We call it the **reference note**. It is computed too and can be wrong now and then, but it is far better than what a full song gives us. No real song offers that. A test like this shows how far an idea can go under very good conditions. If it fails here, a real version of the same rule has little hope.

1. **Find the note** with a standard method (YIN), once in the clean voice and once in the voice that the program had already split off. The first is the fork in the comic, the second is our own guess.
2. **Mark the ladder:** the places of the harmonics below 8 kHz, in moments with a sung note.
3. **Fill the steps.** On these places we give more of the sound to the voice and take the same amount out of the music. How much more was the question of the tests.

## 3. First answer: all of it

The first version simply gave everything on the ladder to the voice. For this test of 14 whole songs the bar was: the quality of the music (SI-SDR) had to rise by at least 1.0 dB on both sets of songs. With the reference note it changed by −0.90 and +0.01 dB. We also tried to use the ladder the other way round, for cleaning the voice, and both together. No version passed.

Something else was striking. In the version that moved everything, the voice left in the music fell by about 16 dB. That is a lot. So we did not throw the idea away. We looked at what the gain costs.

## 4. Which error costs more: the note or the moment?

A guess can be wrong in two ways: the wrong note, or a note at a moment where the clean voice has no clear sung note. We tested all four combinations. Change of the voice left in the music, compared with doing nothing on the ladder (more negative is better):

| Note | Sung moments | Main set A | Main set B |
|---|---|---:|---:|
| reference | reference | −16.4 dB | −20.9 dB |
| guessed | reference | −14.3 dB | −16.0 dB |
| reference | guessed | −13.8 dB | −14.8 dB |
| guessed | guessed | −12.5 dB | −12.5 dB |

With our own guess for both, the reduction in dB was still 76 % (A) and 60 % (B) as large. That compares decibels, not amounts of voice. Errors about the moment cost a little more than errors about the note. That agrees with the story of the hunter.

But the price was high. With our own guess, 5.6 and 6.6 dB more music came into the voice than in the program's normal output. Even with the reference note it was 2.5 and 5.0 dB.

## 5. Second answer: only a part of it

If everything is too much, maybe a part is right. The next version kept the normal output of the program and added something on the ladder: an estimate of the part of the voice that was still missing there. We added it at one eighth, a quarter, half or full strength. The limits were fixed before the run and had to hold on both main sets of 35 excerpts each:

- voice left in the music: at least 1.0 dB less,
- music pulled into the voice: at most 0.30 dB more,
- quality of the music: at most 0.10 dB worse.

| Strength | Voice left, A | Music pulled in, A | Voice left, B | Music pulled in, B |
|---|---:|---:|---:|---:|
| **Reference note** | | | | |
| one eighth | −1.01 dB | **+0.24 dB** | −1.03 dB | +0.80 dB |
| a quarter | −2.18 dB | +0.46 dB | −2.24 dB | +1.46 dB |
| half | −5.49 dB | +0.86 dB | −5.49 dB | +2.54 dB |
| full | −15.67 dB | +1.50 dB | −25.66 dB | +4.08 dB |
| **Our own guess** | | | | |
| one eighth | −0.83 dB | +0.86 dB | −0.82 dB | +1.12 dB |
| a quarter | −1.80 dB | +1.62 dB | −1.77 dB | +2.06 dB |
| half | −4.58 dB | +2.92 dB | −4.22 dB | +3.57 dB |
| full | −14.41 dB | +4.90 dB | −18.41 dB | +5.74 dB |

- **Only one case met all three limits:** the reference note, one eighth, set A. On set B the same setting pulled in 0.80 dB of music. So no setting passed. A third set passed at the same point, but it is made of the same excerpts as set A and does not count as a second confirmation.
- **With our own guess** the trade was roughly one to one at the small settings: one dB less voice in the music for one dB more music in the voice.
- **The reference note was clearly better,** and it even improved the quality of the music by 0.25 to 0.98 dB up to half strength. It failed because of the music in the voice.

## 6. Why did it not work?

**What is certain:** the rule treats every step of the ladder alike. The note tells it *where* to look. It has no information about *how much* of the sound there belongs to the voice.

**Our reading, not proven by this test:** instruments play the same notes as the singer, or notes that share some of its steps. Whoever takes the step takes both. A later count fits this picture: on the ladder found by our own guess, the voice was the louder part in only 53 to 61 % of the places ([The Fussy Paintbrush](05_paintbrush.md), section 5). But the test itself did not measure where the extra music came from, so we do not claim that this is the only reason.

## 7. What we changed

- Nothing of this went into Snip.
- We did not build a better note finder for it. That would have been the expensive part, and even the reference note did not make this rule pass.
- The question changed from "which note?" to "how much of this step is voice?". The first try to answer it was the fussy brush.

The second and the third test took about 1 hour 40 minutes and 2 hours of computing.

## 8. Use it in your own work

These are our recommendations.

1. **Give your idea the best information you can borrow first.** If it fails even then, you do not have to build the part that would supply the information.
2. **Read a pass in this test with care.** Borrowed information shows what is possible, not what you will get.
3. **If full strength is too much, draw the curve.** Four strengths showed that the trade is bad from the first small step on. One strength would have left room for hope.
4. **Measure both leaks.** With "voice left in the music" alone, this would have looked like a triumph: 26 dB!
5. **Swap reference and guessed parts one at a time,** and look at both together as well. Here the two errors overlapped: together they cost less than the sum. And the rule itself failed even without them.

## 9. Limits

- One way of finding the note, also for the reference, one rule for the ladder, the same strength for a whole song, one loudness ratio of voice to music.
- **This does not show that the note is useless.** It shows that this simple rule is not enough, even with the reference note.
- We had used all the songs in earlier tests. These are development results.

## 10. Where the numbers come from

They come from the journal of Snip and were checked against it, including the later reviews. The journal and the code are closed, so a reader cannot check them here.

Panel 4 shows the second version (section 5) at full strength with the reference note. The first version gave about 16 dB on both of its sets of whole songs. The width of the bars follows the amplitude: 16 dB less is about a sixth, 26 dB less is about a twentieth. Panel 5 shows the columns "music pulled in". The shared steps in panel 6 are a sketch.

Pages of the experiments: [True pitch on top of Snip](../../snip/ceiling-002-harmonic/README.md), [Harmonic fill with an estimated pitch](../../snip/hfmix-001/README.md), [A softer harmonic fill](../../snip/softfill-001/README.md).
