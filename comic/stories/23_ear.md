# 23. The Borrowed Ear

![Comic in seven panels: a new meter works, but only if somebody tells it where the voice is. In a real song it has to borrow the ear of another program, and that ear often says "voice" where our reference finds none. A better ear helps, but only a little.](23_ear.svg)

---

# The full explanation

**In short.** In [story 21](21_meter.md) a meter fell in love with noise. The next meter passed that test. But it could not work alone. It had to be told which note the voice was singing. In our first tests the answer came from the clean voice. In a real song there is only the mix, so another program had to listen for the voice there. With this borrowed ear, the result did not get better on average. Then we lent it a better ear, one that could hear the voice alone. Now it helped in 14 of 16 groups of songs, but it removed only about 1 % of the remaining error. We had asked for 5 %.

**What you can reuse:** a way to find out how much a chain depends on one of its links, and a reason to test the whole chain early.

## 1. The problem

[Snip](../../README.md#what-is-snip) is our closed stem splitter: it takes a song apart into voice and music. It already works, and it still makes mistakes. We wanted to know whether a hand-made clue could correct some of them.

The clue is the one from story 21: when a voice moves up or down, all its tones move together. So a small piece of sound that moves with the voice perhaps belongs to the voice.

To ask "does this move with the voice?" one must know how the voice moves. **The clue stands on another clue.** In the test where the new meter did well, we had taken the pitch from the clean voice, a track that exists only in our laboratory. Somebody who wants to split a song does not have it. If they had it, they would not need a splitter.

## 2. The first ear: listening to the mix

So a second program had to find the pitch of the voice in the whole mix, with drums, guitars and all. We built the chain:

1. The ear says: here is a voice, and it sings this note.
2. The meter and two simpler clues of the same family use this answer.
3. A small table learns from other songs what the clues say about the mistakes of our splitter, and corrects them.

The songs were in 16 groups of related songs. The table was always tested on a group from which it had learned nothing.

The bar was fixed before the run. The chain had to remove at least 5 % of the remaining error, on average, and to help in most groups. A control had to fail: the same clues, but taken from another place in the song.

**Result:** the remaining error did not get smaller. It grew by 0.3 %.

How good was the ear? We compared it with a reference: the same kind of ear, but listening to the clean voice. In **54 of 100** moments where the ear in the mix said "voice", the reference found no sung note. And where it did find one, it was not always the same note.

This does not mean that the ear was wrong 54 times. The reference makes mistakes too. A breathy or very soft voice has hardly a pitch, and then the reference is silent although somebody sings. But it shows how far apart the two answers were.

## 3. The obvious explanation, and why we crossed it out

"The ear is the problem." This stood in our first report. It sounded right, and we had a number for it.

The consultant objected: we had measured that the ear was poor. We had not measured that the poor ear was the *reason*. Perhaps the meter could be read in too few places. Perhaps the table was too coarse. To know it, one must change **only the ear** and leave everything else as it is.

So we withdrew the sentence and made a second experiment.

## 4. The second ear: listening to the clean voice

We replaced one link. The pitch of the voice, and the decision where there is a voice at all, now came from the clean voice. The songs, the meter, the table and the rules stayed the same. Before anything else, the run had to give exactly the old numbers with the old ear. It did.

| | Ear in the mix | Ear on the clean voice | Needed |
|---|---:|---:|---:|
| Change of the remaining error | 0.3 % more | **0.9 % less** | 5 % less |
| Helped on average? | no | yes, in 14 of 16 groups | |

So the better ear did make a difference. And it was not enough. Even with an answer that a real user can never have, the chain stayed far below the bar.

## 5. What we know and what we do not

- **We know:** this better ear, in this chain, turned a small loss into a small gain.
- **We know:** it did not carry the chain over the bar.
- **We do not know** which link holds it back now. The meter could be read in fewer than 1 in 100 places. The table was simple. The better ear is not perfect either.
- **We do not know** how much came from better notes and how much from knowing better *where* somebody sings. We had replaced both at once.
- **This is not a limit for the idea.** It is one table and one chain.

## 6. Why chains are difficult

A small example with invented numbers. Three programs work one after the other. Each is right 8 times out of 10. If their mistakes have nothing to do with each other, all three are right at the same time in

`0.8 · 0.8 · 0.8 = 0.51`

about half of all cases. Each link looks good alone. In a real chain the mistakes often come together, and then this simple sum does not hold. But it shows why a good clue in the laboratory can be a weak one at the end of a chain.

## 7. What we decided

- The chain did not go into Snip.
- We did not turn the knobs of the ear until it fitted. The rule was: this version passes, or it does not.
- We kept the better ear only as a measuring instrument. It uses the clean voice, so it can never be part of a product.

## 8. Use it in your own work

These are our recommendations.

1. **Write down what your clue needs to know,** and who will tell it on the day of use. If the answer comes from the laboratory, the test is a test of the laboratory.
2. **Test the whole chain early,** even in a rough form. A good link says little about the chain.
3. **Replace one link by the best answer you can get.** If the result hardly changes, do not spend months on this link alone. If it changes a lot, you know where to work.
4. **Change only one thing,** and first show that the old version still gives the old numbers.
5. **"This part is poor" and "this part is the reason" are two sentences.** The second needs its own experiment.
6. **Ask two questions about a gain:** is it there in most groups, and is it large enough? Ours passed the first and failed the second.
7. **Fix the size you need before you look.** After the run, 14 of 16 looks like a success.

## 9. Limits

- One pool of songs, one version of our splitter, one table. The songs had also been used to train the splitter. This was a first filter, not a test of a finished product.
- All shares are shares of one particular measure of the remaining error. 1 % less of it does not say what one would hear.
- The 54 of 100 are relative to our reference and not to the truth.
- "Helped in 14 of 16 groups" is a count. We did not plan it as a proof against chance.

## 10. Where the numbers come from

They are on the pages of the two experiments and were checked against the journal of Snip. The journal and the code are closed, so a reader cannot check them here.

The numbers in panels 5 and 6 are measured, except the example with 8 out of 10. The other panels are drawings.

Pages of the experiments: [Common motion with the pitch taken from the mix](../../snip/gmix-001/README.md) and [The same chain with a reference pitch](../../snip/gmix-002/README.md). In our open project PHARMAKON we had met the same difficulty before: [Harmonics that move together](../../pharmakon/coherent-fm/README.md).
