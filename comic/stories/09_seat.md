# 9. The Middle Seat

![Comic in seven panels: a rule says that whoever sits in the middle is the singer. Almost no voice is left in the music, but part of the music has gone with it. Bass and drums stand for instruments that may sit in the middle too.](09_seat.svg)

---

# The full explanation

**In short.** In many songs the singer is mixed into the middle, equally loud in the left and the right ear. So we tried the simplest rule we could think of: what is in the middle is the voice. In our easiest test it removed almost all of the voice. It also removed a good part of the music, and the result was nowhere near what we needed. On songs with voices that are wide in stereo, the music came out worse than if we had done nothing. When we added the rule to another clue, it made that clue worse.

**What you can reuse:** a simple formula for "how much of this sound is in the middle", a reason to build the hard test together with the easy one, and a warning about multiplying two clues.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. This test is one of the first we made for it. It used no network at all, only a formula.

A stereo recording has two channels, left and right. A sound that is equally loud in both, at the same time, seems to come from the middle. Voices are often placed there. The idea of using this is much older than we are.

## 2. How it worked

1. **Cut the sound into cells.** A short-time Fourier transform (Hann window, 2048 samples, step 512) turns each channel into a map of time and frequency: `L` and `R`.
2. **Form the middle and the side:** `M = (L + R) / 2` and `S = (L − R) / 2`. What is the same in both channels is in `M`. What differs is in `S`.
3. **Compute the share of the middle** for each cell:

   `share = max( |M|² − |S|², 0 ) / ( |M|² + |S|² )`

   Why the subtraction? A wide sound, such as an echo that differs from ear to ear, puts about the same energy into both. The difference removes it. A sound exactly in the middle gets 1, a sound on one side only gets 0.
4. **Give this share of the cell to the voice** and the rest to the music. Below 80 Hz everything stays in the music.

Nothing was tuned on songs. All settings were fixed before the run. A check with artificial noise, where we knew the true middle, gave its loudness to within 0.5 dB.

## 3. The test

We built mixes from separate parts, so we knew the true voice and the true music. In all of them, voice and music were equally loud. The music came from 18 songs made with a music generator, 12 for development and 6 for a later check.

- **Set A:** one live recorded voice over this music. The voice is exactly the same in both channels. That is the best case for the rule, and we wrote that down before the run.
- **Set B:** the same songs with their own voices. These voices are stereo and can be wide.

Two numbers matter here: the **voice left** in the music (lower is better) and the **quality of the music** as SI-SDR (higher is better). SI-SDR punishes both faults: voice that stays and music that disappears.

What did we need? At least the quality that our older open program, PHARMAKON, had reached on the same mixes.

## 4. What happened

Medians in dB. "Before" is the mix, untouched.

| Songs | Voice left, before | after | Quality of the music, before | after | needed |
|---|---:|---:|---:|---:|---:|
| Set A, 12 songs | −0.6 | **−27.3** | +0.6 | **+1.9** | +4.6 |
| Set A, 6 later songs | −0.5 | −26.4 | +0.5 | +0.2 | +4.1 |
| Set B, 12 songs | −1.7 | −14.0 | +1.9 | +1.3 | +4.2 |
| Set B, 6 later songs | −1.9 | −7.2 | +2.6 | −0.9 | none set |

Look at the first row and only at the voice: 27 dB less! That is about one twentieth of the amplitude. With this number alone we would have celebrated. The quality of the music tells the other half. It rose by little more than 1 dB, and in the other three rows it fell.

## 5. Why did it not work?

**The middle is a place and not a name.** On set A so little voice was left that the poor quality points mainly to the music that the rule took away with it. The test did not separate the two faults inside this number. The formula takes what the two channels have in common, so much of this music must have been common to both.

*Which instruments sat there, we did not measure.* Bass, kick drum and many synthesizers are commonly mixed to the middle. That is why they are on the bench in the comic. They are an example.

**A wide voice does not fit on one seat.** On set B much more of the voice stayed. This is what the formula must do with a stereo voice: the part that differs between the channels counts as "side" and is left in the music. The voices of the two sets differ in other ways too, so we cannot say how much of the gap comes from this alone.

## 6. "Then use it together with something else"

That was our next hope, and we tested it in the same run. We had another clue for the voice, and multiplied the two shares. The change compared with the other clue alone, 18 songs per set, median of the changes song by song:

| | Voice left in the music | Quality of the music |
|---|---:|---:|
| Set A | 0.0 dB | +0.1 dB |
| Set B | **+1.7 dB** (more voice) | **−0.8 dB** |

On set B more voice stayed in **18 of 18** songs.

One part of the reason is plain arithmetic. Both shares lie between 0 and 1, so the product is never larger than either of them. The second clue can only take back something that the first one had given to the voice. Where the voice is wide, the middle rule says "not the singer", and the voice goes back into the music. The arithmetic does not say what happens to the *quality* of the music, because a smaller share for the voice also returns music that had been taken by mistake. On set A the quality even rose by 0.1 dB. That it fell on set B is a measurement. We had fixed in advance how much the pair had to win: at least 1 dB less voice left. It won nothing.

## 7. What we changed

- The rule was closed in this form. It comes back only together with something that can tell a voice in the middle from an instrument in the middle.
- A set with wide voices stayed a required part of the tests. If we had looked only at set A, we would have thought that the rule does no harm to the other clue.

Stereo was tried again later, in another way: as a hint in [the gate story](01_gate.md). There it was rejected twice, first by a gate that nothing could pass and then by the repaired one. This does not settle the question of stereo in general.

## 8. Use it in your own work

These are our recommendations.

1. **Do not celebrate "voice left" alone.** A program that deletes everything leaves no voice either. Always measure what happened to the music.
2. **Ask which test flatters your idea,** write it down before the run, and make the other test a condition too.
3. **Before you use a clue, ask who else fits the description.** "In the middle" fits the singer and half the band.
4. **Multiplying clues means "both must agree".** It can only make the choice smaller. If one of them misses a part of the voice, the pair misses it too.
5. **Test the pair against the better single clue,** not against doing nothing.

## 9. Limits

- One formula for the middle, and one simple way to use it. The share of each cell went straight to the voice. A program that learns how to weigh the stereo picture together with other things is a different test.
- All of the music was made with a generator. Its two channels may have more in common than those of other recordings. We did not test that.
- Set A has one live voice. The 18 songs include several versions of the same song, so they are not 18 independent pieces of evidence.
- The numbers of songs are small, and these were development tests.

## 10. Where the numbers come from

They come from the journal of Snip and the results of the run, and were checked against them. The changes in section 6 were computed for this page from the stored results of each song. The journal and the code are closed, so a reader cannot check them here.

The bars in panel 4 show the first row of the table (amplitude, 27 dB less is about a twentieth). Panel 5 shows the two rows with 12 songs. The benches and their guests are drawings.

Page of the experiment: [Stereo centre as a voice cue](../../snip/stage1-001/README.md).
