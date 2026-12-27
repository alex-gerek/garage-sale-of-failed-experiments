# 18. The Fair Start

![Comic in seven panels: a tape machine growls at some songs much more than at others. All songs are made equally loud first, for a fair start, and the songs end up further apart than before. A guitar with high peaks is the reason. Equal peaks work.](18_start.svg)

---

# The full explanation

**In short.** One step of our program imitates an old tape machine. How much distortion it added depended on the level at which a song came in, so some songs got far more of it than others. Our idea of fairness: bring all songs to the same loudness first. The gap between the least and the most distorted song grew from 7.8 to about 11 dB. A tape does not react to loudness. It reacts to peaks. When we made the peaks equal instead, the gap fell to 1.4 dB.

**What you can reuse:** a way to measure the distortion that a program adds to real music, a simple and sturdy peak measure, and a warning about "equal treatment".

## 1. The problem

[PHARMAKON](https://github.com/alex-gerek/PHARMAKON) is our open project that cares for the final sound of a song. One of its steps imitates **tape saturation**. If a tape is driven hard, it can no longer follow the wave, and flattens its tops. This adds new tones. A little of it sounds warm, a lot sounds dirty.

Like a real tape, this step reacts to the level of what comes in. Nobody had set a proper level. So the *source* decided how much dirt it got, and not the person at the controls.

## 2. How to measure the dirt

With a pure test tone distortion is easy to measure. With music it is harder: what is new, and what was there before? We used a trick:

1. Send the song through the tape step and keep the result.
2. Send it through again, but extremely quietly, and turn the result up afterwards. At very low level the tape does nothing wrong. This is how the song would sound with the tone of the tape and without its dirt.
3. The **difference** between the two is the dirt. We give its level in dB below the clean version.

−30 dB is about 3 % and −38 dB about 1.3 %. The more negative, the cleaner.

For eight songs, we found −37.8 to −30.0 dB. The dirtiest was a quiet piece with an acoustic guitar, exactly the kind of music in which one hears dirt best. And there was a rule of thumb: 6 dB more at the input gave about 10 dB more dirt.

## 3. The fair start

The conclusion seemed obvious. If the level decides, give every song the same level: measure its **loudness**, turn it to a fixed value before the tape, and turn it back afterwards.

Loudness (in LUFS) is the usual measure for "how loud does it sound". It is an average over the song.

| Loudness before the tape | Dirt, middle value | Cleanest and dirtiest song | Gap |
|---|---:|---|---:|
| As it came | −35.5 dB | −37.8 and −30.0 | **7.8 dB** |
| −14 LUFS | −34.1 dB | −36.5 and −25.3 | 11.2 dB |
| −18 LUFS | −41.1 dB | −43.3 and −31.9 | **11.4 dB** |
| −20 LUFS | −44.4 dB | −46.4 and −35.3 | 11.1 dB |
| −23 LUFS | −49.0 dB | −50.8 and −40.5 | 10.3 dB |

A lower level makes everything cleaner. That was no surprise. But we wanted the songs to be *alike*, and they were less alike than before, at every level we tried.

## 4. Why did it happen?

**A tape does not know averages.** It bends each moment of the wave, and only the high moments get bent much. Two songs can be equally loud and have very different peaks. A dense electronic piece is like a hedge, almost flat on top. An acoustic guitar is like a meadow with a few tall trees: each plucked note is a short, high peak.

Our guitar piece had the lowest loudness of the eight and by far the highest peaks for its loudness. "Equally loud" therefore meant: turn it up, or at least turn it down less than the others. Its tall trees went straight into the ceiling.

**One song made the whole difference.** For this page we looked at the stored table again, without the guitar piece. At −18 LUFS, the gap among the other seven became *smaller*, from 5.7 to 3.2 dB. The guitar piece caused the wider gap of this set. This is a statement about these eight songs at this level. It does not say for which songs equal loudness works and for which it does not.

## 5. The repair

If peaks do the damage, make the peaks equal. The very highest sample is a bad guide, because a single click can set it. So we took the value that 99.9 % of all samples stay below. Then the same procedure: turn to a fixed value before the tape, turn back afterwards.

| Peak before the tape | Dirt, middle value | Cleanest and dirtiest song | Gap |
|---|---:|---|---:|
| As it came | −35.5 dB | −37.8 and −30.0 | 7.8 dB |
| −3 dB | −28.8 dB | −29.0 and −27.7 | 1.3 dB |
| −6 dB | −34.0 dB | −34.2 and −32.7 | 1.5 dB |
| −9 dB | −39.2 dB | −39.5 and −37.9 | 1.6 dB |
| **−12 dB** | −44.2 dB | −44.5 and −43.1 | **1.4 dB** |

Two effects should be kept apart. That all songs get about the *same* amount comes from the equal peaks. You see it in every row. That it is *little* dirt comes from the low value we chose. At −3 dB the songs are just as equal, and all of them are dirty.

With −12 dB, the dirtiest of the eight was cleaner than the cleanest had been before.

## 6. What we changed

- Equal loudness was rejected as a standard. It is still in the program as an option.
- Equal peaks were adopted. How much tape one wants is now decided by the control for it, and no longer by the source.

## 7. What it does not say

The test measures how much is added, not how it sounds. Some people want a lot of tape. Nobody compared the versions by ear for this page.

## 8. Use it in your own work

These are our recommendations.

1. **Ask what the next step reacts to, and make that equal.** For anything that clips, bends or limits, it is the peaks. For how loud it sounds to a listener, it is loudness.
2. **Use a sturdy peak.** The 99.9 % value ignores single clicks. Check that it fits your material.
3. **Measure dirt in real music by subtraction:** the normal result minus the very quiet run, turned up again. It works for any step that does nothing wrong at low level. If the step has a memory for loudness, like a compressor, it does not.
4. **Look at the gap and not only at the middle.** At −18 LUFS the middle had improved by more than 5 dB. The table looked like a success.
5. **Look for the one that is different.** Take it out and compute again. Then you know if one song makes the result or all of them.
6. **Keep amount and evenness apart.** Turning everything down makes every table look better.

## 9. Limits

- Eight songs, and one of them decides the main result. With other songs the gap would be another one. That a peaky song suffers follows from how the tape step works. By how much, depends on the song.
- One tape model, with fixed settings. Other models react differently.
- The songs were measured at this one step and not after everything that follows.

## 10. Where the numbers come from

PHARMAKON is open, so you can check them:

- [Page](../../pharmakon/tape-loudness-reference/README.md) and [original record](../../pharmakon/tape-loudness-reference/record.md)
- In the project itself, fixed at the version we used: [the notes](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/docs/DEV_NOTE_MATH_AUDIT_FIXES.md) (section 18), [the table for loudness](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/bench/results/tape_ref_sweep.json), [the table for peaks](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/bench/results/tape_ref_peak_sweep.json) and [the test](https://github.com/alex-gerek/PHARMAKON/blob/d3c2c09/tests/test_tape_calibration.py)

The gaps at the single loudness levels and the numbers without the guitar piece were computed for this page from these tables.

The dots in panel 5 are measured. They show −18 LUFS and −12 dB. The waves in panel 6 are sketches.
