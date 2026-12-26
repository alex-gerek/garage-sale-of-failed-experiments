# 14. Two of Four

![Comic in seven panels: a new version of a listening program finds two of four gravitational waves, the old one finds one. But the new one also raises many more alarms when no known wave is there, nearly all of them in one half hour at one detector.](14_two.svg)

---

# The full explanation

**In short.** We had built a new version of our program that looks for unusual signals. Four real gravitational waves had been kept aside for one final comparison. The new version found two of them, the old one found one. That sounds like a clear win. But the new version also raised alarms in 2.6 % of the pieces without a known wave, the old one in 1.6 %. Nearly the whole difference came from one detector in less than half an hour. There the new version cried out again and again, and still did not find the wave. It did not replace the old one.

**What you can reuse:** a plan for a test that can be used only once, a reason to split every average, and a warning about counting finds without counting alarms.

## 1. The two programs

[Blind Signal Discovery](https://github.com/alex-gerek/blind-signal-discovery) is our open project. It does not know what a signal looks like. It learns the noise and reports what does not fit. [Story 8](08_wave.md) explains how.

- **Old (version 0.1)** makes one map of time and frequency, with a window of an eighth of a second.
- **New (version 0.2)** makes three maps: a quick one (1/32 second), the old one, and a slow one (1/2 second). The scores of the three are brought to a common scale, and the highest one counts. At the end, two filters throw out known kinds of disturbances: very short clicks, and tones that hum all the time.

Each version has its own bar for an alarm. It is learned from noise and aims at about one alarm in 100 pieces of four seconds.

## 2. The box that may be opened once

If you build a program and test it on the same recordings again and again, you slowly fit it to these recordings. So four waves were set aside before the work on the new version began: [GW170729](https://gwosc.org/events/GW170729/), [GW170809](https://gwosc.org/events/GW170809/), [GW170818](https://gwosc.org/events/GW170818/) and [GW170823](https://gwosc.org/events/GW170823/). The rule was not to download them, not to look at them, and to use them once, after everything was frozen.

All four are weak for a program like ours. The catalogue gives them signal-to-noise ratios between 10.8 and 12.4, for all detectors together. The famous first wave has about 25 in the same list.

With all the detectors that had recorded them, this made 11 recordings. In each one, both versions learned from the first part of about an hour of data around the wave. Then they had to judge the later part, where no known wave was, and the 32 seconds with the wave.

**Found** means: an alarm whose peak lies close to the published time, or whose marks cover that time, in at least one detector.

## 3. Before we opened it

On recordings that we already knew, everything looked good:

| 6,412 pieces without a known wave | Old | New |
|---|---:|---:|
| Alarms | 36 (0.56 %) | 37 (0.58 %) |

And on signals that we had made ourselves, the new version found more steady tones: 62 % instead of 44 %. One thing was worse: signals with a rising pitch fell from 59 % to 56 %. That is not a side matter, because the wave of two merging black holes rises in pitch.

## 4. What was in the box

| Wave | Old | New |
|---|---|---|
| GW170729 | missed | missed |
| GW170809 | **found** in Livingston | **found** in Livingston |
| GW170818 | missed | missed |
| GW170823 | missed | **found** in Livingston |
| **Together** | **1 of 4** | **2 of 4** |

The additional find looks genuine. Its peak lay within 0.01 seconds of the published time. But no wave was found in two detectors at once.

Now the other half: alarms in the pieces *without* a known wave.

| | Old | New |
|---|---:|---:|
| Alarms in 4,277 pieces | 69 | 110 |
| Share | 1.6 % | **2.6 %** |
| 95 % interval, if all pieces were independent | 1.3 to 2.0 % | 2.1 to 3.1 % |

## 5. Split the average

2.6 % sounds like "a little more nervous everywhere". That is not what happened. Here are the same alarms, split by recording:

| | Pieces | Old | New |
|---|---:|---:|---:|
| Hanford, around GW170818 | 422 | 26 | **65** |
| All ten other recordings | 3,855 | 43 | 45 |
| Together | 4,277 | 69 | 110 |

The new version raised 41 alarms more, and 39 of them came from one detector in 28 minutes of data. There it cried out in 15 % of the pieces. In the ten others together, the two versions were almost equal (1.1 and 1.2 %).

Two things should keep us from calling this "just one bad place":

- The ten others also hide differences. In Livingston around GW170809, one of the two finds, the new version had 11 alarms and the old one 4.
- A second recording was restless too: Virgo around GW170729, with 14 alarms in 185 pieces. Here both versions did equally badly.

**And the wave in the restless place?** GW170818 was in the Hanford data as well. The new version, with its 65 alarms, did not find it there. (How strong the wave was in Hanford we did not check. It may have been too weak for any program of this kind.)

## 6. Why did it happen?

**The bar belonged to earlier noise.** It is learned from the first part of a recording and then used for the rest. This works only as long as the later noise behaves like the earlier noise. In Hanford it did not work: 15 % instead of 1 % for the new version, 6 % for the old one.

**Had the noise changed?** That is the nearest explanation, and the report of that time names it. But this test did not prove it. What we can say: if all pieces were alike and independent of each other, a bar learned from 350 pieces would practically never let 65 of 422 through. So at least one of the two assumptions was wrong. Either the later noise was different, or the alarms came in clusters, because neighbouring pieces share the same disturbance. Or both. We did not take them apart.

**Why was the new version hit harder?** We suspected its slow map, because it reacts most to slow changes. This run did not test that, so it is a guess. We also do not know what happened in the detector itself.

**Why did nobody see it coming?** On the known recordings there were few alarms. A test on calm data cannot say what happens on restless data.

## 7. What we decided

The rules had been written before. One of them said: on our own test signals, the new version may lose no more than 2 points where the pitch rises. It lost 3.5. That alone was enough: version 0.2 did not replace 0.1. It stayed what it was, an experiment.

Another rule was about alarms, and it was made for the known recordings: at most 1.5 %, and an interval that includes the target of 1 %. There the new version had 0.58 %, with an interval from 0.41 to 0.79 %. The report called this passed. Strictly speaking the second half was not met, because the program was *calmer* than its target. For the box there was no such rule of its own. So its 2.6 % is no broken rule. It shows that the calm of the known recordings did not carry over.

Is one more wave worth 41 more alarms? Nobody can say that from four waves. If one of the four had gone the other way, the score would have been even.

And the box is now empty. These four waves can never again be an untouched test. The next one would need new recordings.

The next step was a guard that looks for changes in the noise. That is a story of its own, and it did not end well either: [the page of the experiment](../../blind-signal-discovery/v03-regime-gating/README.md).

## 8. Use it in your own work

These are our recommendations.

1. **Never report finds without alarms.** A program that always cries out finds everything.
2. **Split the average.** By day, by place, by device. Ours hid one bad half hour.
3. **Put a restless day into your development data.** If you have only calm ones, say so.
4. **Keep a box that you open once,** and write the rules for "passed" before you open it.
5. **Do not count one event three times.** The new version looks at three maps, so one disturbance can appear in each. It left 218 marks where the old one left 88, but it had an alarm in 110 pieces and the old one in 69. The second number is the fair one.
6. **Small numbers stay small.** 2 of 4 against 1 of 4 is one single wave.

## 9. Limits

- Four waves and 11 recordings. This is a check and not a measurement of how many waves either version finds in general.
- Neighbouring pieces of a recording are not independent, above all in a restless half hour. The intervals in section 4 are therefore too narrow.
- We do not know for certain that the pieces without a known wave contain only noise. So we speak of alarms and not of false alarms.
- All numbers come from the code of that time. A later audit changed how alarms of two detectors are matched and how their chance is counted. This story uses neither. Still, the comparison is a historical result of the original code, and nobody has run it again with the corrected one.

## 10. Where the numbers come from

The project is open, so you can check them:

- [Page](../../blind-signal-discovery/v02-holdout/README.md), [original record](../../blind-signal-discovery/v02-holdout/record.md) with the later audit, and [files](../../blind-signal-discovery/v02-holdout/files/). The split in section 5 was computed for this page from the table `holdout_comparison.csv` in these files.
- In the project itself, fixed at the version we used: [the program of this comparison](https://github.com/alex-gerek/blind-signal-discovery/blob/eecee02/experiments/run_v02_holdout_evaluation.py), [the plan with the rules](https://github.com/alex-gerek/blind-signal-discovery/blob/eecee02/docs/v02_architecture_and_validation_plan.md), [the test with our own signals](https://github.com/alex-gerek/blind-signal-discovery/blob/eecee02/results/v02_phase1/report.md) and [the known recordings](https://github.com/alex-gerek/blind-signal-discovery/blob/eecee02/results/v02_phase2/report.md)

**Data credit.** The recordings are open data from the [Gravitational Wave Open Science Center](https://gwosc.org/), a service of the LIGO Scientific Collaboration, the Virgo Collaboration and KAGRA, under the license [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We scaled, filtered, resampled and analysed them. The full citation and acknowledgment are on the page [Credits](../../docs/CREDITS.md). The signal-to-noise ratios come from the catalogue [GWTC-1](https://arxiv.org/abs/1811.12907). The judgement of our programs is ours alone.

The numbers in panels 3 to 5 are measured. The curve in panel 6 is a sketch.
