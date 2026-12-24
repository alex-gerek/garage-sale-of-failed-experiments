# 3. The Very Good Iron

![Comic in seven panels: an iron makes all the hints a program listens to equally loud. On the songs it learns from the error falls by 11 to 12 %. On new songs it is 30 to 32 % higher, and higher at every check.](03_iron.svg)

---

# The full explanation

**In short.** Many inputs of our network repeat each other. We removed the repeats and gave everything that was left the same strength, a step known as whitening. Nothing else changed. The network then learned its training songs better: 11 to 12 % less error. On new songs the error was 30 to 32 % higher. It was higher at every check, from the first one on.

**What you can reuse:** the whitening step with its formula, a check that finds this kind of failure early, and a small example that shows how whitening can blow up a tiny difference.

## 1. The problem

Snip is our stem splitter: a small, proud neural network that takes a song apart into voice and music. How it is built stays behind the door. This story needs only its input.

For every moment of a song the network receives a long list of numbers that describe the sound. In the comic they are the hints. They are very uneven:

- **Many say almost the same.** If one frequency is loud, its neighbour is usually loud too.
- **A few patterns carry nearly everything.** We measured how many independent directions the inputs really use, weighted by their strength. It was about 5.5 % of what the length of the list would allow.

Training on such inputs can be slow in principle. The steps that fit the strong directions are far too small for the weak ones. An earlier study of ours had found this unevenness, and we wanted to know whether it holds the network back.

## 2. What whitening does

Whitening is one fixed multiplication, applied to the inputs before the network sees them.

1. Compute the covariance *C* of the inputs over the training songs. It says how strongly each input varies and which inputs move together.
2. Split it into independent directions, each with its own variance λ (the eigenvalues of *C*).
3. Divide every direction by the square root of its variance, with a small floor ε: multiply by 1 / √(λ + ε). We used ε = 0.001.
4. Turn the result back to the original axes, so that every input stays as close as possible to the one it was. This version is called ZCA.

After this step a direction has the variance λ / (λ + ε). For almost all directions this is close to 1. The strong ones become weaker, the weak ones stronger, and the repeats are gone. In our case the share of directions in real use rose from 5.5 % to 99.6 %.

## 3. The test

- **Only the input changed.** The network, the training recipe, the number of steps, the order of the data and the random starts stayed the same.
- **The map came from the training songs only.** The new songs were ironed with the same finished map.
- **Two random starts.** Each ironed training had a plain partner with the same start.
- **The limits were fixed before the run.** At least 3 % less error on new songs in both pairs would have been a candidate. At least 3 % more in both pairs meant harm. For comparison: the two plain trainings differed from each other by 2.1 %.
- **An iron that does nothing.** We checked that a map which should change nothing leaves the inputs identical, bit for bit. Separately, we checked that our code repeats the old plain training exactly up to the first check. Both held, so a slip in the code is an unlikely explanation for the result.

The error is a weighted squared error of the mask, the network's estimate of how much of each small cell of sound is voice.

## 4. What happened

Ironed against plain, at the end of the training:

| Error on | Needed | Start 1 | Start 2 |
|---|---:|---:|---:|
| New songs | at least 3 % lower | **+31.8 %** | **+29.8 %** |
| New songs, second set (recordings of studio singers) | at most 3 % higher | +26.3 % | +34.6 % |
| Training songs | – | −11.2 % | −12.3 % |
| Training songs, second set (studio singers) | – | −21.5 % | −21.9 % |

The verdict was harm, by about ten times the limit.

The curves in panel 5 are measured, the average of the two pairs. We looked at the error 41 times. At the start both networks were equal, because they had not learned anything yet. At all 40 later checks the ironed network was better on its training songs and worse on new ones.

**Would it have helped to stop earlier?** No. The ironed network reached its own best point on new songs earlier than the plain one. Best against best, it was still 26.9 % and 24.2 % worse.

## 5. Why did it not work?

**What is certain:** ironing helped the network to fit what it saw, and what it learned this way did not carry over to new songs. The gap was there from the first check. So this is not a case of training too long.

**Our guess, not tested:** a direction with almost no variance may be only a small accident of the recordings at hand: a noise, a room, one singer's habit. As long as it is weak, it stays quiet. Whitening does not know what is useful. It knows only what is weak, and it makes the weak loud.

Here is an **invented example** that you can check with a calculator. Two inputs carry the same signal plus a tiny difference between them. Each has the variance 1, and their correlation is 0.99.

| Direction | Variance before | Multiplied by | Variance after |
|---|---:|---:|---:|
| What they share | 1.99 | 0.71 | 1.00 |
| How they differ | 0.01 | 9.53 | 0.91 |

Before, the shared part was 199 times stronger than the difference. Afterwards they are nearly equal. If the difference carries meaning, this is a gift to the network. If it is noise, the network now hears noise as loudly as the signal.

**What we do not know:**

- which inputs the network came to use more. We did not measure it;
- whether another learning rate would have changed the result. Ours was tuned for plain inputs and was not tuned again;
- what a larger floor ε would do. It would lift the weak directions less, but it also changes the overall scale of the inputs. We did not try it.

## 6. What we changed

Nothing. The plain inputs stayed. We did not search for a better ε: the result was clear for this form, and other questions were more urgent. That was a decision about time, not a proof that no setting works.

The run took 43 minutes, including both trainings.

## 7. Use it in your own work

1. **Log the error on unseen data from the first check,** beside the training error. Here the first check already showed the direction of the final result.
2. **A better training error is not good news by itself.** It says that the network fits better, not that it understands more.
3. **Before you whiten, look at the weak directions.** Ask what they contain. If you cannot say, do not make them loud.
4. **Uneven inputs are not automatically a fault.** Strength can carry information: what is weak may be weak for a good reason.
5. **Test your new step in a version that does nothing,** and check that you can repeat the old result. If either fails, find out why before you test the real one.
6. **Compare pairs with the same random start,** and set the limit wider than the difference between two starts.

Points 3 and 4 are our own conclusions. This run did not test them.

## 8. Limits

- One network, one map, one ε, one learning rate and two random starts.
- The songs are mixes that we made from real voices and our own accompaniments.
- We measured the error of the mask and did not separate any songs with the ironed network. [Story 2](02_compass.md) shows why these are two different things.
- The new songs were not used for training or for the map, but we had used them before in other tests.
- This does not show that whitening is a bad idea. It is a known method. It harmed here, in this form.

## 9. Where the numbers come from

They come from the journal of Snip and its result files and were checked against them. The journal and the code are closed, so a reader cannot check them here. The example in section 5 is invented and can be checked with a calculator.

The number of directions in real use is the exponential of the entropy of the eigenvalues, each divided by their sum. In the comic, "100" is always the plain partner at the same moment of the training.

Pages of the steps: [whitening the inputs](../../snip/whiten-001/README.md), and the study before it, [natural-gradient training](../../snip/natgrad-001/README.md).
