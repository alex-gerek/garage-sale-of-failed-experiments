# Glossary

## Measures

- **dB (decibel).** A measure of ratio. Here 6 dB is about twice the amplitude.
- **SI-SDR.** How close a separated sound is to the true one, in dB. Higher is better.
- **Voice left.** How loud the voice still is in the instrumental, in dB. Lower is better: -20 dB is cleaner than -10 dB.
- **Music in the vocals.** How loud the accompaniment still is in the separated voice, in dB. Lower is better.
- **AUC.** How well a cue sorts two groups. 0.5 is a coin toss, 1.0 is perfect.
- **Rank correlation.** Whether two lists have the same order. 1 is the same order, 0 is no relation.
- **Relative gain.** The share of the remaining error that a correction removes.
- **False alarm.** The detector reports something where there is nothing.

## Sound and separation

- **Mix, stem.** The finished song, and one of its parts such as vocals, drums, bass or other.
- **Instrumental.** The music without the voice.
- **Frame, band, cell.** A short moment, a range of frequencies, and one frequency at one moment.
- **Mask.** A number between 0 and 1 for each cell: how much of it goes to the voice.
- **Harmonics.** The evenly spaced frequencies of one sung or played note.
- **Voiced.** A moment where the voice has a pitch, as in a vowel.
- **Crossover.** The frequency where one method hands over to another.
- **808.** A long, deep drum-machine kick that sounds like a bass note.
- **Low-rank.** Built from a few repeating patterns.
- **Nomination.** In Blind Signal Discovery, a place marked as worth a look.

## How experiments are run

- **Bar, gate, limit.** A number fixed before the run that decides the outcome.
- **Development, validation, held-out data.** Data for building a method, for checking it, and data the method has not learned from.
- **Sealed test.** Data opened once, after everything is frozen.
- **Frozen.** Not changed any more before the test.
- **Group.** All recordings of one singer or band, so that one artist does not count many times.
- **Screen.** A cheap test that decides whether an expensive one is worth running.
- **Control.** A case whose right answer is known.
- **Perfect information (oracle).** Giving the method the true answer for one part, to see how much could be gained.
- **Seed.** The number that starts a random process. Another seed gives another equally valid run.

## Names used in Snip

- **Snip.** Our stem splitter: a small, proud neural network that takes a song apart into voice and music. It is a closed project.
- **Set A, set B.** Two early test sets: one live voice over the music of other songs, and generated songs with their own voices.
- **Working model, working mask.** The small model that Snip used at the time of the experiment, and its result.
- **Step names such as `remix-001`.** If a step has no page here, it did not fail or was only a measurement. Snip's own journal is closed.
