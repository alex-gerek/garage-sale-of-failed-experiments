# 22. The Listener's Foot

![Comic in seven panels: new versions of a beat finder are better on computer sounds. Then a person taps along to real tracks. The old version agrees with the foot on 9 of 12 tracks, the new ones on 7. Every miss is about twice, three times or half the tapped speed.](22_foot.svg)

---

# The full explanation

**In short.** In [story 16](16_beat.md), a new version of our beat finder was clearly better than the old one: 188 instead of 153 right answers on 200 new pieces. But those pieces came from a computer, and so did the "right" answers. So we asked a person to tap along to our own tracks, without names and without numbers. We expected the new versions to win. They matched the tapping on 7 of 12 tracks, the old one on 9. The difference is too small to say that the old one is better. But the gain we had seen did not come along. And every miss was twice, three times or half the tapped speed, up to the 3 % that we allow. The answers were related to the beat of the listener, but on another level.

**What you can reuse:** a simple way to collect beats from a listener, a trap in it, and the habit of looking at *how* an answer is wrong.

## 1. The problem

[Periodic Table of Sound](https://github.com/alex-gerek/periodic-table-of-sound) is our open project about measuring sound. One question in it: how fast is this music?

Music repeats on several levels at once: half beats, beats, bars. All of these repeats are real. "The beat" is the one to which people move. This makes it a question about people as well, and no computer sound can answer it. When our own generator says "the beat is here", it only repeats what we wrote into it.

There was another number we could have used. Most of these tracks were made with a music generator, and we had ordered a speed: 80, 100, 120 beats per minute. But an order is not a measurement. One track ordered at 80 came out near 122.

## 2. How the listener tapped

The rules were written before the first tap.

- 13 of our own tracks, 30 seconds from each.
- They were called "Track 1" to "Track 13" and came in a random order. No name, no ordered speed, no answer of the program was shown.
- Two rounds for each track, one tap on every beat. The first four taps do not count.
- The result of a round is the middle distance between taps. Distances far from it count as slips and are left out. At least 12 must remain.
- If two rounds agree within 4 %, their mean is the beat. If one is twice as fast as the other, both would count.
- Only when all tracks were done did the three versions of the program run, once each. An answer is right if it is within 3 % of the tapping.

## 3. The trap

On the first track, the foot followed the drums: some quick taps, a pause, quick taps again. That is a rhythm, but not a beat. Still, two of these rounds agreed within 4 %. By our rule, this would have been a "verified beat".

**Two rounds that agree do not prove a steady beat.** One can make the same mistake twice.

We saw it because we looked at the taps and not only at the result. No version of the program had run yet. We put these rounds aside, made the instruction clearer ("a steady, even pulse, the same gap every time, even through breaks") and began this track again. Now the taps were steady, but each round was slower than the one before, four times. No two agreed. This track was left out.

For the other 12, the first two rounds agreed, always within 1.6 %.

## 4. The result

| Same beat as the listener | of 12 tracks |
|---|---:|
| **Old version** | **9** |
| New version 1 | 7 |
| New version 2 | 7 |

We had written down beforehand that both new versions would win. That was wrong.

Is the old one better, then? We cannot say. The three versions agree on almost everything. On only two tracks is one right and the other wrong, and both went to the old one. If either version is equally likely to win such a track, and the two tracks have nothing to do with each other, both go to the same side half of the time. That is no proof. It is only no gain.

## 5. How they were wrong

This is the part we find most useful. Here are all five tracks with a miss, in beats per minute:

| The listener tapped | Old version | Both new versions |
|---:|---:|---:|
| 62.0 | 60.8, right | 181.9, three times |
| 80.3 | 80.5, right | 160.9, twice |
| 87.7 | 43.5, half | 174.0, twice |
| 105.5 | 210.1, twice | 210.1, twice |
| 63.4 | 127.9, twice | 128.2, twice |

(Up to the 3 % that we allow. The two new versions gave the same answers.)

There is no wild number in the table. Every answer is related to the tapped beat. The first row is a waltz. The listener tapped once in each bar, the new versions counted all three beats. Is that wrong? On paper it is even the usual beat. The third row had been ordered at 174, which the new versions found. The foot went at half that speed, and in this style of music both ways are common.

So the misses follow related levels and not unrelated speeds. On the waltz and on the fast track, the listener chose a slower level. Another listener might choose differently. That each of these levels also *feels* like a beat to somebody, we did not test.

The new versions tend to the faster levels. In all five of their misses they are faster than the foot. A step in their rule, which refines a slow answer to a faster one, pushes in this direction. How much of the difference comes from this step was not measured. On our computer sounds that brought points, because there we had said what counts as the beat.

And the track that had been ordered at 80 and came out near 122? The listener tapped 120.7, and all three versions agreed with the foot. Not with the order.

## 6. What we decided

- The old version stayed. The two new ones were not adopted.
- We changed the question. Instead of forcing out one number, the program now reports a **ladder**: all levels that it can confirm.

On these 12 tracks, the tapped beat was on the ladder every time. That sounds better than it is. Several answers contain the right one more easily than a single answer. They were the same tracks as before. And they all came from a studio or a computer. With live music it went badly: [the beat was on the ladder in 6 of 16 excerpts](../../periodic-table/live-001/README.md). That will be a story of its own.

Later a simple rule was added that marks one step of the ladder: the one nearest to 0.6 seconds, a pace that is often reported for tapping. We checked it against the same listener, on 13 live recordings that no program had seen before. When the tapped beat was on the ladder, the rule chose it: 5 of 5. But for the other 8 recordings it was not on the ladder at all, so in the end 5 of 13 were right. [A later ladder](../../periodic-table/ladder-005/README.md) reached 6 of 13. That was less than we had asked for, and it was not adopted.

## 7. Use it in your own work

These are our recommendations.

1. **Ask who made the right answers.** If it was you, a good score says that the program agrees with you.
2. **If the question is about people, ask people.** 12 tracks and a space bar were enough to stop a wrong decision.
3. **Hide everything:** names, expected values, answers of the program. Fix the rules before the first tap.
4. **Look at the raw taps.** Agreement between two rounds is not enough. Check also that the distances within a round are even.
5. **Sort the mistakes by kind.** "5 of 12 wrong" sounds like a bad ear. "5 of 12 on another level" is a different problem and needs a different repair.
6. **If several answers are true, show several.** A program that must choose one will hide the others from you.
7. **Do not build on a difference of two.** Not when it goes against you, and not when it goes your way.

## 8. Limits

- One listener. This listener likes slow levels: the bar of a waltz, half speed in fast music. Another person may tap differently.
- The listener belongs to the project and the tracks are our own. The names were hidden, but a known track can be recognised.
- 12 tracks, most of them made with a music generator and several of them made on purpose as a series of speeds. This is not a cross-section of music.
- The listener heard the full mix. The program heard only the drums. This is a difference between the two, and it was not tested.
- The rule for the trap was changed during the tapping. It was written down before any version of the program had run.

## 9. Where the numbers come from

The project is open, so you can check them:

- [Page of the experiment](../../periodic-table/tapping-001/README.md), [original record](../../periodic-table/tapping-001/record.md) and [files](../../periodic-table/tapping-001/files/) with the tapping page, the scoring program and the results for each track
- The 153 and 188 of 200: [second candidate for the beat rule](../../periodic-table/pulse-003/README.md)
- The ladder and the later rule are in the [project itself](https://github.com/alex-gerek/periodic-table-of-sound), in its journal of November and December 2026

The numbers in panels 1, 5 and 6 are measured. The order of the tracks in panel 5 is our own: first the ones that all three versions got right. The dots in panels 2 and 3 are drawings.
