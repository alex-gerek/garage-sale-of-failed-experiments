[Index](../../INDEX.md) / PHARMAKON / Track map

# Recognise a kick by its falling pitch

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not hold up** | rejected | November to December 2026 | `kick-pitch-sweep` |

## What was tried

Count a hit as a kick only if its pitch drops quickly.

## What happened

It worked on clean sounds and removed true kicks in real mixes: recall 0.68, 0.13 and 0.16.

## What it taught us

A cue that is clear on its own can be buried in a mix.

## What stays open

In dense mixes the kick count is shown as an estimate.

## Evidence

- [Full original record](record.md)
- Source: PHARMAKON, commit `d3c2c09`, `docs/DEV_NOTE_MATH_AUDIT_FIXES.md`, note 28
- Terms: [glossary](../../docs/GLOSSARY.md)
