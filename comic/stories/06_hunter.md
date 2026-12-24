# 6. The Melody Hunter

![Comic in seven panels: a small hunter with a net tries to follow the melody of the singer through a song. It often catches a synthesizer. In the end its melody is good enough to help, but it also cuts where there is no clear sung note, and those cuts damage the music.](06_hunter.svg)

---

# The full explanation

**In short.** If you know the melody of the singer, you can use it to take the voice out of a song. With the melody read from the clean voice this worked. In a real song we had to find the melody ourselves, and we spent our effort on finding it better. Then we tested the two parts of the method separately. At the right moments, our melody was already good enough to help. The cuts at moments without a clear sung note did great harm.

**What you can reuse:** the working cut, five trackers with their scores, and a simple way to look at the two halves of a method separately before you spend your time on one of them.

## 1. The problem

[PHARMAKON](https://github.com/alex-gerek/PHARMAKON) is our open mastering program. It can also take a song apart into voice, drums, bass and "Other", which is everything else. Some of the voice ends up in Other. We wanted it out.

A sung note is a ladder of tones: the note itself and its multiples. If you know the note at every moment, you can build a comb with teeth on exactly these places and lift the voice out.

## 2. The promise

First we tested the comb alone, on six one-minute excerpts whose separate parts we have. The quality of the voice is measured as SI-SDR, where higher is better:

| How the voice was taken out | Quality of the voice |
|---|---:|
| Our splitter as it was | −8.4 dB |
| Comb, melody read from the **clean voice** | **−3.3 dB** |
| Comb, melody found in the **full song** | −13.0 dB |

With the right melody the comb was 5 dB better than our splitter. With the melody that we found ourselves it was worse than the splitter. In the full song the finder had the right note, within half a semitone, in only 30 % of the sung moments. It followed synthesizers.

So the plan seemed clear: find the melody better.

## 3. The hunters

From here on, the comb was used in a more careful way. It no longer built the voice. It only cut leftovers of the voice out of Other. The trackers were scored on nine excerpts with sung notes. "Right" means within half a semitone.

| Hunter | Right note in sung moments | "Voice!" where there was no sung note |
|---|---:|---:|
| In the full song | 40.2 % | 35.4 % |
| The same with glasses | 39.3 % | 34.6 % |
| The same, on the voice already split off | 48.0 % | 33.6 % |
| **Another method (YIN) on the voice already split off** | **52.3 %** | 40.8 % |
| Only where two hunters agree | 31.4 % | **11.0 %** |

- **How the first one works:** for every possible note it adds up the strength of its harmonics. Then it looks for the best path through time, where jumps cost something.
- **The glasses** gave more weight to sound in the middle of the stereo picture and to clear tones between 1 and 5 kHz, because both are typical for a voice. It did not help. The low harmonics decide the search, and the glasses hardly changed them.
- **YIN** compares the sound with a shifted copy of itself and looks for the shift where both match.

The best hunter found the right note clearly more often. And the finished Other still lost about 2 dB. Even the careful pair, which seldom raised a false alarm, lost 0.9 dB.

## 4. Which half did the harm?

A cut needs two answers: *which note?* and *is there a note at all?* We had a reference for both, made from the clean lead voice. So we used the reference for one or both of them. The change of the quality of Other, average of ten excerpts:

| Note taken from | Cut at the moments where | Change | Worst excerpt |
|---|---|---:|---:|
| reference | the reference has a note | **+0.66 dB** | 0.00 dB |
| reference | both have a note | +0.54 dB | 0.00 dB |
| **hunter** | both have a note | **+0.49 dB** | 0.00 dB |
| hunter | the hunter has a note | **−2.07 dB** | −4.38 dB |
| hunter | the hunter has a note and the reference says there is none | **−2.55 dB** | −4.85 dB |

The swap is not perfectly clean. In the second row, nothing can be cut where the reference has no note, so the false alarms disappear there too. And the reference has a third answer besides "note" and "no note": "not sure". The fourth row also cuts at such moments, the fifth does not.

**Read the third row again.** The hunter had the right note only about half of the time, and that was enough for a gain. No excerpt got worse. The last row shows the opposite: cuts where the reference says "no note" cost 2.55 dB on their own.

## 5. Why did it not work?

- **What the test shows:** cuts at the moments that the reference calls unsung are a major source of the harm. It does not divide the whole loss exactly, because changes in SI-SDR cannot simply be added up. The hunter found a voice in 33 to 63 % of all moments. The reference has a sung note in 0 to 33 %.
- **Our reading:** the two kinds of mistakes do not cost the same. A cut in the right place removes a small leftover. A cut in the wrong place removes a tone that an instrument is playing.
- **Take care with the word "unsung".** The reference is strict. It accepts only clean, certain notes. In 50 to 80 % of the moments the lead voice is doing something, for example a breath, a consonant or an unclear note. A later count looked at the moments where the hunter proposed a cut. The cut lowered the error of Other in 85 % of those that the reference calls sung, and also in 30 % of those it calls unsung. So "no clear sung note" is correct, and "nobody was singing" would be too much. In the excerpt with 0 %, the reference itself was at fault: its lead voice file was silent, and the voice was in another part.

The scores in section 3 had told us half of it. The best hunter had the most right notes and also the most false alarms. We had worked on the first column.

## 6. What we changed

- No tracker went into the program.
- The question changed from "which note?" to "is somebody singing now?". We tried 33 rules and combinations for it. The safe ones removed almost nothing, and the others damaged Other on most excerpts. That is [another item in this garage](../../pharmakon/voicing-detector/README.md).
- On six further excerpts the picture was similar. The hunter alone: −0.12 dB on average, the worst excerpt −2.68 dB. With the moments from the reference: +1.48 dB, and no excerpt got worse.

## 7. Use it in your own work

These are our recommendations.

1. **If a method needs two answers, replace one at a time by the truth.** It took a table of five rows to see that better notes were not what we needed most. Check what your swap really changes: ours was not perfectly clean.
2. **Do it before you improve anything.** We built better trackers first and asked this question afterwards.
3. **Look at false alarms as closely as at hits.** Ask what each of the two mistakes costs in the finished sound.
4. **Test a building block with perfect input first.** Test each version of it, too. Our first comb built the voice, the later one only cut leftovers. These are two different tests.
5. **Better scores in the middle do not promise a better result at the end.** Measure the end.

## 8. Limits

- Small sets: six excerpts in section 2, nine and ten in sections 3 and 4, six more in section 6. The first set and the later ones are not the same, so 30 % and 40 % are not a before and after.
- The tests with the reference are not a product. In a real song nobody has the clean voice.
- The separate parts of the songs came from a music generator. We used them as the truth, and they may have faults of their own.
- Other trackers may do better. We did not test a large trained one.

## 9. Where the numbers come from

PHARMAKON is open, so you can read everything yourself:

- The first comb: [page](../../pharmakon/pitch-contour-on-mix/README.md) and [original record](../../pharmakon/pitch-contour-on-mix/record.md)
- The glasses: [page](../../pharmakon/voice-likeness-weighting/README.md) and [original record](../../pharmakon/voice-likeness-weighting/record.md)
- The better hunters and the two halves: [page](../../pharmakon/tracker-v2/README.md), [original record](../../pharmakon/tracker-v2/record.md) and [code](../../pharmakon/tracker-v2/files/hybrid_diag.py)
- The 33 rules: [page](../../pharmakon/voicing-detector/README.md) and [original record](../../pharmakon/voicing-detector/record.md)

The music itself is not published. The bars in panels 4 and 5 are real values. Panel 6 is a sketch.
