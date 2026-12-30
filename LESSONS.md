# Ten lessons from the garage

The failures here come from different projects: separating voices, repairing sound, finding a beat, looking for unusual signals. Still, similar traps appeared in all of them. Here are ten, in the order in which you can use them: before the test, during it, and after it.

Each lesson has one short example, a question to ask about your own work, and links to more. The numbered links are comic stories. The others are records.

## Before the test

### 1. Check that your test can say yes, and that it can say no

A test of ours rejected three ideas. Then it also rejected a clue made from the true answer: with the losses we measured, the bar could not be reached. Another measurement had the opposite fault. It gave pure noise 0.96 out of 1.

**Ask:** What does my test say about a case that must pass, and about a case that must fail?

More: [1. The Gate Nobody Could Pass](comic/stories/01_gate.md), [21. The Meter That Loved Noise](comic/stories/21_meter.md), [12. Fault or C7?](comic/stories/12_note.md), [15. The Noise Costume](comic/stories/15_costume.md)

### 2. Give the idea the best help first

We wanted to remove a voice with the help of its melody. Before building a better melody finder, we lent the method a melody read from the clean voice. This is not perfect either, but far better than what a full song gives us. We tried four strengths on two sets of songs. Only one of these eight results met all our limits, and no strength passed on both sets. For this simple rule, a better melody finder was not worth building.

If an idea fails even with such help, you can close this form of it and save the expensive part. If it passes, you know only what is possible. The real version still has to be tested.

**Ask:** If somebody lent me the best information there is, would the result be good enough?

More: [7. The Perfect Pitch](comic/stories/07_pitch.md), [11. The Two Sieves](comic/stories/11_sieves.md), [6. The Melody Hunter](comic/stories/06_hunter.md), [23. The Borrowed Ear](comic/stories/23_ear.md)

### 3. Ask who made the right answers

Our beat finder improved from 93.4 to 98.1 % on music from our own generator. The generator had two habits that gave the answer away. Without them it was 95.5 against 95.7 %. When a person tapped along to real tracks, the new version did not win either.

**Ask:** Does my test contain habits of mine that the real world does not have?

More: [16. The Better Beat](comic/stories/16_beat.md), [22. The Listener's Foot](comic/stories/22_foot.md), [10. The Witness](comic/stories/10_witness.md), [beat finding on live music](periodic-table/live-001/README.md), [kicks by their falling pitch](pharmakon/kick-pitch-sweep/README.md)

## During the test

### 4. Measure what you want to have, after the last step

We chose the copy of a network with the lowest error. It separated worse than the last copy. In another program we moved one part of the bass until it fitted the kick drum. Low bass and kick fitted, and the whole sum became weaker in 23 of 30 pieces.

**Ask:** Is this number the thing I want, or only something on the way to it?

More: [2. The Compass That Points at Itself](comic/stories/02_compass.md), [24. The Handshake](comic/stories/24_handshake.md), [3. The Very Good Iron](comic/stories/03_iron.md), [a better ranking that did not become better sound](snip/stage1-015/README.md)

### 5. Look at the other side of the scales

A simple rule removed almost all of the voice in our easiest test. It also removed a good part of the music. Taking away more of what you do not want can take away more of what you do want. In the examples below, one side got better while another got worse.

**Ask:** What got worse while this number got better?

More: [9. The Middle Seat](comic/stories/09_seat.md), [4. The Longer Memory](comic/stories/04_memory.md), [a capped background](snip/bgcap-001/README.md), [a second pass](snip/secondpass-001/README.md)

### 6. Look behind the average

One of our changes improved the average quality of the music on every test set. But in three songs with real voices more of the voice stayed in the music, up to 2.14 dB more. In another project, nearly all the extra alarms of a new program came from one detector in less than half an hour.

Set a limit for the worst case before the run, not only a target for the average.

**Ask:** Which single case is hurt most, and how much harm did I allow in advance?

More: [14. Two of Four](comic/stories/14_two.md), [18. The Fair Start](comic/stories/18_start.md), [a stereo correction](snip/stereoout-001/README.md), [a wider network](snip/wide-001/README.md)

### 7. Do not take silence for success

A guard against false alarms closed the shop whenever the noise changed. It was calm, because during that time nobody was watching. A program that learns while it works can go quiet in a second way: it takes the signal for part of the background and learns to ignore it.

**Ask:** How much did my system really look at, and what has it learned not to see?

More: [20. The Watchman Who Kept Learning](comic/stories/20_watchman.md), [refusing suspicious blocks](blind-signal-discovery/tail-quarantine/README.md), [the background that learned the signal](blind-signal-discovery/adaptive-contamination/README.md), [similar frames as the background](snip/stage1-002/README.md)

## After the test

### 8. A good clue is not yet a good pair of scissors

One clue pointed the right way in 34 of 35 mixes, and was still far too weak to separate anything. Another method chose the tones that stood out most clearly. The clearest ones often belonged to an instrument, and more voice stayed in the music than with a plain rule and the same planned amount. A third method cut along a melody. When we allowed its cuts only at moments that the reference called sung, the result got better. When it chose the moments itself, the result got worse. So test the finished sound, not only the clue.

**Ask:** What does one mistake cost, compared with doing nothing?

More: [13. The Chorus That Came Back](comic/stories/13_chorus.md), [5. The Fussy Paintbrush](comic/stories/05_paintbrush.md), [6. The Melody Hunter](comic/stories/06_hunter.md), [whispers in the drums](pharmakon/whisper-out-of-drums/README.md)

### 9. A suspect is not yet guilty

We heard a quiet voice left in the music and blamed the backing singers. We measured: about the same share of both voices had stayed, and the rest of the lead singer was much louder. A cause needs a test of its own. Change only the suspected part, keep everything else, and look again.

**Ask:** Did I test this reason, or does it only sound right?

More: [17. The Wrong Suspects](comic/stories/17_suspects.md), [23. The Borrowed Ear](comic/stories/23_ear.md), [24. The Handshake](comic/stories/24_handshake.md), and a case where we still do not know: [8. The Wave We Missed](comic/stories/08_wave.md)

### 10. Set the bar before you look, and accept the answer

A result of 14 good groups out of 16 looks like a success. We had asked for 5 % less error, and it was about 1 %. Another idea needed 0.70 on two sets, and reached it on one. Without a bar set in advance, we might have built both.

Count the usable cases before you fix the plan. We once asked for at least five harmed voices to judge a limit, and found one among sixteen. "We cannot tell" is an answer too. It does not mean no. And if you do break your own rule, write down why. We did it once, to refuse a method that our rule would have accepted.

**Ask:** What result would make me give up, and did I write it down before the run?

More: [23. The Borrowed Ear](comic/stories/23_ear.md), [19. The Quiet Rehearsal](comic/stories/19_rehearsal.md), [10. The Witness](comic/stories/10_witness.md), [eight of nine limits met](snip/clean-pool-001-test/README.md), [too few cases to decide](snip/guard-001/README.md)

## What these lessons are not

They are our own reading of our own failures, not general laws. This garage holds only what failed, so it cannot say how often a mistake of this kind ends badly. Many records fit more than one lesson, and some fit none.

All failures: [by project](INDEX.md), [by verdict](VERDICTS.md). All stories: [the comic](comic/README.md).
