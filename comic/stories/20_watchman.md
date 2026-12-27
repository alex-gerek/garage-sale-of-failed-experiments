# 20. The Watchman Who Kept Learning

![Comic in seven panels: a watchman is hired to guard an alarm against changing noise. The first one closes the shop too often, the second learns the new noise and still misses the goals, the third trusts nothing after a change. A repair helps, but not enough.](20_watchman.svg)

---

# The full explanation

**In short.** Our program that looks for unusual signals cried out far too often in one recording ([story 14](14_two.md)). We suspected that the noise had changed, so we gave the program a watchman for the noise. The first one closed the shop whenever something changed. That was calm, but it also threw away long signals. The second one learned the new noise by itself. It broke three of the six rules we had set. The third learned more carefully and watched more things at once, and broke three of seven: after a change it trusted nothing any more. A repair brought back part of it, and a later replay found less of it than the first report. None of them met its goals.

**What you can reuse:** three ways in which a system that adapts itself can fail, a small formula for how much data a promise needs, and the habit of testing a guard with signals it must *not* stop.

## 1. The problem

[Blind Signal Discovery](https://github.com/alex-gerek/blind-signal-discovery) is our open project. It learns the noise and reports what does not fit. An alarm needs a bar, and the bar is learned from earlier noise. If the noise changes, the bar no longer fits.

In half an hour of data from the gravitational wave detector in Hanford, the program gave an alarm in 15.4 % of the pieces. About 1 % had been planned. Changing noise was our suspicion. It was never proven.

All pieces here are four seconds long. The numbers are for the version that looks only backwards in time.

## 2. The first watchman: close the shop

It compares the last pieces with the noise that was learned. If they differ, it says "the noise has changed", and these pieces no longer count until things look normal.

In Hanford it helped: alarms in the pieces that still counted fell from 15.4 to 3.1 %. But only 54 % of the time still counted.

Then we tested it with signals of our own, hidden in *calm* noise. The program without a watchman had found them all.

| Signal | Pieces found before | Left after the watchman |
|---|---:|---:|
| Short, 4 seconds | 20 of 20 | 19 of 20 |
| Slowly rising, 40 seconds | 10 of 10 | 7 of 10 |
| **Steady tone, 80 seconds** | **20 of 20** | **6 of 20** |

A tone that stays for 80 seconds *is* a change. The watchman could not know that this was the thing we were looking for.

## 3. The second watchman: learn the new noise

It got two new abilities.

- **It no longer looks at single tones.** In each band it takes the middle value over the frequencies. One narrow tone hardly moves a middle value.
- **It learns again.** After a change it collects 60 pieces, four minutes, and sets a new bar.

The first ability worked: all 20 pieces of the long tone survived. But we had set six rules before the test, and three were broken:

| Rule | Needed | Got |
|---|---:|---:|
| False alarms after a change, own test noise | at most 1.5 % | 2.17 % |
| Short signals found after the change | at least 9 of 10 | 8 of 10 |
| Alarms in real recordings, worst case | at most 2 % | 4.97 % |

**The first rule was hard to keep from the start.** Of the 60 pieces, 45 were used for the bar. If the bar is the highest of 45 values, and the new noise is of the same kind, then a new piece lies above it in about 1 of 46 cases:

`1 / (45 + 1) = 2.17 %`

We had asked for 1.5 %. For that, this kind of bar needs at least 66 pieces. This is what one has to expect on average. That the measured value is the same does not prove that nothing else went wrong.

## 4. The third watchman: more careful

- It learns in two steps: a first bar early, and a better one after 201 pieces.
- It has separate guards for slow changes and for storms of short disturbances ("glitches").
- And the program got a second search, for long, broad signals.

Seven rules this time, and again three were broken. Two things went wrong, and they have nothing to do with each other.

**An old picture.** The bar was renewed after a change. The picture of a "normal" piece, which the glitch guard used, was not. So the guard compared the new, harmless noise with the old one and called it a storm. In the test, the noise changed after 100 of 500 pieces. The guard marked 79 % of all pieces, practically everything after the change. Of 10 short signals hidden there, none was accepted as clean. (The program itself had noticed 5 of them.)

**One budget for two searches.** Two searches give twice as many chances for a false alarm. To keep the total at 1 %, each one got a stricter bar. This is correct, and it had a price: three recordings with known gravitational waves had been found before. Now two of the three were missed.

## 5. The repair

Both faults were repaired: the picture is renewed together with the bar, but only if the new noise is free of storms. And the two searches run separately, each with its own bar.

| Short signals accepted after the change, original reports | of 10 |
|---|---:|
| Needed | 9 |
| Second watchman | 8 |
| Third watchman | 0 |
| Third watchman, repaired | 5 |

The three known recordings were found again. But 5 of 10 is still far from 9. And in Hanford the alarms were still at 4.67 %.

**A later replay found only 3 of 10.** After an audit of the code, the test of the repaired watchman with our own noise was run again. This time it learned more slowly. The first four hidden signals came while it was still learning, and it took them for noise. That raised the bar, and all six later signals were missed. When these four were replaced by plain noise, five of the six later ones were found.

The first report had blamed a strong hum in the new noise. That explanation was incomplete. A watchman that learns while a signal is there learns the signal.

The second and the third watchman did not get exactly the same test: the signals lay at different places in a longer recording. So 8 against 5 or 3 is not a fair race. All are below 9.

## 6. Why is this so hard?

- **The guard sees only "different".** Different noise and a real signal look alike, if the signal is long or broad enough. With one detector it cannot be decided. A second detector can help: a real wave appears in both.
- **Learning quickly and promising much exclude each other.** A few minutes of new noise give a rough bar.
- **What it learns from may not be clean.** The replay showed it: signals went into the learning, and the bar rose above the next ones.
- **Every memory can be out of date.** If a system has two memories and renews one, the other begins to lie.

The second point is arithmetic. The others are what we take from the tests.

## 7. What we decided

None of the watchmen was put in charge. The data that were kept aside for a final test were not touched, because there was nothing ready for a final test.

Later the task was made smaller: a monitor that only *warns* and stops nothing. That is [another experiment](../../blind-signal-discovery/warning-monitor/README.md).

## 8. Use it in your own work

These are our recommendations.

1. **Test a guard with the things it must let through,** above all the long and slow ones. Counting only the alarms it stops makes every guard look good.
2. **Say how much of the time still counts.** Fewer alarms in half of the data is not the same as fewer alarms.
3. **Count before you promise.** With the highest of *n* values as the bar, you cannot expect less than 1 in *n* + 1.
4. **Make a list of everything your system remembers.** When it learns again, go through the list: what is renewed, and what is not?
5. **Test what happens when a signal comes during the learning.** Hide one there on purpose.
6. **If you add a search, count the chances again,** and check what the stricter bar costs you.
7. **Keep the raw findings.** Our program never deleted a candidate, it only marked it. That is why we could see that 5 of the 10 "lost" signals had been noticed.

## 9. Limits

- The test signals are our own, 10 or 20 pieces in each row. 8 of 10 and 9 of 10 differ by one signal. The 20 pieces of the long tone belong to a single tone.
- One kind of change was tested for the last table: a sudden step to noise that is louder and has another colour.
- **The numbers are history.** Apart from the replay, they come from the original reports and the code of that time. A later audit found faults in that code. Only the test of the repaired third watchman with our own noise was run again. The first two watchmen and all real recordings were not. Do not read the numbers as the measure of today's program.
- The real recordings had been used during development. They are not an independent test.
- What had happened in Hanford we do not know.

## 10. Where the numbers come from

The project is open, so you can check them:

- First watchman: [page](../../blind-signal-discovery/v03-regime-gating/README.md), [original record](../../blind-signal-discovery/v03-regime-gating/record.md) and [files](../../blind-signal-discovery/v03-regime-gating/files/)
- Second: [page](../../blind-signal-discovery/v03-adaptive-phase2/README.md), [original record](../../blind-signal-discovery/v03-adaptive-phase2/record.md) and [files](../../blind-signal-discovery/v03-adaptive-phase2/files/)
- The replay: section 6 of the [correction note](../../blind-signal-discovery/v03-adaptive-phase2b/files/docs/AUDIT_ERRATUM_47a5475.md)
- Third and its repair: [page](../../blind-signal-discovery/v03-adaptive-phase2b/README.md), [original record](../../blind-signal-discovery/v03-adaptive-phase2b/record.md) and [files](../../blind-signal-discovery/v03-adaptive-phase2b/files/)

**Data credit.** The recordings are open data from the [Gravitational Wave Open Science Center](https://gwosc.org/), a service of the LIGO Scientific Collaboration, the Virgo Collaboration and KAGRA, under the license [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We scaled, filtered, resampled and analysed them. The full citation and acknowledgment are on the page [Credits](../../docs/CREDITS.md). The judgement of our programs is ours alone.

The numbers in panels 2 to 6 are from the original reports, except the 3 of 10, which is from the replay, and "one in 46", which is computed.
