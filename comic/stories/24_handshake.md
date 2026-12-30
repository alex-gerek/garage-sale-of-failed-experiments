# 24. The Handshake

![Comic in seven panels: kick and bass work against each other. A program cuts the bass in two and moves only the low part until it fits the kick. The two fit, but nobody checks the whole. In the whole sum, the low end got weaker in 23 of 30 test pieces.](24_handshake.svg)

---

# The full explanation

**In short.** Kick drum and bass share the lowest tones. If one pushes while the other pulls, they weaken each other. Our program cut off the lowest part of the bass and moved only this part, by a few thousandths of a second, until it fitted the kick. For the kick and the low part, this worked: stronger or about the same in all 30 test pieces. In the whole sum, the low end became weaker in 23 of 30. The loss came from moving the low part and leaving the high part behind: when we move the whole bass by the same step, no piece loses 0.1 dB or more. One way in which this does harm is the seam. Where the two parts of the bass meet, both contain the same tones, and after the move these work against each other.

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

| 30 test pieces, strength below 100 hertz | On average | Stronger | About the same | Weaker |
|---|---:|---:|---:|---:|
| Kick and low part of the bass only | +0.22 dB | 18 | 12 | 0 |
| **The whole sum** | **−0.45 dB** | **1** | **6** | **23** |
| Control: the whole bass moved by the same step | +0.20 dB | 18 | 12 | 0 |

("About the same" means a change of less than 0.1 dB. The worst piece lost 1.17 dB.)

The second and the third row agree with the original report of November. The first row is new, computed for this page. So the step was well chosen for the two parts that the program had compared. It never measured the whole.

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

**Is this really the reason for the loss?** A hole in a curve is not yet a proof. The original report had also suspected something else for the worst piece: turning the low part upside down could spoil the long tail of the bass note after the kick. So we made the control in the third row. The step is the same, upside down where the program had chosen that, but now the high part moves too. Nothing is torn apart, and not one of the 30 pieces loses 0.1 dB or more. The worst piece, −1.17 dB before, is at +0.12 dB. So in these pieces, with these steps, the loss came from leaving the high part behind.

The hole at the seam is one way in which this does harm. There is a second one: the high part also meets the kick, and their sum changes as well when the rest of the bass moves. How much of the loss belongs to which, we did not measure.

## 5. Why did nobody notice?

The program looked for the shift at which the kick and the low part resemble each other most. That was its only question. The high part of the bass was not in the comparison. It came back only afterwards, and then nothing was measured any more.

What was missing was a final check: after putting everything together, measure the whole.

## 6. What we decided

- The old method got a guard. It now measures the result at the end. If the low end of the sum is more than 0.1 dB weaker than before, or if the bass has a hole at the seam without a clear gain, it normally returns the bass untouched. (If the check itself breaks down with an error, the old code still goes on without it.)
- We also built an experimental prototype that goes another way: do not cut the bass at all. Move the *whole* bass for a short moment around each kick, at most 3 milliseconds, and only if the whole sum gains at least half a decibel. On the same 30 pieces this gave +0.58 dB on average, and no piece became weaker.
- That is a result for pieces made by a computer. Real music is more difficult, and more low end is not the same as better sound.
- And the simple way, one shift for the whole bass from beginning to end? It did no harm (+0.20 dB on average), but it helped only where it happened to fit. When the melody moves on, a shift that was right for one note can be wrong for the next.

We told this story in a longer form in [an article](https://github.com/alex-gerek/PHARMAKON/blob/master/articles/04_death_in_the_club_sub_phase_cancellation.md) in November 2026.

## 7. Repeat it yourself

[24_handshake_check.py](24_handshake_check.py) makes the 30 pieces again, moves the low part as the old program did, and measures all three rows of the table. The second and the third row agree with the stored results of the original report to 0.003 dB. It needs Python with numpy and scipy, and a copy of this repository for the comparison.

## 8. Use it in your own work

These are our recommendations.

1. **Measure the whole, after the last step.** Not the part that you changed.
2. **Whatever you cut, meets again at a seam.** Sound, pictures, texts, teams. Ask what both sides share there.
3. **Before you change one part, test the cut alone.** Put the parts together unchanged. You must get the original back. We had that. It is necessary, and it is not enough.
4. **Then test the seam with the largest change that is allowed.** Our 6 milliseconds were more than half a wave at 100 hertz. A look at one curve would have shown the hole.
5. **Test the reason, too.** Take away only the suspected cause and keep everything else. Our control needed one more line.
6. **Give every improvement the right to do nothing.** If the whole did not get better, return the original.
7. **Ask what your program compares.** It can become good at that and still harm the rest.

## 9. Limits

- 30 pieces made by a computer, with one kind of kick and one long note each. That the high part left behind is the reason was shown only for these. Most of the 54 tests in the original report are of this kind. None is a real recording.
- We measured strength below 100 hertz. We did not measure whether somebody hears the difference or likes it.
- The prototype was allowed to move by 3 milliseconds, the old one by 6. It could also do nothing. The old version in this comparison, still without its guard, could not. The comparison shows which program is safer, not which single idea made it so.
- The hole of 13.7 dB belongs to our cut at 100 hertz and to this shift. With another cut the curve is different.

## 10. Where the numbers come from

The project is open, so you can check them:

- [Page of the experiment](../../pharmakon/legacy-sub-sync/README.md), [original record](../../pharmakon/legacy-sub-sync/record.md) and [files](../../pharmakon/legacy-sub-sync/files/) with all measurements
- All rows of the table and the counts in panel 5: [24_handshake_check.py](24_handshake_check.py)

The numbers in panel 5 are measured. The curve in panel 6 is calculated from the formula above. The waves in panel 1 are drawings.
