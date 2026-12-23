[Index](../../INDEX.md) / PHARMAKON / What makes a voice a voice

# Harmonics that move together

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | no gain | 2026-11-24 | `coherent-fm` |

## What was tried

Keep only the pitch movement shared by all harmonics.

## What happened

It removed the false movement of synths (16 to 3 % of frames), but also most of the voice's own (51 to 17 %). The detector did not improve (0.902 to 0.901).

## What it taught us

A cleaner measurement is not always a more useful one.

## What stays open

Snip later tested the idea in another form, comod-001 and gmix-001.

## Related experiments

- [Common motion of the harmonics, first version](../../snip/comod-001/README.md): no answer
- [Common motion with the pitch taken from the mix](../../snip/gmix-001/README.md): did not work

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 2
- Source: PHARMAKON, voice research notes (never under version control)
- Terms: [glossary](../../docs/GLOSSARY.md)
