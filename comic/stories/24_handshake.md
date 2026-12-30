# 24. The Handshake

![Comic in seven panels: kick and bass work against each other. A program cuts the bass in two and moves only the low part until it fits the kick. The program is content, because it looks only at its own part. In the whole sum, the bass got weaker in 23 of 30 test pieces.](24_handshake.svg)

---

# The full explanation

**In short.** Kick drum and bass share the lowest tones. If one pushes while the other pulls, they weaken each other. Our program cut off the lowest part of the bass and moved only this part, by a few thousandths of a second, until it fitted the kick. In what the program looked at, this worked: better or about the same in all 30 test pieces. In the whole sum, the low end became weaker in 23 of 30. The program had forgotten the seam. Where the low and the high part of the bass meet, both contain the same tones, and now these worked against each other.

**What you can reuse:** a rule for everything that is cut, changed and put together again, the formula for the hole at the seam, and a small program that repeats our test.

## 1. The problem

A loudspeaker can only do one thing at a time: push or pull. If the kick pushes at the moment when the bass pulls, the two take something away from each other. The volume knob does not help, because it raises both.

An old idea says: move the bass a tiny bit in time, or turn it upside down (push becomes pull), and the two work together. Then nothing has to be louder.

But who moves the whole bass also moves the beginning of every note, the pluck of the string. So the first version of our open project [PHARMAKON](https://github.com/alex-gerek/PHARMAKON) wanted to be careful.

## 2. The clever plan

1. Cut the bass in two at 100 hertz: a low part and a high part.
2. Compare the low part with the low part of the kick. Try all shifts up to 6 milliseconds, also upside down, and take the one that fits best.
3. Move only the low part.
4. Put the two parts of the bass together again.

The plucks are in the high part, and this part stays where it is. It sounded perfect.

The cut itself was clean. If nothing is moved, the two parts give the old bass again, with an error far too small to matter.

## 3. What happened

For the test we made 30 short pieces: always the same kick, and a bass with one long note of three tones. The note and the position of its waves were random. We measured how strong everything below 100 hertz was, before and after.

| 30 test pieces | On average | Stronger | About the same | Weaker |
|---|---:|---:|---:|---:|
| **What the program looked at:** kick and low part | +0.20 dB | 17 | 13 | 0 |
| **The whole sum,** as one hears it | **−0.45 dB** | **1** | **6** | **23** |

("About the same" means a change of less than 0.1 dB. The worst piece lost 1.17 dB.)

The second row is from the original report of November. The first row is new. We computed it for this page, because we wanted to see what the program saw. It saw success.

Half a decibel is not much. But the program had one task, to make the low end stronger, and it did the opposite in most cases.

## 4. The seam

A filter does not cut like a knife. It fades. Near 100 hertz, every tone is in **both** parts: at 100 hertz exactly, half of it in the low part and half in the high part.

`½ + ½ = 1`

Now turn the low part upside down:

`−½ + ½ = 0`

The tone is gone. Nothing else has to go wrong. A shift does the same if it is long enough. A wave of 100 hertz lasts 10 milliseconds. Move one half of it by 5 milliseconds, and hills meet valleys.

In general, with `L` as the share of the low part and `H` as the share of the high part at the frequency `f`, a shift by the time `t` leaves

`| L · e^(−2πi·f·t) + H |`

With our cut, a shift of 4.2 milliseconds makes a hole of 13.7 dB between 85 and 120 hertz. In the test pieces, the bass lost 6.7 dB there on average, and 24 dB in the worst case.

This hits a sensitive place. The second tone of a low bass note lies just there: a note of 50 hertz has it at 100. The kick and the lowest tone had shaken hands. The second tone of the bass was torn in two.

## 5. Why did nobody notice?

The program did check its work. It searched for the best shift, and the best shift was really the best, **for the two things it compared**. The high part of the bass was not in the comparison. It came back only afterwards, and then nobody measured any more.

This is easy to say now. In the code it was one missing line: after putting everything together, measure the whole.

## 6. What we decided

- The old method got a guard. It now measures the whole sum at the end. If the low end is more than 0.1 dB weaker than before, or if there is a hole at the seam without a clear gain, the bass goes back untouched.
- We also tried another way: do not cut the bass at all. Move the *whole* bass for a short moment around each kick, at most 3 milliseconds, and only if the whole sum gains at least half a decibel. On the same 30 pieces this gave +0.58 dB on average, and none became weaker.
- That is a result for pieces made by a computer. Real music is more difficult, and more low end is not the same as better sound.
- And the simple way, one shift for the whole bass from beginning to end? It did no harm (+0.20 dB on average), but it helped only where it happened to fit. When the melody moves on, a shift that was right for one note can be wrong for the next.

We told this story in a longer form in [an article](https://github.com/alex-gerek/PHARMAKON/blob/master/articles/04_death_in_the_club_sub_phase_cancellation.md) in November 2026.

## 7. Repeat it yourself

[24_handshake_check.py](24_handshake_check.py) makes the 30 pieces again, moves the low part as the old program did, and measures both rows of the table. It agrees with the stored results of the original report to 0.001 dB. It needs Python with numpy and scipy, and a copy of this repository for the comparison.

## 8. Use it in your own work

These are our recommendations.

1. **Measure the whole, after the last step.** Not the part that you changed.
2. **Whatever you cut, meets again at a seam.** Sound, pictures, texts, teams. Ask what both sides share there.
3. **Before you change one part, test the cut alone.** Put the parts together unchanged. You must get the original back. We had that. It is necessary, and it is not enough.
4. **Then test the seam with the largest change that is allowed.** Our 6 milliseconds were more than half a wave at 100 hertz. A look at one curve would have shown the hole.
5. **Give every improvement the right to do nothing.** If the whole did not get better, return the original.
6. **Ask what your program compares.** It will become very good at exactly that.

## 9. Limits

- 30 pieces made by a computer, with one kind of kick and one long note each. Most of the 54 tests in the original report are of this kind. None is a real recording.
- We measured strength below 100 hertz. We did not measure whether somebody hears the difference or likes it.
- The better method was allowed to move by 3 milliseconds, the old one by 6. It could also do nothing, and the old one could not. The comparison shows which program is safer, not which single idea made it so.
- The hole of 13.7 dB belongs to our cut at 100 hertz and to this shift. With another cut the curve is different.

## 10. Where the numbers come from

The project is open, so you can check them:

- [Page of the experiment](../../pharmakon/legacy-sub-sync/README.md), [original record](../../pharmakon/legacy-sub-sync/record.md) and [files](../../pharmakon/legacy-sub-sync/files/) with all measurements
- The first row of the table and the counts in panel 5: [24_handshake_check.py](24_handshake_check.py)

The numbers in panel 5 are measured. The curve in panel 6 is calculated from the formula above. The waves in panel 1 are drawings.
