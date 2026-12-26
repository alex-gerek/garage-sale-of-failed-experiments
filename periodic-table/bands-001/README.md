[Index](../../INDEX.md) / Periodic Table of Sound / Finding the beat

# Beat or half-beat from frequency bands

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not hold up** | rejected | 2026-11-12 | `bands-001` |

## What was tried

Split events into low, middle and high bands to tell the beat from its half.

## What happened

The gain shrank from 98.1 against 93.4 % to 95.7 against 95.5 % once the generator's own drum convention was removed.

## What it taught us

The gain of the best score came from the habits of the test generator. Only the weaker of two classifiers still improved without them.

## What stays open

Narrowed to these features, two classifiers and one generator.

## In the comic

[Story 16](../../comic/stories/16_beat.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 9
- Source: Periodic Table of Sound, commit `c63aac6`, `docs/research_journal.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>1 files not copied because of size or type</summary>

They stay in the source project.

- `experiments/2026-11-12_band_split/.gitignore` (0.0 MB)

</details>
