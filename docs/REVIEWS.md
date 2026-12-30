# Reviews by the consultant

Reviews 1 and 2 were made while the records of Snip were still part of this archive. They have since been taken out, because Snip is closed.

## Review 14, 2026-12-30: twelve new failures of Snip

**Scope.** Codex compared the texts of twelve new pages with the closed records and looked for anything that says too much about a closed product. Nothing was committed before this review was closed.

**Result.** Nine remarks, then four in a second look. All accepted.

- **What a page may tell.** Two more records are now told in general words only. One page got a neutral name.
- **Lessons wider than the test.** Four texts said more than was measured. One example: a lower training error had become "the network got better".
- **A missing comparison.** The page about the compressor now says that two orders were compared, and that only the strong setting stays without an answer.
- **An honest frame.** The front page says that some records of the closed projects are left out on purpose.
- **A check that could be skipped.** The new rule against figures on these pages ran only where the private records were present. It now runs always.

## Review 13, 2026-12-30: the lessons, rewritten

**Scope.** Codex compared the new [LESSONS.md](../LESSONS.md) with the linked stories and records.

**Result.** The checked figures and links are right. Five remarks and one of taste, all accepted.

| # | Remark | Answer |
|---|---|---|
| 1 | "Perfect help" is too strong: the note from the clean voice can be wrong too. "One of eight cases" sounds like eight songs | **Accepted.** It is now "the best help", with four strengths on two sets. |
| 2 | "Right most of the time" does not agree with the stories behind it | **Accepted.** The lesson now says what the two methods really did. |
| 3 | The average that improved was the quality of the music, not everything | **Accepted.** |
| 4 | "The same few mistakes" and "often" claim a frequency that this archive cannot show | **Accepted.** |
| 5 | Two pieces of advice from the old page were lost: count the usable cases first, and set the limit for the worst case before the run | **Accepted.** Both are back. |
| 6 | Taste: "the two parts" can be misread | **Accepted.** |

**Second look, same day.** One remark, accepted. Lesson 8 had divided gain and harm between single cuts, and our numbers show only the change of the whole result. It now says only that.

## Review 12, 2026-12-30: stories 23 and 24

**Scope.** Codex read both stories, their panels, records and code, and ran the check program of story 24.

**Result.** Story 23: no blocking remark. Story 24: three remarks, all accepted.

| # | Remark | Answer |
|---|---|---|
| 1 | "What the program looked at" is not what the first row measures, and it was measured with another filter than the second row | **Accepted.** The row is now called "kick and low part", and all rows use the same measure. The numbers changed a little: 18, 12 and 0 instead of 17, 13 and 0. |
| 2 | The hole at the seam is real, but it was not shown to be the reason for the loss. The original record names another suspect | **Accepted, and tested.** A control moves the whole bass by the same step. None of the 30 pieces loses 0.1 dB or more, also not the worst one. So with these steps, in these pieces, the loss comes from leaving the high part behind. |
| 3 | The later guard is described too strongly, and the newer method is a prototype | **Accepted.** Both are said as they are, with the case in which the guard is skipped. |

**Second look, same day.** Three remarks, all accepted. Our new test had shown that the loss comes from leaving the high part behind, and the story made "the seam" out of it. That is only one of the ways in which this does harm, and the story now says that their shares were not measured. "Nothing gets weaker" became "none loses 0.1 dB or more". And it was the old version without its guard that could not do nothing.

**What we learn as editors.** A plausible reason with a formula is still a suspect. Here one more line of code gave the answer.

## Review 11, 2026-12-30: stories 21 and 22

**Scope.** Codex read both stories, their panels and records, and ran the toy program of story 21. It gave the same numbers.

**Result.** Five remarks, all accepted.

| # | Remark | Answer |
|---|---|---|
| 1 | Story 21: the page does not explain why the still tone passed our first check but gets 0.85 in the toy | **Accepted.** The first check used only low tones. We tested this reason in the toy: if only the 5 lowest tones of the still sound are scored, it gets 0.05 instead of 0.85. The table has a new column. |
| 2 | Story 21: "it did not measure the sound" is too broad, because the meter could react to a sound | **Accepted.** The page now says that our own steps alone could make the high score. |
| 3 | Story 22: related speeds do not prove that the program heard the music rightly | **Accepted.** Text and panel 6 speak of related levels, and of one listener who chose slower ones. |
| 4 | Story 22: a later ladder reached 6 of 13 and is not mentioned | **Accepted.** It is named and linked, with the reason why it was not adopted. |
| 5 | Story 22: "half of all cases" needs its assumption | **Accepted.** |

**Second look, same day.** Three small remarks and one of taste, all accepted. The table of the toy now says that the sound stays the same and only fewer tones are scored. A box in panel 6 of story 21 still claimed the whole score for our own steps. The "half of the time" in story 22 also needs two tracks that are independent of each other. And the misses are "about" twice, three times or half the speed.

**What we learn as editors.** When a toy and the original disagree, the reason belongs on the page. Often it can be tested in a minute.

## Review 10, 2026-12-27: stories 17 to 20 and volume 2 of the book

**Scope.** Codex read the four stories, their panels and records, `tools/book.py`, and the trial files of volume 2.

**Result.** Eight remarks, all accepted. The numbers of story 18 that were computed for its page were confirmed.

| # | Remark | Answer |
|---|---|---|
| 1 | Story 17: the single values for nine groups are measurements of a closed product | **Accepted.** The story gives the outcome for each group and no sizes. Some other new values were also taken out. The two shares in panel 3 stay: they were already on the page of the experiment and belong to an early version. |
| 2 | Story 17: "a problem of voices in general" is wider than a comparison in 18 songs | **Accepted.** The text and the lesson of `stage1-010` now speak of these songs only. |
| 3 | Story 18: the data do not show for which songs equal loudness works | **Accepted.** The page now states the two gaps for this set at this level. |
| 4 | Story 19: the single correlations and two differences are measurements of a closed product | **Accepted.** They are gone, and panel 5 is a sketch. The middle value of the first set stays, because it was already public. |
| 5 | Story 19: "it slips in elsewhere" was not measured, and the cause is open | **Accepted.** Text and panel 6 say that the pattern differed and overlapped with the notes of the singer, and that the cause is not known. |
| 6 | Story 20: a later replay found 3 of 10 and not 5, and corrected the old explanation | **Accepted.** This was the most important remark: the lead had missed the replay. Story, panel 5 and the page of the experiment now show both numbers. The replay also gave the story a new lesson. |
| 7 | Story 20: that the noise had changed in Hanford is not known, and 1 in 46 does not prove the cause of the measured 2.17 % | **Accepted.** Both are now said as they are. |
| 8 | Volume 2: the foreword says that only the original records are outside the book | **Accepted.** The stories of Volume One are outside as well, and it says so. |

**What we learn as editors.** Before a story says that something was never computed again, search the records for a later run.

## Review 9, 2026-12-26: stories 15 and 16

Done by the consultant before publication, against the records, the run summaries and the code of the generator. All seven remarks were accepted.

- **Story 16 said that the gain was gone.** That is true for the best scores. The weaker of the two methods still improved, from 90.7 to 95.7 %. This stood only among the limits. Now it is in the short version, next to the table and in the picture.
- **Story 16, the pieces:** the three rows do not score the same number of pieces. The text and the picture now give the numbers.
- **Story 16, chance:** "far beyond chance" was too strong for pieces that are relatives of each other. How the test pieces were kept apart from the training is explained better.
- **Story 15 made a doubled amount of voice out of 2.9 dB.** It is a difference between two middle values, and the page now says so.
- **Story 15, the reason:** that loud pieces spoiled the result is a suspicion which was not tested. The song test was about voice and instruments, not only synthesizers.
- Numbers, the cause in the test tone, closed parts of Snip and reading without colour: no fault found.

## Review 8, 2026-12-26: stories 13 and 14

Done by the consultant before publication, against the records, the stored results and the source project. All six remarks were accepted.

- **Story 13 read a weighted number as 100 real trials.** The page now explains what "63 of 100" stands for. In the song where the ranking was reversed, the voice *tended* to vary less than the music. The lesson in the catalogue is corrected as well.
- **Story 13, the cause:** copied choruses cannot explain the weak result with the live voice. The other reasons were not separated, and the page says so.
- **Story 14 said that the noise had changed.** The alarms show only that the bar no longer fitted. A change is likely, alarms in clusters are possible too. The page and the picture now call it a suspicion.
- **Story 14, the rules:** the rule on alarms was made for the known recordings and had a second half that the report had passed over. The box did not break it. The reason against the new version is another rule, on signals with a rising pitch.
- **Story 14, the audit:** what it changed is described correctly, and the program of the comparison is linked.
- Numbers, the split by recording, closed parts of Snip and reading without colour: no fault found.

## Review 7, 2026-12-25: stories 11 and 12, and the book

Done by the consultant before publication, against the records, the stored results and the finished files. All nine remarks were accepted, one of them in part.

- **Story 11 said that music is not made of a few patterns.** We had counted the patterns in the part that the sieve called music, not in the true music. The text and the picture now say so. "With the answer" is replaced by what really happened: the sieve learned its patterns from the true music and still had to take the mix apart.
- **Story 12 called a peak a note.** The peak was at 2,094 hertz and the note C7 is at 2,093. That makes the note a suspect and proves nothing about these songs. The title, two panels, the text and the catalogue are corrected. The former title was "The Fault That Was C7".
- **Story 12, the test in real songs:** the table and the picture now say that the faults were added by us.
- **Story 12, the second meter:** a step was missing in the recipe, the comparison with a running median over one octave. The consultant also wrote that the meter is off by default in the version we cite. The notes say so, but the code of that version switches it on in one sound profile and off in the other. The page now says that.
- **The book:** 119 experiments are not 119 plain failures, and the roles are described as in AGENTS. The builder makes the files beside the old ones, tests them and only then replaces them. It stops if a story is missing. Lonely last lines in the PDF now move together with their chapter.
- Numbers, closed parts of Snip, private data, licenses, links and the structure of the e-book: no fault found. The e-book was opened on a PocketBook reader before release: cover, contents, a wide panel, tables and a square code. Not done by anybody yet: a test with epubcheck.
- **Second look, the same day:** the remark on chance in story 12 was too strong for six peaks, two of them from versions of one song. It is narrowed. The foreword of the book now says what can be read without a connection.

## Review 6, 2026-12-25: stories 9 and 10

Done by the consultant before publication, against the records, the stored results and the code. All eight remarks were accepted.

- **Story 10 turned a suspicion into a fact.** That leaked voice sits under the loud drum hits was shown only for leaks that we built ourselves. The page, the picture and the text for the picture now call it a suspicion. The lesson on the page of `leak-002`, already public, had the same fault and is corrected.
- **Story 10, the method:** the mask of the harder test is computed from the true parts and is not that of an ideal splitter. All conditions for passing are named, and the details needed to rebuild the method are added. Passing the first rule would have meant a preliminary place among the tools, not a final one.
- **Story 9:** the poor quality of the music points mainly to lost music; the test did not separate the two faults. The arithmetic of the product explains the voice that stayed, not the lower quality of the music.
- **Story 9, the picture:** bass and drums are now clearly an example, also in the text for the picture and on the page of the experiment. The sign between the two clues is a multiplication sign.
- Numbers: recomputed by the consultant, no fault found. No paths, addresses, keys or names in the additions. The consultant did not look at the drawings or run the experiments.

## Review 5, 2026-12-24: stories 7 and 8

Done by the consultant before publication, against the records and the published paper. All twelve remarks were accepted.

- **Story 7 described the calculation wrongly.** The later version does not move the sound that had stayed in the music. It adds an estimate of the missing part. The same sentence stood in story 5, which was already public. Both are corrected.
- **Story 7:** the "true" note is now the reference note, because it is computed from the clean voice and can be wrong. A percentage of decibels is no longer called a share of the effect. The two versions of the test are kept apart.
- **Story 8:** the published strengths of the wave fit our scores but do not explain the miss, and the text now says so. The late group of marks at Virgo is no longer called a sound. "Near the wave" is defined. The false-alarm rate is a target, not a guarantee.
- **Story 8, data credit:** link to the license, what we changed, citation and acknowledgment are added, see [Credits](CREDITS.md).
- Numbers, privacy and the closed parts of Snip: no fault found. The consultant did not run the detector or rebuild the pages.

## Review 4, 2026-12-24: stories 5 and 6

Done by the consultant before publication, against the records and the code. All nine remarks were accepted.

- **Story 6 claimed too much.** It said that all the harm came from cuts at unsung moments. The test shows that these cuts are a major source of harm. It does not divide the whole loss.
- **Story 6, the table of the two halves:** the rows now say exactly where each version cuts, and the text says that the swap was not perfectly clean.
- **Story 6:** the count of 85 % and 30 % now says what was counted. One faulty reference is named. The 52 % belong to a different tracker, not only to a different place. Two kinds of comb are kept apart.
- **Story 5:** the description of the picture named one cause where the run cannot separate two. "The same amount" is now "the same planned amount".
- Numbers, privacy and the closed parts of Snip: no fault found. The consultant did not rebuild the pages or run the code.

## Review 3, 2026-12-24: the four comic stories

**Scope.** Codex compared the text and the panels of stories 1 to 4 with the closed records and recalculated the numbers that were computed for the stories: both curves of story 3 and the bars, shares and errors of story 4. Codex did not run the build and did not listen to recordings.

**Result.** The verdicts and the main numbers hold. Ten remarks: seven accepted, three accepted in part.

| # | Remark | Answer |
|---|---|---|
| 1 | Story 3 gives measurements of Snip's inputs and the exact setting | **Accepted.** Both are out. The method and its formula stay, because they are general knowledge. |
| 2 | Story 4 describes the product and the trial version more closely than needed | **Accepted in part.** The size of the extra part and the content of its input are out. The design of the memory stays: it was rejected, it is not in the product, and without it the page has no value for a researcher. The owner allowed the one sentence that Snip decides moment by moment. |
| 3 | Story 1: "even a feature that removes all the error scores only 0.064" leaves out the control | **Accepted.** The limit now holds for the measured controls only. |
| 4 | Story 3: "as close as possible", "all equally loud" and "no more repeats" are too absolute | **Accepted,** in the text and in the panels. |
| 5 | Story 2, panel 5 counts mistakes, but the real error squares them | **Accepted, with other words.** The panel says that the invented mistakes have equal size, and the page explains the difference. |
| 6 | "New songs" sounds like an untouched exam | **Accepted in part.** The panels now say "other songs" or "songs new to it", and the limit stands beside the results. "Held-out development mixes" stays out of the pictures, because a reader from outside would not understand it. |
| 7 | Story 4: a growing connection does not prove that the memory was used | **Accepted.** Panel and text speak of the link only and say what was not measured. |
| 8 | Story 1: "a fair bar" sounds validated | **Accepted.** The panel says that the bar was chosen after the test. |
| 9 | Story 4: "1.5 seconds before, now and after" can be misread | **Accepted.** |
| 10 | Mark general advice as our own recommendation | **Accepted in part.** Done in stories 3 and 4, where the run did not test every point. In stories 1 and 2 the advice comes from what was done there. |

The bars for the link in story 4 had been rounded by hand. They now show the exact means.

**Second look, same day.** Codex checked the corrections. Seven remarks were resolved. Four points were still open, and all four are accepted:

- Story 1: our correction said that there is "no fixed upper limit". That was wrong. The error is bounded, so the score is bounded too. It now says only that 0.064 is not the limit for every possible control.
- Story 3 still described the inputs of the product in words. That is out.
- The front page and the page of `tempctx-001` still said that the memory was used. They now speak of the connection.
- The comic's own rule about hints did not match `AGENTS.md`. It does now.

## Review 2, 2026-12-23

**Scope.** Codex read the remaining 58 entries marked "Did not work", including later corrections in their records. With review 1, every entry has now been read by the consultant.

**Result.** Ten remarks: nine accepted, one accepted in part. Three verdicts were changed.

| # | Remark | Answer |
|---|---|---|
| 1 | `blind-two-tone`: "needed equal loudness and lucky positions" is contradicted by a later test | **Accepted.** The later exceptions are named and linked. |
| 2 | `stage1-014`: the decisive loss of accuracy is missing, and the verdict is wrong | **Accepted.** The numbers are added. Verdict: "Helped, but not safely". |
| 3 | `vibrato-irregularity`: the main question could not be tested | **Accepted.** Verdict: "No answer". The weak result against played instruments stays on the page. |
| 4 | `natgrad-001`: the title promises a training that never took place, and the verdict should be "No answer" | **Accepted in part.** The title is now a question, and the page says that no model was trained this way. The verdict stays "Did not work": the experiment asked whether a usable version was worth building, and the cheap version missed its fixed threshold in all four deciding cases. |
| 5 | `ladder-002`: a clear gain at a price is "Helped, but not safely" | **Accepted.** The price, false ladders, is now on the page. |
| 6 | `matched-gap2`: "nothing left to split" is too strong | **Accepted.** Single moments often still showed two peaks. The page adds that this count used the true frequencies. |
| 7 | `stage1-017`: one live voice does not stand for all voices | **Accepted.** The wide wording came from the lead's own correction after review 1. |
| 8 | `clean-pool-001-aligncheck`: the conclusion must be limited to this swap | **Accepted.** |
| 9 | `onset-001`: 14 of 16 was against a control, not against the working model | **Accepted.** Both counts are given. |
| 10 | `ctxcorr-001`: the lesson sounds like a proven cause | **Accepted.** It now says only what was measured. |

**What we learn as editors.** Most faults in both reviews were in the lesson, not in the numbers. A lesson is where a true result most easily becomes too wide.

## Review 1, 2026-12-23

**Scope.** Codex read all 46 entries with the verdicts "Helped, but not safely", "Did not hold up" and "No answer", 15 entries marked "Did not work", the ten lessons and both scripts. 58 entries marked "Did not work" were not read.

**Result.** Eight remarks: seven accepted, one accepted in part. No verdict was changed.

| # | Remark | Answer |
|---|---|---|
| 1 | `stage1-003`: the lesson names causes that the test could not separate | **Accepted.** The lesson now says only what was measured. |
| 2 | Lesson 1: "improved every average" is not true for `wide-001` | **Accepted.** On one set the average music in the vocals rose by 0.20 dB. The lesson now speaks of passed limits. |
| 3 | `maskcal-001`: the verdict should be "No answer", because the full product test was not run | **Accepted in part.** The page now says that the test was not run and why. The verdict stays "Did not work": the question was whether stretching the mask helps, and the fitted curves were almost straight lines that changed almost nothing. The product test was left out because its failure was clearly predictable, not because the question was open. |
| 4 | `clean-pool-001-test`: a later success is named without evidence | **Accepted.** The records were attached. They were taken out later, with all of Snip's records, and the page no longer names the success. |
| 5 | `hybrid-comb-cut`: "all settings lay on one curve" is too wide | **Accepted, with other words.** The trade held on the development songs only; on the extra songs both measures improved. The text says so. It does not say that better pitch is the remedy, because `tracker-v2` later showed that the loss came from cutting where nobody sang. |
| 6 | `build.py` keeps adding text to a step after a heading it does not know | **Accepted.** Such a heading now ends the step. Allowed continuations are listed. No copied record changed, so the fault had not done any harm. |
| 7 | `check.py` ignores signs, `open` and `status` | **Accepted.** Signs are compared where our text writes one, and all fields are read. Words such as "rose" and "fell" still need a human reader. |
| 8 | `check.py` misses network paths and `/mnt/` | **Accepted.** Both the check and the cleaning know them now. No copied file contained one. |

**Found by the lead while answering.** The same kind of fault as in remark 1 was looked for in other entries that name a cause. Three lessons were narrowed: `stage1-012`, `stage1-017` and `simplex-variants`. `maskcal-001` was also reworded. The build now stops if a journal mentions a run of an experiment outside the part taken for it, and `tools/test_tools.py` tests the parts that could fail silently.

**Still open at that time.** The entries marked "Did not work" that nobody but the lead had read. See review 2.
