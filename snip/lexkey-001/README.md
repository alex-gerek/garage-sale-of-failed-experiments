[Index](../../INDEX.md) / Snip / Models and training

# Translate the clean-voice code into the mix code

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | no arm passed | 2026-12-14 | `lexkey-001` |

## What was tried

Rotate the network's inner picture of a clean voice into its picture of the mix, and use it as a hint.

## What happened

Relative gain 0.063, above the bar of 0.05, but it helped in only 8 of 16 groups. The rotation added about 0.007 over a plain shift.

## What it taught us

A gain that half of the songs do not share is not a transferable key.

## What stays open

Other ways of matching the two codes.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
