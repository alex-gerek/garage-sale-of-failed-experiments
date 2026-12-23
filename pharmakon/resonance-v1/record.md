> Copied word for word from the source project. Only local paths, e-mail addresses and non-English names were hidden, and links to files that are not here were turned into plain text.

## 12. Objective metrics bench (new, v1) — `bench/`

- `bench/metrics.py` (pure NumPy/SciPy): resonance prominence 2–8 kHz, 7-band tonal balance + 1/3-octave tilt, presence flux (transient harshness), approximate Zwicker/Fastl sharpness with DIN 45692 weighting (self-calibrates to 1.013 at the 1 acum reference point; **not** ISO 532-1 certified), crest / PLR / LUFS / TP / stereo; chain metrics THD 1 kHz, SMPTE IMD, aliasing (9 kHz).
- `bench/run_bench.py`: renders chain variants per track, loudness-matches all versions (attenuation only), computes metrics + deltas vs original, checks DRAFT targets, writes `bench/results/<ts>/results.json` + `report.md`.
- `tests/test_bench_metrics.py`: white/pink tilt (+3 / 0 dB/oct), sharpness reference + monotonicity, resonance detection, chain identity vs clipping.

**First baseline (6 AI tracks, 60 s excerpts, `bench/results/20261109_075708/`):**
- The chain makes every track **sharper** (+0.05…+0.09 acum) and brighter: air +1.4…+1.9 dB, brilliance +0.6…+1.6 dB. Removing the air exciter changes air by only -0.04 dB → the main HF brightener is the **tape pre-emphasis**, not the exciter.
- Chain distortion at -6 dBFS: THD -32.6 dB, **SMPTE IMD -24.2 dB (≈6 %)** — all from the tape stage.
- **Bass / drum `soft_clip` at 1X alias at -33 / -31 dB** (vocals 4X: -63 dB) → audible grit on drums; P1-2 oversampling should be extended to them.
- PLR drops 0.3–1.7 dB, stays ≥ 8.9 dB; stereo side +0.5…+1.2 dB (intended widening).
- **Resonance metric v1 is not discriminative:** its strongest "resonances" are musical notes (2093 Hz = C7, 1661 Hz = G#6) — a 60 s average spectrum cannot tell a sustained note from an AI artifact. Same blind spot exists in the product's `detect_harsh_resonances` (Auto Antidote can notch a note). v2 needs time-resolved persistence + harmonic-structure tests.
- Reference corpus of human-made masters still missing (needed to define target tonal balance / sharpness).

Tests now: **103 passed, 1 xfailed**, 1 pre-existing failure (see §10).
