# 5. The Fussy Paintbrush

![Comic in seven panels: a sung note is a ladder of tones. A plain brush paints every step, a fussy brush paints only the steps that stand out. With the same amount of paint the fussy brush leaves more voice in the music in every excerpt. Its strictest choice meets instruments more often, and every skipped step keeps its voice.](05_paintbrush.svg)

---

# The full explanation

**In short.** Our program leaves a little of the voice in the music. We tried to move the rest over by using the melody: a sung note consists of tones at known places. One version treated all these places alike. The other chose only the places where a tone stood out clearly. With the same planned amount of added sound, the choosing version left 4.7 to 6.7 dB more voice in the music, in every one of the 70 main excerpts. The clearest tones were often not the voice, and the places it skipped kept theirs.

**What you can reuse:** a fair way to test any selector (against a version that does not choose but spends the same amount), a simple count that shows what a selector really selects, and a warning about trial runs.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. For this story it is enough to know that some voice stays in the music, as with every splitter we know.

A sung note is not one tone. If the note is 200 Hz, there are also tones near 400, 600, 800 Hz and so on. These are its harmonics, the steps of the ladder in the comic. So whoever knows the note knows where to look for the missing voice.

There is a catch. Instruments play the same notes. Their steps lie on the same places. An earlier attempt had shown that moving everything on the ladder brings a lot of music along with the voice. Hence the new idea: do not take every step. Take only the ones that look like voice.

## 2. How it worked

1. **Find the note.** We estimated the pitch from the voice that the program had already found. The true voice was never used for this.
2. **Mark the ladder.** For every short moment with a sung note, we marked the places of its harmonics below 8 kHz.
3. **Measure how much each step stands out.** We took the sound that had stayed in the music and compared the power on a step with the power beside it, up to the neighbouring steps:

   `prominence = 10 · log10( mean power on the step / mean power beside it )`

4. **Choose.** The fussy brush painted only steps with a prominence of at least 3, 6 or 10 dB. In the comic these are "a bit fussy", "fussy" and "very fussy". The three values were fixed before the run.
5. **Paint.** On a painted step, we add to the voice an estimate of the part that is still missing there, and take the same amount out of the music.

The hope was simple. A step that stands out from its surroundings should be a leftover of the voice. Music that fills the whole region evenly should not stand out.

## 3. The test

A selector that paints less will nearly always take less music by mistake. That alone proves nothing. So the opponent was a **plain brush with the same amount of paint**: it painted every step of the ladder, but more weakly, so that both added the same energy to the spectrum in every recording. In the finished sound the amounts differ a little (section 8).

`strength of the plain brush = √( energy the fussy brush adds / energy of painting everything )`

The rule was fixed before the run. The fussy brush is better if it leaves no more voice in the music, takes no more music into the voice, wins at least 0.30 dB in one of the two, and does not lose more than 0.10 dB in the quality of the music (SI-SDR). This had to hold on both main sets at the same grade of fussiness.

The two main sets have 35 excerpts each. Two more sets, with 54 excerpts of whole songs, were there for a check. We had used all of them in earlier tests, so this is a development result and not an independent exam.

## 4. What happened

Fussy brush minus plain brush, same planned amount of paint:

| | Needed | A bit fussy | Fussy | Very fussy |
|---|---:|---:|---:|---:|
| Voice left in the music, set A | 0 or less | **+6.20 dB** | **+6.70 dB** | **+5.29 dB** |
| Voice left in the music, set B | 0 or less | **+6.03 dB** | **+5.58 dB** | **+4.69 dB** |
| Music taken into the voice, set A | 0 or less | −0.43 dB | −0.59 dB | −0.77 dB |
| Music taken into the voice, set B | 0 or less | −0.19 dB | −0.41 dB | −0.79 dB |
| Quality of the music, set A | −0.10 dB or more | −0.14 dB | −0.21 dB | −0.31 dB |
| Quality of the music, set B | −0.10 dB or more | −0.62 dB | −0.77 dB | −0.89 dB |

- More voice stayed in **35 of 35 excerpts of both sets**, at every grade.
- The fussy brush did take a little less music by mistake. That was far too little to make up for it.
- The two other sets pointed the same way.
- **Neither brush was good enough for our program.** Both took too much music along.

## 5. Why did it not work?

**What we counted.** The test songs are our own mixes, so the true voice and the true music are known. After the choice was made, we looked at the painted spots and asked in how many of them the voice was really the louder part:

| Set | Every spot | A bit fussy | Fussy | Very fussy |
|---|---:|---:|---:|---:|
| Main set A | 61 % | 63 % | 59 % | 50 % |
| Main set B | 53 % | 52 % | 49 % | 41 % |
| Check set 1 | 54 % | 51 % | 46 % | 37 % |
| Check set 2 | 61 % | 63 % | 59 % | 50 % |

A brush that chose well would raise this share. Ours lowered it: from the first grade to the last, the share falls on all four sets. The steps that stood out most belonged to an instrument more often, not less.

**What follows from the construction.** On a step that is not painted, nothing changes. All the voice that had stayed there is still there. The plain brush touches every step, if only in part. This counts against any selector that leaves many steps out, even at the first grade, where the shares in the table are nearly the same as for every spot.

**What we do not know:** how much of the loss comes from choosing the wrong steps and how much from skipping steps. The run does not separate the two.

**Our guess, not tested:** instruments often hold a note more steadily than a singer. A steady tone makes a sharper peak and so stands out more.

## 6. What we changed

- This way of filling in the missing voice was closed in the form we had tested.
- Nothing from it went into Snip.

The test took 1 hour and 55 minutes of computing.

## 7. Use it in your own work

These are our recommendations.

1. **Test a selector against a version that does not choose but spends the same.** Otherwise you may only measure that less was done.
2. **Count what it selects.** If you have songs with known parts, ask how often the chosen spots are the right ones, and compare with no choice at all. This count needs only a few more lines of code.
3. **Do the count on more than one song.** In our trial run, one excerpt from set B showed the share rising from 53 to between 58 and 64 %. On the whole set it fell. One song would have told us the opposite.
4. **Do not take "clear" for "mine".** A strong peak says that something is there. It does not say whose it is.
5. **Match the amount in every recording,** not only on average. Otherwise loud songs decide the comparison.

## 8. Limits

- One sign for choosing (how much a step stands out), three grades, one way of finding the pitch, one loudness ratio of voice to music. **This does not show that choosing cannot work.**
- The fussy brush always painted with full strength. A weaker fussy brush was not tested.
- The amounts were matched before the sound was put together again. In the finished sound they differed by between 6 % less and 17 % more.
- Nobody listened to the results as part of the test. These are measurements.

## 9. Where the numbers come from

They come from the journal of Snip and were checked against it, including the later review. The journal and the code are closed, so a reader cannot check them here.

The bars in panel 5 and the lines in panel 6 are the real values of the tables above. Two of the four lines lie on top of each other. The ladders in panels 2 and 3 are drawings.

Page of the experiment: [Fill only the prominent harmonics](../../snip/cellfill-001/README.md).
