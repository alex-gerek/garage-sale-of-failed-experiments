# 8. The Wave We Missed

![Comic in seven panels: a small listener with a horn listens to the recordings of a real gravitational wave. In Livingston it raises the alarm, in Hanford and at Virgo it does not. Lowering the bar afterwards is forbidden.](08_wave.svg)

---

# The full explanation

**In short.** On 14 August 2017 three detectors recorded a gravitational wave from two black holes. We played the public recordings to our program, which looks for unusual signals without knowing what they look like. It found the wave clearly in Livingston and missed it in Hanford and at Virgo. We followed the miss step by step through the program. We know exactly where the wave was lost in the calculation. We do not know the physical reason. Two attempts to change this did not help.

**What you can reuse:** a way to follow a miss through a detector, the trap of the "almost found" signal, and a rule against repairing a detector until it finds the one answer you already know.

## 1. The program

[Blind Signal Discovery](https://github.com/alex-gerek/blind-signal-discovery) is our open project. The usual search for waves from black holes compares the recording with many computed waveforms, called templates. Our program has no templates. It only learns what the noise looks like and reports what does not fit.

1. It cuts the recording into pieces of four seconds and turns each into a map of time and frequency, at three resolutions.
2. On the map it marks the spots that are much louder than their surroundings and joins neighbours into groups.
3. Each group gets a raw score: the sum of what sticks out.
4. The raw score is compared with the noise of the same detector:

   `score = ( raw score − median of the noise ) / spread of the noise`

5. An alarm needs a score above a bar. The bar comes from other pieces of noise and aims at about one alarm in 100 pieces without a signal. That is the target, not a guarantee: it assumes that the later noise behaves like the noise that was learned.

## 2. The test

[GW170814](https://gwosc.org/events/GW170814/) was the first wave seen by three detectors: Hanford and Livingston in the USA and Virgo in Italy. Two black holes of about 31 and 25 solar masses had merged. The recordings are public.

For each detector the program learned its noise from 707 pieces around the event, and then judged the piece with the wave. Nothing was tuned for this event. This was a check with a known answer, not a discovery and not an independent exam. We had looked at this stretch of data before.

## 3. What happened

"Near the wave" means: within half a second of the known time, and between 35 and 250 Hz. This region was fixed before the run. A score there does not prove that the group of marks *is* the wave.

| Detector | Best score near the wave | Bar | Result |
|---|---:|---:|---|
| Livingston | **8.89** | 2.24 | found |
| Hanford | 1.14 | 2.59 | **missed** |
| Virgo | 0.66 | 4.01 | **missed** |

**The trap at Virgo.** The best score in the whole four seconds at Virgo was 3.62, quite close to the bar at 4.01. At first that reads like "almost found". But this score belongs to a separate group of marks near 374 Hz, 1.6 seconds after the wave. We do not know where it came from. Near the wave, Virgo had only 0.66. A lower bar could have let this later group through, in the right four seconds and for the wrong reason. It would not have shown that we had found the wave.

## 4. Where was it lost?

We followed the Hanford recording through every step.

- **The recording was there.** It was not missing, and no check of the data quality and no later filter caused the miss.
- **The marks were there.** The strongest group on the finest map lies at the right time, between 48 and 208 Hz.
- **The group was too weak.** Its raw score was 123. The noise in Hanford has a median of 69, and an alarm needed 192. In Livingston the strongest group on the same map had 465 and needed 175.

So nothing cut the wave out by accident. In our calculation, nothing near the wave stood out enough from the noise of that detector.

## 5. What we tried

**Joining broken pieces.** Near the wave, the marks in Hanford were spread over 12 separate patches. Perhaps the wave had been torn apart? (In Livingston there were also 12, so the number alone proves nothing.) We let the program join groups with a gap of one empty step in time, and set the bar anew, as one must.

| | Before | With joining |
|---|---:|---:|
| Hanford | missed | missed |
| Livingston | found | found |
| Weak test signals found | 17 of 30 | 17 of 30 |
| Strong test signals found | 30 of 30 | 30 of 30 |
| False alarms in artificial noise | 6 of 600 | 7 of 600 |
| Alarms away from the wave, Hanford | 1 of 151 | 2 of 151 |
| Alarms away from the wave, Livingston | 3 of 151 | 5 of 151 |

The strongest group near the wave did not grow at all. The gap was not the problem.

**Starting at another second.** Perhaps the four-second pieces were cut at an unlucky point? We tried four starting points. Hanford was missed at each of them, Livingston was found at each.

## 6. Why did it not work?

**We do not know.** What can be said:

- **From outside our test:** [the discovery paper](https://arxiv.org/abs/1709.09660) also has its strongest signal in Livingston. It gives a signal-to-noise ratio of 13.7 for Livingston, 7.3 for Hanford and 4.4 for Virgo. The order is the same as that of our scores. But those numbers come from a different method, a comparison with templates. They fit our result and do not explain our miss.
- **A possible part:** our program divides by the loudness around a moment. In a separate control with artificial signals, a strong signal raised this loudness itself and so made itself look smaller. Whether this happened to the wave in Hanford has not been shown. The next try, [a slower estimate of the background](../../blind-signal-discovery/slower-envelope/README.md), looked promising at first: the raw score in Hanford rose from 123 to 253. But the noise scored higher as well, and the raw score needed for an alarm rose from 192 to 290. Still missed.
- **Did not help in the form we tested:** the one-step gap and the four starting points.

## 7. What we did not do

The easiest repair would have been to lower the bar in Hanford until the wave passes. We did not do that. A bar set after the answer is known says nothing about the next wave. It also lets more noise through. The same holds for trying many settings and showing only the one that works.

The detector stayed as it was, and the miss stays on record.

## 8. Use it in your own work

These are our recommendations.

1. **Check that the alarm is about your signal.** Compare the time and the frequency, not only the piece of the recording. Fix the region before you look.
2. **Follow a miss through every step.** "Not found" can mean a missing recording, a filter, or a score that is too low. Each needs a different repair.
3. **A known event is a check, not a target.** Do not tune for it.
4. **After every change, set the bar anew.** The old bar belongs to the old program. Then count the false alarms again.
5. **Test a repair on signals that you made yourself,** with known strength, next to the famous one. One event is one event.
6. **Write "we do not know"** when the calculation is clear and the cause is not.

## 9. Limits

- One event, three detectors, one version of the program. This says nothing about how many waves the program would find in general.
- The noise was learned partly from data after the wave. For a check that is fine, in a live search it is not possible.
- The recordings away from the wave are real data. We do not know for certain that they contain only noise, so we call the hits there alarms and not false alarms.

## 10. Where the numbers come from

The project is open, so you can check them:

- The missed wave: [page](../../blind-signal-discovery/gw170814-h1/README.md), [original record](../../blind-signal-discovery/gw170814-h1/record.md) and [files](../../blind-signal-discovery/gw170814-h1/files/)
- Joining the pieces: [page](../../blind-signal-discovery/gap-link/README.md), [original record](../../blind-signal-discovery/gap-link/record.md) and [files](../../blind-signal-discovery/gap-link/files/)

**Data credit.** The recordings are the open data of [GW170814](https://gwosc.org/events/GW170814/) from the [Gravitational Wave Open Science Center](https://gwosc.org/), a service of the LIGO Scientific Collaboration, the Virgo Collaboration and KAGRA, under the license [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We scaled, filtered, resampled and analysed them. The full citation and acknowledgment are on the page [Credits](../../docs/CREDITS.md). The masses and the signal-to-noise ratios come from B. P. Abbott et al., "GW170814: A Three-Detector Observation of Gravitational Waves from a Binary Black Hole Coalescence", 2017. The judgement of our program is ours alone.

The bars in panel 5 are the real scores. The other panels are drawings.
