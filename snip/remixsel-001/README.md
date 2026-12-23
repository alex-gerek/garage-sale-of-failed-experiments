[Index](../../INDEX.md) / Snip / Models and training

# Training on voices over other songs

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | not eligible | 2026-12-11 | `remixsel-001` |

## What was tried

Mix voices with instrumentals from other songs for training, then test the result as a product.

## What happened

All set averages passed (+0.27 dB), but one song got 0.553 dB more music in the vocals against a limit of 0.5 dB.

## What it taught us

The training gain was real on development data and still not safe for every song.

## What stays open

The cause in that song was located but not explained.

## Related experiments

- [A network four times wider](../../snip/wide-001/README.md): helped, but not safely

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
