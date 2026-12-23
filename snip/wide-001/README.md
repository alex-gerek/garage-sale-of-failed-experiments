[Index](../../INDEX.md) / Snip / Models and training

# A network four times wider

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | not eligible | 2026-12-20 | `wide-001` |

## What was tried

Put a saved, much wider model inside Snip and apply the product limits.

## What happened

All set averages passed (+0.03 to +0.18 dB), but two songs broke three limits, by up to 0.84 dB against 0.5 dB.

## What it taught us

Small average gains came with large losses on single songs, one of them the same song as in remixsel-001.

## What stays open

Later diagnosis found partly shared weak spots, not a common cause.

## Related experiments

- [Training on voices over other songs](../../snip/remixsel-001/README.md): helped, but not safely

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
