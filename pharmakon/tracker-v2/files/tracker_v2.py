"""Tracker v2 candidates (README Next 2a):
(iii) steady-partial suppression BEFORE the f0 search: each STFT bin of the harmonic part is
      weighted by floor + (1-floor) * ramp(IF wobble, lo, hi) (hybrid_bin_eval.bin_weights),
      so partials that hold their pitch exactly (bass, synth, keys) lose salience.
Usage: python tracker_v2.py   (env PHARMAKON_SET=dev|extra) -> RPA table per variant."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import signal
from scipy.ndimage import median_filter
import voice_ref as VR, sep_pitch as SP, tracker_eval as T
from hybrid_bin_eval import bin_weights, ramp


def steady_tracker(x, sr, lo=2.0, hi=15.0, floor=0.1, f0_lo=110.0):
    f, _, ZL = signal.stft(x[:, 0], sr, nperseg=SP.NFFT, noverlap=SP.NFFT - SP.HOP)
    _, _, ZR = signal.stft(x[:, 1], sr, nperseg=SP.NFFT, noverlap=SP.NFFT - SP.HOP)
    A = np.abs(0.5 * (ZL + ZR))
    H = median_filter(A, size=(1, 9)); P = median_filter(A, size=(17, 1))
    Ah = A * (H ** 2 / (H ** 2 + P ** 2 + 1e-12)) * (f >= 150)[:, None]
    _, wob = bin_weights(x, sr)
    n = min(Ah.shape[1], wob.shape[1])
    W = np.ones_like(Ah); W[:, :n] = floor + (1 - floor) * ramp(wob[:, :n], lo, hi)
    lo0 = SP.F0_LO; SP.F0_LO = f0_lo
    try:
        f0 = SP.melody(Ah * W, f)
    finally:
        SP.F0_LO = lo0
    return f0[int(round((VR.N / 2) / SP.HOP)):]


if __name__ == "__main__":
    for lo, hi, fl in [(2, 15, 0.1), (2, 10, 0.3), (4, 20, 0.1)]:
        T.run(lambda x, sr: steady_tracker(x, sr, lo, hi, fl), f"steady {lo}-{hi} floor {fl}")


# Result 2026-11-23 (dev, n=9; A = 0.402 / 0.457 / 0.576 / 0.354): steady 2-15 f0.1 RPA 0.377,
# 2-10 f0.3 0.401, 4-20 f0.1 0.340 -> rejected (a held sung note is steady over 100 ms too).
BEST = (2.0, 10.0, 0.3)


def split_vocal_tracker(x, sr, how="A"):
    """(new) Track on the product split 3.3 vocal estimate instead of the mix: the voice already
    dominates there. how = 'A' (harmonic-sum Viterbi, f0 >= 110) or 'yin' (own YIN)."""
    import sep_bench as B
    v = B.pharmakon_split(x, sr)["vocals"]
    if how == "yin":
        f0, _ = VR.yin(v, sr)
        return f0
    import tracker_eval as T
    return T.breathing_tracker(np.c_[v, v], sr, f0_lo=110.0)


def agree(a, b, cents=50.0):
    """Keep a where a and b are both voiced and agree within `cents`; else 0."""
    n = min(len(a), len(b)); a = a[:n]; b = b[:n]
    ok = (a > 0) & (b > 0)
    d = np.full(n, np.inf); d[ok] = np.abs(1200 * np.log2(a[ok] / b[ok]))
    return np.where(d <= cents, a, 0.0)


def consensus_tracker(x, sr, cents=50.0):
    """(new) YIN on the split 3.3 vocal, kept only where tracker A on the MIX agrees within
    `cents`: two independent views of the pitch, as in the reference (voice_ref)."""
    import tracker_eval as T
    a = T.breathing_tracker(x, sr, f0_lo=110.0)
    y = split_vocal_tracker(x, sr, "yin")
    return agree(y, a, cents)
