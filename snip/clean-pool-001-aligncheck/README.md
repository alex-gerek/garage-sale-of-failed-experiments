[Index](../../INDEX.md) / Snip / Models and training

# Is it because the voice was not sung to this music?

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | hypothesis not supported | 2026-12-02 | `clean-pool-001-aligncheck` |

## What was tried

Put other singers over music they did not sing to, and compare.

## What happened

Swapping singers cost nothing (+0.04 dB). The penalty stayed with the owner's recording (-0.89 dB).

## What it taught us

In this swap of singers, the match between voice and music did not explain the penalty of the owner's recording.

## What stays open

It does not show that the match never matters. Headroom, phonetics and the recording chain remained as possible causes.

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
