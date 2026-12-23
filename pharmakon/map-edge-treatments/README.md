[Index](../../INDEX.md) / PHARMAKON / Track map

# Special handling of the last bars

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | November to December 2026 | `map-edge-treatments` |

## What was tried

Try three ways to treat the end of a song: clear the last line, use full windows only, or merge a partial bar.

## What happened

All three lowered the benchmark: boundary score 0.97 fell to 0.86-0.92, and held-out labels 92 % fell to 81-84 %.

## What it taught us

A tidy fix for one edge case can spoil everything else.

## What stays open

One short-song case stays as a known failure.

## Evidence

- [Full original record](record.md)
- Source: PHARMAKON, commit `d3c2c09`, `docs/DEV_NOTE_MATH_AUDIT_FIXES.md`, note 27
- Terms: [glossary](../../docs/GLOSSARY.md)
