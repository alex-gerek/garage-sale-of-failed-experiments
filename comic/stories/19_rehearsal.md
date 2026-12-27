# 19. The Quiet Rehearsal

![Comic in seven panels: where nobody sings, every sound in the voice track is a mistake. We hoped to learn from these places what goes wrong when somebody sings. It worked for some mixes and not for others.](19_rehearsal.svg)

---

# The full explanation

**In short.** In most songs there are stretches where nobody sings. Everything that our program puts into the voice track there is a mistake, and one can see it without knowing the true voice. We hoped to read the mistakes of the whole song from these quiet places. In one set of mixes the pattern fitted well enough, 0.74 where we needed 0.70. In the second set it fell short. We had asked for both.

**What you can reuse:** a free look at the mistakes of any splitter, a simple test of whether such a look can be trusted, and a reason to be careful with every calibration in silence.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door.

A splitter makes two kinds of mistakes: some voice stays in the music, and some music slips into the voice. This story is about the second kind. If you knew how much slips in at each pitch, you could correct it. But for a new song you do not know it. You would need the true voice, and then you would not need a splitter.

## 2. The idea

It came from listening. Many songs do not begin with the voice. There is an intro, there are breaks and an ending. In these places the true voice is known: it is silence. Whatever the splitter puts into the voice track there is a mistake, all of it.

So the song itself would hold a small rehearsal without the singer:

1. Find the places where nobody sings.
2. Measure there how much of the music slips into the voice track, separately for each narrow band of pitch. This gives a **profile**: for example, much in the low bands, little in the high ones.
3. Use this profile to correct the places where somebody sings.

Step 3 only makes sense if the profile is the same in both kinds of places. That can be tested, and we tested it before building anything.

## 3. The test

We used whole songs with known parts, so we knew the true voice and the true music everywhere. There were two sets: 6 mixes with 4 singers and 8 mixes with 8 other singers.

For each mix we computed the profile twice, once from the places without a voice and once from the places with one. Then we compared the *order* of the bands: is the band with the most mistakes in one profile also the worst in the other? This is the rank correlation. 1 means the same order, 0 means no connection.

Written down before the run: the middle value must reach at least **0.70 in both sets**. Otherwise the idea is closed.

## 4. What happened

| | Set 1 | Set 2 |
|---|---|---|
| Middle value, needed: 0.70 | 0.74 | below |
| Result | **passed** | **failed** |

One set passed and the other did not, so the idea was closed.

And the middle value hides something. Even in the first set, the single mixes lay far apart: for some the two patterns were almost the same, for others there was hardly a connection. A correction that is right for one song and wrong for the next is not a correction. For a new song, you would not know which kind it is.

## 5. Why did it not work?

We do not know. In the same run we saw two things that fit:

- **The pattern of the mistakes was a different one while somebody sang,** and more music slipped in than in the empty places.
- **The music that slipped in overlapped with the notes of the singer.**

In the empty places there is no singer. So a rehearsal cannot show mistakes that have to do with the singing. But that two sounds lie on the same notes does not prove that this *causes* the mistake, and the test was not made to find the cause. It only shows that a quiet passage did not reliably predict a sung one.

## 6. What we changed

- The profile of the quiet places is not used for correction. Nothing was built.
- Not closed: other uses of the quiet places. There a mistake can be seen for certain, and that remains valuable, for example to notice that something is going wrong at all.

## 7. The same trap elsewhere

This is not only about music. You measure the error of a device while nothing happens, and subtract it when something happens. It is a good method if the error does not depend on what happens. That has to be tested first.

## 8. Use it in your own work

These are our recommendations.

1. **Use the empty places to look.** Solo the voice track in the intro of a song: everything you hear is a mistake. It is the quickest check of any splitter, and it needs no reference.
2. **Do not conclude from there to the rest.** A clean intro does not promise a clean verse.
3. **Test the calibration before you build it.** Compute the pattern both ways on material where you know the truth, and compare.
4. **Ask for success on two sets.** With the first one alone we would have built it.
5. **Look at the single songs behind a middle value.** Ours looked like "mostly right" and was a mixture of very right and quite wrong.
6. **Check that the empty places are empty.** Recordings of a single voice may hold room noise, applause or a second singer in the pauses.

## 9. Limits

- 14 mixes in two sets, four singers in the first and eight in the second. In the first set, two singers appear twice.
- "Nobody sings" was decided with the help of the true voice. In real life one would have to find these places first, and that makes it harder still.
- We compared the order of the bands. A profile could have the right order and the wrong size. The test would not have noticed.
- In some of the recordings the pauses of the voice track were not silent. In one of them, most of the audible pauses contained pitched sound.
- One version of one splitter. Another one may make other mistakes.

## 10. Where the numbers come from

They come from the journal of Snip and the results of the run, and were checked against them. The journal and the code are closed, so a reader cannot check them here.

All pictures of profiles and mixes are sketches. We give the outcome and not the single values, because Snip is closed.

Page of the experiment: [Calibrate on stretches without a voice](../../snip/voice-free-001/README.md).
