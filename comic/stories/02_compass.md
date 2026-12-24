# 2. The Compass That Points at Itself

![Comic in seven panels: of 40 saved copies of a program, copy 5 makes the least error, but on other songs it leaves more voice in the music than the last copy. The error adds up mistakes and does not say which kind.](02_compass.svg)

---

# The full explanation

**In short.** We trained a voice-removal network and kept 40 copies from the way. The copy with the lowest error on held-out songs came early. We expected it to separate better than the last one. It separated worse: it left about 0.8 dB more voice in the music. The error we chose by was not the thing we wanted.

**What you can reuse:** a fair way to test early stopping, a small example of how an error and a goal can disagree, and a rule for choosing between saved copies of a model.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. This story needs only one idea.

A program of this kind cuts the sound into small cells: one frequency at one moment. For each cell it estimates the share of the voice, a number between 0 and 1. All these numbers together are called a mask.

During training the network makes its mask more and more like the true one. At some point it usually begins to learn its training songs too well. The error on those songs keeps falling, but the error on other songs rises again. This is called overfitting.

We saw exactly this. A common remedy is early stopping: keep the copy from the moment when the error on other songs was lowest. It costs nothing, because the copies already exist.

## 2. What we tested

1. **Copies.** The training was saved at 40 evenly spaced moments.
2. **Choice.** Each copy was tested on held-out songs, which the network does not learn from. We did this for two trainings with different random starts and took the moment with the lowest average error. It was copy 5.
3. **Opponent.** The last copy, number 40, of the same training. The only difference between the two is when the training stopped.
4. **Exam.** Both copies separated songs that had played no part in the choice. This time we compared the finished sound with the true voice and the true music.

Copy 5 had a 7.2 % lower error on the held-out songs. That number is flattering: the copy was picked because it was low there. So it does not count as evidence. Only the exam does.

## 3. How the exam was marked

We measured three things, always as copy 5 minus copy 40 on the same mix:

- **Quality of the music** and **quality of the voice**, as SI-SDR. It says how close a separated sound is to the true one. Higher is better.
- **Voice left in the music.** Lower is better.

There were two sets with 8 groups each. In set 1 each group is one singer with a new accompaniment. In set 2 another voice sings over the accompaniments. Excerpts were averaged inside a group first, then the groups were averaged, so that no singer counts twice.

The limits were fixed before the exam. The music had to gain at least 0.15 dB on set 1 and lose nothing on set 2. The voice quality could not fall, and the voice left could not rise. No single group could get worse by more than 0.5 dB in any of the three.

## 4. What happened

| Copy 5 against copy 40 | Needed | Set 1 | Set 2 |
|---|---:|---:|---:|
| Quality of the music | at least +0.15 / 0 dB | −0.08 dB | −0.11 dB |
| Quality of the voice | at least 0 dB | −0.07 dB | −0.11 dB |
| Voice left in the music | at most 0 dB | **+0.86 dB** | **+0.76 dB** |
| Groups with over 0.5 dB more voice left | 0 | 5 of 8 | 5 of 8 |

These songs played no part in training the network or in choosing copy 5. But they were not untouched: we had used them in earlier tests.

Copy 5 missed every average limit on both sets. In the worst group it left 1.67 dB more voice.

Two more observations. They did not count for the verdict:

- **The other training** told the same story. Its copy 5 left 0.68 and 0.76 dB more voice than our copy 40.
- **The songs that had chosen copy 5** did not agree with their own choice. On them, at equal loudness of voice and music, both qualities rose a little (+0.09 and +0.07 dB), but the voice left rose by 0.68 dB.

## 5. Why did the lower error not help?

**What is certain:** the error and the goal are two different quantities, and here they pointed in different directions.

The error of the mask is a sum over all cells. For each cell it takes the distance between the estimated and the true share and squares it. It does not ask in which direction the estimate was wrong:

- too low, and voice stays in the music;
- too high, and music disappears with the voice.

"Voice left" listens only to the first kind. So the error can fall while the voice left rises. Here is an **invented example** with four cells of equal loudness. The first two are pure voice, the last two pure music.

| | Estimated voice share | Squared error, all cells | Voice left in the music |
|---|---|---:|---:|
| True mask | 1, 1, 0, 0 | 0 | 0 |
| Model A | 0.8, 0.8, 0.2, 0.2 | **0.16** | 0.08 |
| Model B | 0.95, 0.95, 0.4, 0.2 | 0.205 | **0.005** |

Model A wins by error. Model B leaves far less voice. Which one is better depends on what you need, and the error does not know it.

**What we do not know:** whether this is what happened inside our copies. The example shows that such a split is possible, not that it is the cause. We compared two moments of one training, 5 and 40, and did not measure the sound at the moments between them.

## 6. What we changed

- Copy 40 stayed.
- We had planned a second exam on completely new songs. It was not needed. Those songs were not spent on a candidate that had already failed.
- A lower error on the mask is no longer enough to choose a model. The finished sound has to be tested as well.

The main run of the exam took 2 h 6 min. No training was needed.

## 7. Use it in your own work

1. **Choose by what you want to have.** If you need clean sound, measure sound. A training error is a hint.
2. **If the real measure is slow,** use the error to make a short list, and the real measure to choose from it.
3. **Test the choice on data that did not make it.** The lowest of 40 numbers is low partly by luck.
4. **Split your measure by kind of mistake.** One number hides which side got worse. Here both qualities changed by about 0.1 dB, while the voice left changed by 0.8 dB.
5. **Set a limit for every group,** not only for the average.
6. **Keep a sealed set for the winner.** Do not open it for a candidate that fails the first exam.

## 8. Limits

- One network, one way of training, two random starts, one rule for choosing the copy.
- This does not show that early stopping is a bad idea. Another rule, for example one based on the finished sound, was not tested.
- The exam songs were new to this choice, but we had used them before in other tests. The second, sealed exam was meant to close this gap.
- The mixes were made by us from real voices and our own accompaniments. Songs from a studio may behave differently.

## 9. Where the numbers come from

They come from the journal of Snip and were checked against it. The journal and the code are closed, so a reader cannot check them here. The example in section 5 is invented and can be checked with a pencil.

In panel 5 all mistakes have the same size, so that they can be counted. The real error squares each mistake, so a large one weighs more.

In the comic, "error 93" and "error 100" are our own conversion: the error of copy 40 is set to 100, and copy 5 is 7.2 % lower.

Page of the experiment: [Stop training early](../../snip/earlystop-001/README.md).
