[Index](../../INDEX.md) / Snip / Models and training

# One frozen test of the logistic correction

| Verdict | In its own project | Date | Experiment |
|---|---|---|---|
| **Did not work** | rejected | 2026-11-29 | `stage1-015` |

## What was tried

Apply the correction as a shift of the mask, once, on validation data.

## What happened

Voice left rose by 0.8 to 3.6 dB on every set, and 10 of 35 mixes lost more than 1 dB SI-SDR.

## What it taught us

Better ranking in a table did not become better sound separation.

## What stays open

Closed for this cross-band logistic form.

## Related experiments

- [Logistic model anchored to the mask](../../snip/stage1-014/README.md): helped, but not safely

## Evidence

The original record and the code belong to a closed part of the project and are not published. We compared the numbers on this page with that record. A reader cannot repeat this check.

Terms: [glossary](../../docs/GLOSSARY.md)
