[Index](../../INDEX.md) / Blind Signal Discovery / Learning the background safely

# Refuse suspicious background blocks

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | 2026-11-27 | `tail-quarantine` |

## What was tried

Reject a whole block when its largest value is far above the rest.

## What happened

It refused all three noisy backgrounds, lost 13 detections there and still let one contaminated block in.

## What it taught us

Zero alarms means nothing when no time is being watched.

## What stays open

Do not retune it on the same pilot data.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 84
- Source: Blind Signal Discovery, commit `eecee02`, `docs/BLOCK_TAIL_GUARD_FINDINGS_2026-11-27.md`, `docs/block_tail_guard_protocol_2026-11-27.md`
- Terms: [glossary](../../docs/GLOSSARY.md)
