"""The handshake of kick and bass, done again. Story 24 of the Garage Sale of Failed Experiments.

  python 24_handshake_check.py        needs numpy and scipy, runs for a few seconds

Makes the 30 test pieces of the original report again, moves only the low part of the bass
as our old program did, and measures the strength below 100 hertz: of kick and low part, and of the whole sum.
The control moves the whole bass by the same step. Compares the whole sums with the stored results.
"""
import csv
from pathlib import Path

import numpy as np
from scipy import signal

RATE, SEAM, FARTHEST = 48000, 100, 0.006     # samples per second, hertz, seconds
STORED = Path(__file__).resolve().parents[2] / "pharmakon/legacy-sub-sync/files/research/death_in_the_club/measurements.csv"


def level(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)))


def split(x):
    """The low and the high part. Together they give x again."""
    parts = (signal.butter(2, SEAM, kind, fs=RATE) for kind in ("low", "high"))
    return [signal.filtfilt(b, a, x) for b, a in parts]


def below(x):
    return signal.sosfiltfilt(signal.butter(4, SEAM, fs=RATE, output="sos"), x)


def move(x, steps, sign):
    y = sign * np.roll(x, steps)
    y[:max(steps, 0)] = 0
    y[len(y) + min(steps, 0):] = 0
    return y


def pieces():
    rng = np.random.default_rng(202611)
    t = np.arange(3 * RATE) / RATE
    beat = t % 0.5
    kick = 0.65 * np.sin(2 * np.pi * 50 * beat) * np.exp(-9 * beat)
    for _ in range(30):
        f, *turn = rng.uniform(41, 55), *(rng.uniform(0, 2 * np.pi) for _ in range(3))
        yield kick, sum(v * np.sin(2 * np.pi * k * f * t + p) for k, v, p in zip((1, 2, 3), (0.45, 0.30, 0.18), turn))


def one(kick, bass):
    low, high = split(bass)
    kick_low = split(kick)[0]
    most = int(FARTHEST * RATE)
    match = signal.correlate(kick_low, low)[len(low) - 1 - most:len(low) + most]
    best = int(np.argmax(np.abs(match)))                     # also try it upside down
    steps, sign = best - most, 1 if match[best] > 0 else -1
    moved, before = move(low, steps, sign), level(below(kick + bass))
    return (level(below(kick + moved)) - level(below(kick + low)),
            level(below(kick + moved + high)) - before,
            level(below(kick + move(bass, steps, sign))) - before)


if __name__ == "__main__":
    got = np.array([one(k, b) for k, b in pieces()])
    rows = [r for r in csv.DictReader(STORED.open(encoding="utf-8")) if r["exp_id"].startswith("EXP_HIST")]
    old = np.array([[float(r["delta_sub_gain_db"]) for r in rows if r["method"].startswith(m)] for m in ("C_", "B_")]).T
    for name, x in zip(("kick and low part", "whole sum, low part moved", "whole sum, all the bass moved"), got.T):
        print(f"{name:30} mean {x.mean():+.2f} dB, from {x.min():+.2f} to {x.max():+.2f};"
              f" better {np.sum(x >= .1)}, about the same {np.sum(abs(x) < .1)}, worse {np.sum(x <= -.1)}")
    print(f"largest difference from the stored results: {np.max(np.abs(got[:, 1:] - old)):.4f} dB")
