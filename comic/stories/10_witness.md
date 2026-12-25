# 10. The Witness

![Comic in seven panels: a witness covers its ears when the drums are loud and passes every test. On real songs it disagrees wildly with a plain witness. We suspect that the voice hides under the loud hits, where it does not listen.](10_witness.svg)

---

# The full explanation

**In short.** When a program splits a song into parts, a little of the voice can stay in the drums. We wanted to measure how much. Our first method was too weak. An improved one passed every test we had fixed in advance, and our own rule said that we should adopt it. Then we compared the two on real songs, and they disagreed by up to 69 dB. We suspected our own test: it had spread the voice evenly, while real leaks may sit mostly under the loud drum hits, where this method hardly listens. So we refused the method against our own rule and built a harder test with the voice under the hits. There it was wrong by more than 50 dB. The two other methods did not pass either. How the leaks in the real songs are shaped, we still do not know.

**What you can reuse:** a simple method to look for one sound inside another, the way we caught a wrong method that had passed, and the question to ask about every artificial test.

## 1. The problem

[Periodic Table of Sound](https://github.com/alex-gerek/periodic-table-of-sound) is our open project about measuring sound. One of its questions: how clean are the separate parts of a song, the **stems**? If some voice is left in the drum stem, how loud is it?

You can hear strong leaks. A weak one disappears under the drums. But there is a witness: the voice stem of the same song. If the drums contain something that moves exactly like the voice, that something is probably voice.

The idea is borrowed from the search for gravitational waves. There, extra sensors record the disturbances around the detector, and what matches them can be subtracted.

## 2. The plain witness

1. Turn both stems into maps of time and frequency, and divide the range from 100 Hz to 12 kHz into 16 bands of equal width on a logarithmic scale.
2. In each band, find the one factor `g` with which the voice `V` explains the drums `D` best:

   `g = sum( D · V* ) / sum( |V|² )`

   The sums run over the whole time, and `V*` is the complex conjugate.
3. The energy of `g · V`, compared with the energy of the drums, is the estimated leak in dB. −20 dB means: ten times smaller in amplitude than the drums.
4. **How much would come out by chance?** Shift the voice in time against the drums by at least 2 seconds, in a circle, and compute again, 199 times. A shifted voice sounds the same but no longer fits. The median of these values is subtracted before the result is turned into dB. We speak of a find only if at most one in a hundred of the values, the true one counted in, is as high as the true one.

## 3. A test with a known answer

For real stems nobody knows the true leak. So we took the drums of one song and the voice of *another* one. There can be no leak between them. Then we mixed the voice into the drums ourselves, at a known level. Seven songs give 42 such pairs. The voice went in as it was, or through a random pattern of holes.

Fixed before the run: at most 2 false alarms in 42; at least 90 % of the leaks found at −35 dB (−30 dB with holes); the level right to within 1 dB (median) from −40 dB up.

**First try, 60 seconds per song.** Of the leaks at −35 dB, 6 of 42 were found. The method was reliable only from −25 dB. An earlier check with white noise instead of drums had looked much better. But the energy of real drums sits in a few short moments, and that leaves more room for chance.

**Second try, whole songs, two witnesses.** The plain one, unchanged, and one with covered ears. It gives each moment a weight:

`weight = 1 / ( energy of the drums around this moment )`

The energy is taken per band, as a running median over 11 steps of the map (about 0.1 seconds), plus a small floor. Loud hits count for almost nothing, the quiet gaps count for a lot. That is a textbook idea: trust the moments with little disturbance.

| | Needed | Plain | Covered ears |
|---|---:|---:|---:|
| False alarms, of 42 | 2 or fewer | 0 | 0 |
| Found at −35 dB, of 42 | 38 or more | 26 | **39** |
| Found at −30 dB, with holes, of 42 | 38 or more | 40 | **39** |
| Error of the level at −40 dB | 1 dB or less | 1.10 dB | **0.08 dB** |

The witness with covered ears passed everything. The rule we had written before the run said: the first method that passes is added to the project's tools, with a note that it was checked on development songs only, and is then tested on new ones.

## 4. Then came the real songs

In the same run both witnesses had also looked at real drum stems, each with its own voice. These songs were made with a music generator that delivers the parts separately.

| Voice in the drums | Plain | Covered ears |
|---|---:|---:|
| Song 1 | −23.9 dB | −92.5 dB |
| Song 2 | −25.0 dB | −43.2 dB |

For song 1 that is the difference between 16 times and 42,000 times quieter than the drums. They cannot both be right. The first try with 60 seconds had said −21.8 and −21.5 dB, close to the plain witness.

## 5. Why did it pass?

Many programs split a song with a **mask**: for each cell of the map they decide how much of it belongs to the drums. Where the drums are loud, the mask lets nearly everything through, and the voice in that cell comes along. Where the drums are silent, little gets through. So we suspect that the leaked voice sits mostly *under the loud hits*.

Our test had hidden the voice without any regard to the drums, also in the quiet gaps. The witness with covered ears listens in the gaps. In the test there was something to find. In real drums, if our picture is right, there is almost nothing.

The test had asked: "Can you find a voice that is spread evenly?" The answer was a true yes. It was not our question.

**We did not adopt it.** That broke the rule we had fixed before the run, and the journal says so in plain words. Such a rule is there to stop us from talking a bad result into a good one. Here we used our freedom in the other direction, to refuse a result that looked good, and we had a reason that others can check.

## 6. The harder test

Was our explanation right? We built two new kinds of leaks, with the same 42 pairs:

- **Mask:** the voice goes through a soft mask that we computed from the true energy of drums and voice in each cell: `|D|² / ( |D|² + |V|² )`. It imitates a splitter that keeps the drums. It is not the mask of a real one.
- **Loud cells:** the voice stays only where the drums are louder than usual.

We also added a third witness that listens separately to quiet and loud cells, with four factors per band instead of one. To pass, a witness needed for *every* kind of leak: at most 2 false alarms in 42, at least 38 of 42 found at −30 dB, and there a median level right to within 3 dB. On the real stems it also had to agree with the first try of 60 seconds to within 3 dB (median). There were no false alarms. The even leak with holes was tested too and is left out of the table.

| Hidden at −30 dB | Plain: found, level | Covered ears: found, level | Third: found, level |
|---|---:|---:|---:|
| Even | 42, −30.0 dB | 42, −30.1 dB | 24, −30.3 dB |
| Loud cells | 35, −32.3 dB | 20, −86.9 dB | 21, −30.7 dB |
| Mask | 14, −38.0 dB | **13, −84.5 dB** | 8, −33.6 dB |

- **Covered ears:** more than 50 dB wrong as soon as the voice sits under the hits. That fits our suspicion, and nobody who looks only at the first row would see it. On the real stems it was 21.8 dB away from the first try. The two others were within 3 dB.
- **Plain:** better, but 8 dB too low for the mask. One factor for the whole song cannot describe a leak that comes and goes.
- **The third** came closest to the level. But it has more factors to fit, so more can happen by chance, and it missed too many leaks.

No witness passed. Nothing was adopted.

## 7. What is left

- We still cannot say exactly how much voice is in the drums of the two songs. The plain witness found some, at about −24 and −25 dB. *If* the real leaks sit under the loud hits, it reads them too low, and there is more.
- The next step would be a witness that looks at short stretches of time separately, and a test with leaks from a real splitter. Neither was done in these three experiments.

The three runs took 24 minutes, 2 hours and 3¼ hours of computing.

## 8. Use it in your own work

These are our recommendations.

1. **Ask of every artificial test: where did I put the thing to be found, and would nature put it there?** This question would have saved us a round.
2. **Let an old, simple method run along on real data.** You may not know the truth there. But two methods that differ by 69 dB cannot both be right.
3. **Try to break a method with a test made against its trick.** If it ignores loud moments, hide something in the loud moments.
4. **Test on the real background.** White noise promised us a limit that real drums did not allow.
5. **If you break your own rule, write it down,** with the reason and before the next run. Be much more suspicious when breaking it would give you the result you wanted.
6. **A passed test says: good at this test.** Say which one.

## 9. Limits

- Seven songs, all made with the same kind of generator. All 42 pairs come from them, so the pairs are not independent.
- The mask in the harder test is computed from the true parts. That real splitters leave the voice mostly under the hits is our suspicion. We did not measure it in the real stems.
- The parts of the songs came ready-made from the generator. We do not know how it separates them, so we do not know what kind of leak it leaves.
- The method sees only what matches the voice stem. An echo that the splitter has changed or invented may escape it.
- We knew the result of the second try when we set the −30 dB limit for the third.

## 10. Where the numbers come from

The project is open, so you can check them. The page tells the idea of the method; the exact recipe is `run.py` in the files:

- First try: [page](../../periodic-table/leak-001/README.md), [original record](../../periodic-table/leak-001/record.md) and [files](../../periodic-table/leak-001/files/)
- Covered ears: [page](../../periodic-table/leak-002/README.md), [original record](../../periodic-table/leak-002/record.md) and [files](../../periodic-table/leak-002/files/)
- The harder test: [page](../../periodic-table/leak-003/README.md), [original record](../../periodic-table/leak-003/record.md) and [files](../../periodic-table/leak-003/files/)

The lines in panel 5 are the measured values, drawn in dB and translated into amplitude. In panel 6 the two small charts are sketches, and the numbers on the right are the last row of the table in section 6 for the witness with covered ears: −30 dB is 32 times quieter, −84.5 dB about 17,000 times.
