# 1. The Gate Nobody Could Pass

![Comic in seven panels: a quick test rejects three new clues, and then also a clue made from the true mistakes. Of 100 points of error only 6 were left, but the test asked every clue to remove 9.](01_gate.svg)

---

# The full explanation

**In short.** We screened new input features for a voice-removal network with a cheap test. The test rejected all three. Then it also rejected a feature made from the network's true error. The threshold was set on the wrong scale: it could not be reached with the losses we measured. On a corrected scale the control passes, and the three features still fail.

**What you can reuse:** a cheap way to screen features before training, a check that shows whether such a screen can work at all, and two rules for setting its threshold.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. This story needs only one idea.

A program of this kind cuts the sound into small cells: one frequency at one moment. For each cell it estimates a number between 0 and 1, the share of the voice. This table of numbers is called a mask.

Compared with a rough first guess, the network removes most of the error in the mask. It still makes mistakes. The question was whether new input features would help it. Training and testing one set of features was estimated at 6 to 8 hours, so we wanted a cheap answer first.

## 2. The three features

| Feature | What it measures | Why it might help |
|---|---|---|
| Stereo position | How much louder a cell is in one channel, and how alike the two channels are | It may tell sounds apart that share a frequency but not a place |
| Attack and decay | How sharply the energy rises and falls inside a fraction of a second | Plucked and struck notes start sharply, sustained singing usually does not |
| Slow loudness changes | How fast a band swells over about 3 seconds, and whether the other bands swell with it | Voice and accompaniment may sway differently |

## 3. How the quick test worked

The idea: if a feature knows something about the network's mistakes, even a plain lookup table should be able to use it.

1. Take the network's error in every cell: true voice share minus predicted share.
2. Sort the cells into bins by the predicted share and by the new features.
3. In each bin, store the average error. Pull it toward zero when the bin has few cells: multiply by n / (n + 50).
4. On songs the table has not seen, add the stored value to the mask, and measure the squared error again.
5. Do the same with a control: the same feature, shifted in time by half the clip. It has the same values at the wrong moments.

One group of songs was left out at a time, together with every mix that shared its voice or its music. The decision used the 16 groups of real songs.

The score was

> score = (error removed with the feature − error removed with the control) / **error the network had removed before**

A feature passed with a score of at least 0.10, if it also helped on average and beat its control in at least 70 % of the groups.

## 4. What happened

| Feature | Score (0.10 needed) | Ahead of its control | Verdict |
|---|---:|---:|---|
| Stereo position | −0.0042 | 12 of 16 groups | rejected |
| Attack and decay | +0.0007 | 14 of 16 | rejected |
| Slow loudness changes | +0.0002 | 10 of 16 | rejected |

It would have been easy to stop here and write "these features carry no information".

## 5. Testing the test

Instead we asked: would this test notice a useful feature if it saw one? We built one on purpose. For every band and moment we took the average of the network's true error. No real program can have this feature. It is a positive control. Then we made it worse step by step by adding noise.

| Control | Score | Better than the network alone |
|---|---:|---:|
| True error, clean | +0.0213 | 16 of 16 groups |
| Noise half as strong as the signal | +0.0105 | 15 of 16 |
| Noise as strong as the signal | +0.0053 | 15 of 16 |
| Noise twice as strong | +0.0018 | 15 of 16 |

The table used the control well: it helped in every group. The verdict was still "rejected", at a fifth of the threshold.

## 6. Why nobody could pass

The reason is arithmetic. These are the average losses on the 16 groups:

| | Loss | If the start is 100 |
|---|---:|---:|
| Error the network had already removed | 0.123 | 94 |
| Error still left | 0.0078 | 6 |
| Needed to pass: 0.10 × 0.123 | 0.0123 | **9** |
| Removed by the clean control | 0.0026 | 2 |

A feature that removes all the remaining error would score 0.0078 / 0.123, which is about **0.064**, before the control is subtracted. A control that does harm raises the score, so there is no fixed upper limit for every possible control. But with the controls we really measured, the highest possible score was between 0.0643 and 0.0647. The threshold was 0.10.

How did this happen? We wanted a new feature to bring "a tenth of what the network brought". That sounds modest. But the network had already done most of the work, and it was measured on the songs it had learned from, where its remaining error is small. A tenth of the past was more than everything that was left. Neither the author nor the reviewer compared the two numbers before the run.

## 7. The corrected test

We changed the denominator:

> gain = error removed with the feature / **error still left**

A feature now has to remove at least 5 % of what is left, help in at least 70 % of the groups, and beat its control in at least 70 % of the groups.

| | Gain (5 % needed) | Better than the network alone | Verdict |
|---|---:|---:|---|
| True error, clean | +33 % | 16 of 16 | passes |
| Noise half as strong | +16 % | 15 of 16 | passes |
| Noise as strong | +8 % | 15 of 16 | passes |
| Noise twice as strong | +3 % | 15 of 16 | fails |
| Stereo position | −8 % | 11 of 16 | fails |
| Attack and decay | +0.2 % | 9 of 16 | fails |
| Slow loudness changes | −0.8 % | 4 of 16 | fails |

So the old verdicts did not change, but one of their reasons was empty. The 5 % was chosen after we had seen these results. The table is a re-reading, not an independent confirmation.

## 8. Why did the three features fail, then?

**We do not know.** What we can say:

- **Stereo position:** one group of songs decided the sign. There the table made the error about a third worse. In 11 of 16 groups it helped a little.
- **Attack and decay:** it beat its control in 14 groups but the network itself in only 9. Being better than a control is not the same as being useful.
- **Slow loudness changes:** it helped in 4 groups of 16.

A lookup table is a weak learner. A network might use what the table misses. The result closes these three features *in this table*, not the ideas behind them. Stereo did return, with mixed results: the averages improved, but three songs kept clearly more voice. See [the stereo correction](../../snip/stereoout-001/README.md).

## 9. Use it in your own work

1. **Before you set a threshold, compute the highest possible score.** Give the method the perfect answer and see what number comes out.
2. **Measure an improvement against what is left,** not against what earlier steps achieved. The better your system already is, the more this matters.
3. **Run a positive control first,** before the first real candidate. Ours took 11 minutes. The three screens before it took 2 h 31 min.
4. **Weaken the control step by step.** This shows how strong a clue must be before your test notices it.
5. **Report "better than the control" and "better than the current system" separately.**
6. **If you change a threshold after seeing results, say so** next to the result.

## 10. Limits

- All numbers belong to one network, one pool of songs and this kind of table.
- The error is a weighted squared error of the mask. It is not a measure of how the music sounds.
- How strong a clue must be to pass depends on how it is built. Two controls with a similar correlation to the error got different verdicts.

## 11. Where the numbers come from

They come from the journal of Snip and were checked against it. The journal and the code are closed, so a reader cannot check them here. The method in section 3 and the arithmetic in section 6 are complete: both can be repeated with any other network.

Pages of the steps: [stereo position](../../snip/stereo-001/README.md), [attack and decay](../../snip/onset-001/README.md), [slow loudness changes](../../snip/envmod-001/README.md), [testing the test](../../snip/screencal-001/README.md).

The column "if the start is 100" is our own conversion: 0.123 + 0.0078 is set to 100.
