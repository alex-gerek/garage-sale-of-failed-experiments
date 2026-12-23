# What the failures have in common

These patterns are our own reading of the 119 records. Each one lists experiments that show it. They describe what happened here, not general laws.

## 1. A good average can hide a damaged song

Several changes passed the limits for the averages and were still refused, because single songs or groups broke their own limits.

- [Stereo correction](snip/stereoout-001/README.md): all averages better, three songs with up to 2.14 dB more voice left
- [Wider network](snip/wide-001/README.md) and [mixed-song training](snip/remixsel-001/README.md): one song broke the limit both times
- [One sealed test](snip/clean-pool-001-test/README.md): eight of nine limits met

**In practice:** set a limit for the worst song before the run, not only a target for the average.

## 2. A better score on the way is not a better result

The model's own error, its ranking of cells or its training loss improved, and the sound did not.

- [Early stopping](snip/earlystop-001/README.md), [whitened inputs](snip/whiten-001/README.md), [logistic correction](snip/stage1-015/README.md), [neighbouring moments](snip/timebin-001/README.md)

**In practice:** measure the finished output as early as possible.

## 3. Less of one error often meant more of the other

Taking more voice out of the music put more music into the voice.

- [Capped background](snip/bgcap-001/README.md), [second pass](snip/secondpass-001/README.md), [harmonic fill](snip/hfmix-001/README.md) and its [softer version](snip/softfill-001/README.md)
- [Cutting the voice by its pitch](pharmakon/hybrid-comb-cut/README.md), where every setting traded one against the other on the development songs

**In practice:** always read both outputs. A new threshold usually moves along the curve; it takes new information to leave it.

## 4. A wrong cut costs more than a right cut gains

- [Whispers in the drums](pharmakon/whisper-out-of-drums/README.md), [deciding when the voice sings](pharmakon/voicing-detector/README.md), [protecting bass notes](pharmakon/kick-gate-tracked-bass/README.md)

**In practice:** a detector that is right most of the time may still do harm. Doing nothing is a serious opponent.

## 5. The test can be the thing that fails

- [A screen nothing could pass](snip/screencal-001/README.md) had already judged three ideas.
- [A motion feature](snip/comod-001/README.md) scored 0.96 on pure noise.
- [An estimator that passed its test](periodic-table/leak-002/README.md) looked exactly where real leakage is not.
- [A beat cue](periodic-table/bands-001/README.md) had learned the habits of the signal generator.

**In practice:** first show the test a case that must pass and a case that must fail.

## 6. What works on clean or artificial sound may not survive the real thing

- [The metrical ladder on live music](periodic-table/live-001/README.md), [kicks by falling pitch](pharmakon/kick-pitch-sweep/README.md), [candidates against a listener](periodic-table/tapping-001/README.md)

**In practice:** treat synthetic success as permission to test, not as a result.

## 7. A method can learn from its own mistakes, in the bad sense

- [The background that learned the signal](blind-signal-discovery/adaptive-contamination/README.md) raised its own threshold until later signals were missed.
- [Similar frames as background](snip/stage1-002/README.md) put the voice into the background of the voice.

**In practice:** keep what you are looking for out of what you learn from.

## 8. Silence is not success

- [Refusing suspicious blocks](blind-signal-discovery/tail-quarantine/README.md) gave no alarms because nothing was being watched.
- [A fresh background](blind-signal-discovery/background-age-limit/README.md) was available again and still found none of the late signals.

**In practice:** report how much was actually examined next to every "no alarms".

## 9. Test the idea with perfect information first

- [A dictionary of the accompaniment](snip/ceiling-001-nmf/README.md) left more voice than Snip even when it was learned from the true instrumental. The realistic version was never built.
- [True pitch on top of Snip](snip/ceiling-002-harmonic/README.md) showed the size of the gain and its cost in advance.
- [Natural gradient](snip/natgrad-001/README.md) and [the reading step](snip/tfread-001/README.md) stopped before the expensive part.

**In practice:** if the perfect version loses, stop. If it wins, the realistic version still has to be tested.

## 10. Too few cases is an answer too

- [The guard for wide voices](snip/guard-001/README.md) and [drums in the vocals](snip/drumleak-001/README.md) could not be decided.

**In practice:** count the usable cases before fixing the plan, and do not read "undecided" as "no".
