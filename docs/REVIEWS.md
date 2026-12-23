# Reviews by the consultant

Both reviews were made while the records of Snip were still part of this archive. They have since been taken out, because Snip is closed.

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
