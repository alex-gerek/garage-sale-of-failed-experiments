[Index](../../INDEX.md) / Blind Signal Discovery / Early versions

# Version 0.2 on four untouched events

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Helped, but not safely** | mixed, more false alarms | 2026-11-24 | `v02-holdout` |

## What was tried

Compare frozen versions 0.1 and 0.2 once on four gravitational-wave events.

## What happened

Version 0.2 found 2 of 4 events against 1 of 4, but false alarms per window rose from 1.61 to 2.57 %.

## What it taught us

Finding one more event while raising more alarms does not prove a better detector.

## What stays open

Produced by code from before the audit; the numbers have not been recomputed (see the erratum in the evidence folder).

## In the comic

[Story 14](../../comic/stories/14_two.md): the comic and the full explanation.

## Evidence

- [Full original record](record.md)
- [Files of the experiment](files/): 6
- Source: Blind Signal Discovery, commit `eecee02`, `docs/AUDIT_ERRATUM_47a5475.md`
- Terms: [glossary](../../docs/GLOSSARY.md)

<details><summary>1 files not copied because of size or type</summary>

They stay in the source project.

- `results/v02_holdout/figures/fig01_holdout_background_fap.png` (0.1 MB)

</details>
