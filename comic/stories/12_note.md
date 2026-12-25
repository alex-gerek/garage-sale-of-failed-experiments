# 12. Fault or C7?

![Comic in seven panels: a meter hunts for a metallic ring in finished songs. Its worst find, 2,094 hertz, lies one hertz from a high C. A new meter that watches shape and time no longer raises a false alarm on clean test songs.](12_note.svg)

---

# The full explanation

**In short.** We wanted to find a certain fault in finished songs: a narrow range of pitch that rings and gives everything a metallic colour. Our first meter averaged a minute of sound and took the sharpest peak. In several songs its strongest find lay almost exactly on a musical note. Was it the note? In those songs nobody can say for certain. In a test with a known answer the same kind of meter raised a false alarm in every clean song and missed nearly all real faults. Worse: our program already used it and turned down notes. A second meter looks at the shape and at the course over time. It passed this test much better, and it still misses some faults.

**What you can reuse:** a test that tells a meter for faults from a meter for notes, the difference between a line and a hump, and a one-minute check with a table of notes.

## 1. The problem

[PHARMAKON](https://github.com/alex-gerek/PHARMAKON) is our open mastering program: it cares for the final sound of a song. Some songs, among them songs made with a music generator, have a **resonance**: a narrow range that is always a little too loud, as if somebody were singing through a pipe. If you know the pitch of the resonance, you can turn down just this range.

So we needed a meter that finds the pitch by itself.

## 2. The first meter

1. Mix left and right together and compute the **average spectrum** of 60 seconds: how loud is each pitch on average? (Welch's method, 8192 samples per piece.)
2. Compute a smooth line for comparison: the running median over about a third of an octave.
3. Subtract it. What sticks out between 2,000 and 8,000 hertz is a peak. The highest one is the "worst resonance".

We wrote down a draft target at once: no peak more than 3 dB above its surroundings.

## 3. What it found

Six songs, 60 seconds each:

| Song | Strongest peak | Height | Nearest note | Distance from the note |
|---|---:|---:|---|---:|
| 1 | 2,094 Hz | 8.7 dB | C7 | 1 cent |
| 2 | 2,118 Hz | 6.9 dB | C7 | 21 cents |
| 3 | 2,792 Hz | 7.1 dB | F7 | 1 cent |
| 4 | 2,088 Hz | 6.7 dB | C7 | 4 cents |
| 5 | 2,094 Hz | 8.3 dB | C7 | 1 cent |
| 6 | 7,718 Hz | 3.7 dB | B8 | 41 cents |

(100 cents are a semitone, the distance from one piano key to the next. The meter itself works in steps of about 12 cents.)

All six were above the target, so all six songs would have been "faulty". But four of the six peaks lie right on a note. A fault does not know the piano. When it hits a note so closely again and again, the note itself is a suspect.

It is no more than a suspicion. If peaks were spread evenly between the notes, about one in ten would fall within 5 cents of a note. Six peaks cannot test this, and songs 1 and 5 are two versions of the same song. Above all, these songs have no known answer.

## 4. The test: songs with a known answer

So we built songs where we know it:

- **Clean:** 12 short pieces made by the computer, with chords, a melody that climbs to high notes, bass, hi-hats and a little noise. There is no resonance in them. *Every* find is a false alarm.
- **With a fault:** the same pieces with a resonance that we put in with a filter: pitch between 2,500 and 8,000 hertz, 3 to 9 dB strong, in three widths.
- **Real songs with an added fault:** five recordings, with the same kind of filter. We know only the fault that we added, not those that a recording may have had before. A hit counts only if the meter did not report this place before.

A hit means: found to within 3 % of the true pitch. The old meter in this table is its sister in the program itself. It follows the same plan, between 3,200 and 7,800 hertz.

| | Old meter | New meter |
|---|---:|---:|
| False alarms in clean songs | **12 of 12** | **0 of 12** |
| Added to clean songs and found, 3 dB | 0 of 36 | 16 of 36 |
| Added to clean songs, 4 dB | 2 of 36 | 28 of 36 |
| Added to clean songs, 6 dB | 4 of 36 | 32 of 36 |
| Added to clean songs, 9 dB | 3 of 36 | 35 of 36 |
| Added to real songs, 3 dB | 0 of 30 | 10 of 30 |
| Added to real songs, 4 dB | 1 of 30 | 14 of 30 |
| Added to real songs, 6 dB | 0 of 30 | 22 of 30 |
| Added to real songs, 9 dB | 1 of 30 | 24 of 30 |

The old meter names only one place per song. If a note is the sharpest peak, the fault has lost. A small part of the faults also lay outside its range (below 3,200 or above 7,800 hertz), but that cannot explain almost nothing found.

**This was not only a question of measuring.** The program used this finding to turn the sound down. In six clean test songs it cut a note by 8.2 to 10.3 dB each time. And of an added fault of 6 dB, about 6 dB remained.

## 5. Why did it not work?

**A note is a line, a resonance is a hump.** A single tone of a held note takes up almost no width in the spectrum. A resonance is a property of the *path*: it lifts everything that passes through its range, notes, cymbals and breath alike. So it is wider, and it is there whatever is being played.

The average over a minute throws this knowledge away. It does not say whether a peak was there all the time or came with the chorus. And the rule "take the sharpest peak" even *prefers* the note, because a line is sharper than a hump.

## 6. The second meter

1. Cut the song into pieces of 2 seconds, one every second.
2. **Remove the lines** in each piece, with a running median about 200 hertz wide. Thin things vanish, wide things stay.
3. Compare what is left with a much smoother line: its running median over one octave. The difference is the height of a hump.
4. Look for humps that stick out by at least 1.5 dB and are at least a twenty-fourth of an octave wide, between 2,000 and 9,000 hertz.
5. Report only what is there in at least **60 % of the pieces** and, in the median, at least 2 dB high.

On the six songs from section 3 it agreed with the first meter in **none**. In two songs it found nothing. In four it found a lasting hump, at about 2,050 or 2,430 hertz.

**A twist:** songs 1 and 5 are among these four. Their hump lies at 2,047 hertz, close beside the high C, which is at 2,093. So perhaps there was a fault in the neighbourhood, and the first meter pointed at the note next door. We do not know whether these humps are faults or belong to the sound of the instruments. For real songs we have no true answer.

The second meter went into the program. In the version linked below it is switched on in one sound profile and off in the other.

## 7. What it still cannot do

- **Wide humps:** of the widest faults that we added to real songs, it found only about 40 % even at 9 dB. The line for comparison swallows a part of them.
- **Weak ones:** of the faults of 3 dB added to real songs, it found one in three.
- **Faults in only one part of the song:** less than 60 % of the time means not reported.

## 8. Use it in your own work

These are our recommendations.

1. **Compare every "fault" with a table of notes.** `note = 69 + 12 · log2( f / 440 )`. If the result is close to a whole number again and again, be suspicious.
2. **Test a fault finder on things without a fault first.** Twelve small pieces were enough to unmask ours.
3. **Put in a fault of known size** and count the hits. Without this number, "it finds something" sounds like success.
4. **Ask what an average throws away.** If the difference between good and bad lies in time, do not average over time.
5. **"The strongest" is a dangerous choice.** Something always comes first, also in a healthy song. A meter must be able to say "nothing here".
6. **Do not connect a meter to a pair of scissors before you have tested it.** Ours was already cutting.

## 9. Limits

- Six songs in the first run, two of them versions of the same song, and five real songs in the test. The clean pieces are simple computer music.
- The faults we put in come from the same simple filter each time. Real ones may look different.
- The new meter was built with this problem in mind, and we made the test ourselves. An independent test is still missing.
- We did not prove that the peaks in the six songs are notes. Their pitch makes it plausible for four of them, and the clean songs show that this kind of meter does fall for notes. To be certain, one would have to look into the scores or the separate parts of the songs.

## 10. Where the numbers come from

PHARMAKON is open, so you can check them:

- [Page](../../pharmakon/resonance-v1/README.md) and [original record](../../pharmakon/resonance-v1/record.md) of the first meter
- In the project itself, fixed at the version we used: [the notes](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/docs/DEV_NOTE_MATH_AUDIT_FIXES.md) (sections 12, 14 and 15), [the first meter](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/bench/metrics.py), [the test](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/bench/validate_resonance.py) and [its results](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/bench/results/resonance_validation.json), [the first run on six songs](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/bench/results/20261109_075708/report.md) and [the run with both meters](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/bench/results/20261109_092922/report.md)

The distances in cents were computed for this page. The record names a second note, G#6 at 1,661 hertz. It lies below the range of this meter and is not in the stored table, so we left it out.

The table in panel 6 is measured. The curves in panels 2 and 5 are sketches.
