# 4. The Longer Memory

![Comic in seven panels: a program that decides moment by moment gets a memory of 31 notes that span about 1.5 seconds. The link to them grows in training. The program leaves less voice in the music, and still makes both the music and the voice sound worse on the second set of songs.](04_memory.svg)

---

# The full explanation

**In short.** We gave our network a small extra part that reads about 1.5 seconds of the song around the moment it is working on. The connection to this part grew during the training. On the first set of songs nothing changed on average. On the second set it left less voice in the music, but the quality of the music and of the voice both fell by 0.23 dB. By a rule fixed before the test, that is harm. We do not know the cause.

**What you can reuse:** a cheap design for adding context to a network that works moment by moment, a way to add a new part without disturbing the old one, two control experiments that such a test needs, and an example of why one better number can mislead.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. This story needs one fact: it makes its decision separately for every short moment of the song. The inputs already contain a little of the neighbourhood, but the network never sees the moments as a sequence.

A voice is a sequence. Syllables, notes and phrases last from about 0.2 seconds to a few seconds. So it seemed natural that the notes before and after should help. Published systems had gained from longer pieces of music, although those networks were far larger than ours.

## 2. What we built

1. **The notes.** For every moment we made a short summary of the mix. No information from the true voice goes in.
2. **The window.** The new part reads 31 summaries in a row: 15 before, the present one and 15 after. Together with the length of one moment they cover 1.45 seconds. At the start and the end of a recording the first or the last summary is repeated. The window never reaches into another recording.
3. **The reader.** Four layers of convolution over time. Each looks at three positions, with gaps of 1, 2, 4 and 8 between them. That is a cheap way to cover 31 positions: 1 + 2 × (1 + 2 + 4 + 8) = 31.
4. **The connection.** The result goes into the network as one more input. This connection starts at exactly zero. So on the first day the new network behaves exactly like the old one, and everything that changes later was learned.

The extra part was small. Still, a training step took about six times as long.

## 3. The test

- **Only the memory was new.** Same training songs, same goal, same number of steps, same order of the data.
- **Two random starts,** each paired with a network without memory from the same start.
- **Two sets of songs that were not used in training:** set 1 with 57 excerpts from 4 groups, set 2 with 35 excerpts from 8 groups. A group shares one singer. We averaged inside each group first.
- **We measured the finished sound,** not only the error during training: the quality of the music and of the voice as SI-SDR (higher is better), and the voice left in the music (lower is better).

The verdicts were written down before the run, in this order:

1. **Harm:** the music or the voice loses 0.10 dB or more on either set.
2. **Too much voice left:** it rises by more than 0.30 dB on either set.
3. **Gain:** both qualities win at least 0.10 dB on both sets, in at least 70 % of the groups.
4. Everything else: no material change.

**Two controls stood ready** for the case of a gain. One has the same extra part, but all 31 notes are copies of the present one, so it is just as large and has no memory. The other is simply a slightly wider network. Without them, nobody could say whether a gain comes from the memory or from the size. They were to be trained only after a gain, and there was none.

## 4. What happened

With memory minus without memory, average of the two trainings:

| | Limit | Set 1 | Set 2 |
|---|---:|---:|---:|
| Quality of the music | harm at −0.10 dB | 0.00 dB | **−0.23 dB** |
| Quality of the voice | harm at −0.10 dB | +0.01 dB | **−0.23 dB** |
| Voice left in the music | at most +0.30 dB | −0.12 dB | −0.47 dB |
| Groups where the music got better | | 1 of 4 | 2 of 8 |
| Groups where the voice got better | | 2 of 4 | 2 of 8 |

- **On set 1 the two trainings disagreed.** One gained 0.14 dB in both qualities. The other lost 0.14 dB in the music and 0.11 dB in the voice.
- **On set 2 they agreed.** The music lost 0.34 and 0.13 dB, the voice 0.33 and 0.12 dB.
- **The memory was connected.** The strength of its connection grew from 0 to about 12 during the training. So the new part was trained and not left lying idle. We did not measure how much the decisions really depend on the neighbouring moments.

The songs of both sets were not used in training. But we had used them many times in other tests, so this is a diagnosis, not an independent exam.

The bars in panel 5 are the real values of the eight groups. One group lost about 1 dB and makes up more than half of the average loss. Without it the music would still have lost 0.11 dB, which is only just harm. This last calculation is ours, made for this page. It was not part of the test.

## 5. Why did it not work?

**We do not know.** What the run shows and what it does not:

- **The new part was not left unconnected.** See above. How much it changed the decisions is open.
- **Less voice left and worse quality can go together.** SI-SDR punishes every kind of damage: voice that stays, music that disappears, and distortion. "Voice left" hears only the first. The run does not tell which damage grew.
- **One hint, not a proof.** With memory, the error on the real training songs ended about a fifth lower than without it. On set 1, whose songs were not in the training, it ended about 5 % higher in one pair and about 1 % lower in the other. The first pair looks like a weak form of [story 3](03_iron.md), the second does not. A network that is given more to look at may also learn more by heart. We did not test whether that happened here.

## 6. What we changed

- The network without memory stayed.
- The two controls were not trained. That saved about 4.5 hours, which is what the plan was made for: the expensive question comes only after the cheap one.
- We learned to time a test with the real number of networks. We had expected 4 to 4.5 hours, and it took 5.7. Our trial had timed the scoring with fewer networks than the real run used.

## 7. Use it in your own work

These are our recommendations. The controls of point 3 were planned here but not trained.

1. **Start a new part at zero.** Then the old network is the exact starting point. You can also check your code: with the new part switched off, the training must repeat the old one bit for bit. Ours did over 200 steps.
2. **Check that the new part is used** before you explain a result. Unused and harmful are two different failures. We checked only that its connection grew. A stronger check: shuffle the notes and see how much the output changes.
3. **Prepare the controls before you see a gain:** one with the same size but no memory, one with the same number of extra weights elsewhere.
4. **Run in stages.** Train the controls only if there is something to explain.
5. **Write down which number may veto.** With "voice left" alone, this would have looked like a success.
6. **Use at least two random starts.** With one start, set 1 would have shown a small gain or a small loss, depending on luck.
7. **Look at the groups, not only at the average.** Here one group carries more than half of the loss.

## 8. Limits

- One design, one training recipe, one budget and two random starts. **This does not show that memory cannot help.** Longer windows, finer notes or other kinds of memory were not part of this test.
- Because the controls were not trained, we cannot say whether the memory did the harm or simply the extra size.
- The songs are mixes that we made from real voices and our own accompaniments.

## 9. Where the numbers come from

They come from the journal of Snip and its result files and were checked against them. The journal and the code are closed, so a reader cannot check them here.

In panel 3, "strength of the link" is the size (the norm) of the connection between the memory and the network. In panel 4 the numbers are the quality of the music.

Page of the experiment: [A small memory of the last moments](../../snip/tempctx-001/README.md).
