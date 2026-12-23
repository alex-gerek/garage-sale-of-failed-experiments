"""Which cue tells a sung voice from a synth / bass line IN THE MIX?
Frames where the f0 tracker (A: f0 >= 110 Hz) reports a pitch are labelled with the stem
reference: VOICE (the reference voice is there and the pitch is right) or FALSE (no voice in
the reference). For each candidate cue, AUC(voice vs false): 0.5 = useless, 1 = perfect,
< 0.5 = works the other way round. Frozen dev set, 60 s excerpts.
Cues (all measured on the mix at the tracked f0):
  center      stereo-centre share of the path harmonics' energy, |M|^2 / (|M|^2 + |S|^2)
  wobble      std of the fine pitch (phase vocoder) over ~100 ms, cents
  harm_count  number of the first 16 harmonics standing > 6 dB above the local spectrum floor
  formant     energy-weighted mean frequency of the path harmonics (Hz)
  hnr_hi      harmonic vs inter-harmonic energy in 1-5 kHz (dB)
  note_len    length (s) of the run of frames with the same note (+-50 cents)
  onset_noise high-band (4-10 kHz) noise flux in the 60 ms before each frame (consonants)
  salience    harmonic salience of the path relative to the frame energy
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy import signal
from scipy.ndimage import median_filter, minimum_filter1d
import voice_ref as VR, tracker_eval as TE, sep_pitch as SP


def cues(x, sr, f0_given=None):
    """f0_given: an f0 path on the STFT grid (unshifted) to compute the cues on, instead of tracker A."""
    f, _, ZL = signal.stft(x[:, 0], sr, nperseg=SP.NFFT, noverlap=SP.NFFT - SP.HOP)
    _, _, ZR = signal.stft(x[:, 1], sr, nperseg=SP.NFFT, noverlap=SP.NFFT - SP.HOP)
    M, S = 0.5 * (ZL + ZR), 0.5 * (ZL - ZR)
    A = np.abs(M); As = np.abs(S)
    H = median_filter(A, size=(1, 9)); P = median_filter(A, size=(17, 1))
    Ah = A * (H ** 2 / (H ** 2 + P ** 2 + 1e-12)) * (f >= 150)[:, None]
    if f0_given is None:
        lo0 = SP.F0_LO; SP.F0_LO = 110.0
        try:
            f0 = SP.melody(Ah, f)
        finally:
            SP.F0_LO = lo0
    else:
        f0 = np.zeros(A.shape[1]); m = min(len(f0_given), len(f0)); f0[:m] = f0_given[:m]
    T = A.shape[1]; df = f[1] - f[0]
    ph = np.angle(M)
    floor = 10 ** (minimum_filter1d(20 * np.log10(A + 1e-9), 25, axis=0) / 20)
    C = {k: np.full(T, np.nan) for k in ("center", "wobble", "harm_count", "formant", "hnr_hi", "note_len", "onset_noise", "salience")}
    fine = np.zeros(T)
    hi_band = (f >= 4000) & (f <= 10000)
    nflux = np.r_[0, np.maximum(0, np.diff(np.log1p(1000 * A[hi_band]), axis=1)).sum(0)]
    for t in range(1, T):
        if f0[t] <= 0: continue
        ks = np.array([int(round(h * f0[t] / df)) for h in range(1, 17)])
        ks = ks[(ks > 0) & (ks < len(f) - 1)]
        if ks.size == 0: continue
        e = A[ks, t] ** 2
        C["center"][t] = float(np.sum(e) / (np.sum(e) + np.sum(As[ks, t] ** 2) + 1e-12))
        C["harm_count"][t] = float(np.sum(A[ks, t] > 2.0 * floor[ks, t]))
        C["formant"][t] = float(np.sum(f[ks] * e) / (np.sum(e) + 1e-12))
        C["salience"][t] = float(np.sum(A[ks, t]) / (np.sum(A[:, t]) + 1e-12))
        band = (f[ks] >= 1000) & (f[ks] <= 5000)
        if band.any():
            kb = ks[band]; inter = ((kb[:-1] + kb[1:]) // 2) if len(kb) > 1 else kb + 1
            C["hnr_hi"][t] = float(10 * np.log10(np.sum(A[kb, t] ** 2) / (np.sum(A[inter, t] ** 2) + 1e-12)))
        acc = w = 0.0
        for h, k in zip((1, 2, 3), ks[:3]):
            d = ph[k, t] - ph[k, t - 1] - 2 * np.pi * k * SP.HOP / SP.NFFT
            d = (d + np.pi) % (2 * np.pi) - np.pi
            acc += A[k, t] * (k + d * SP.NFFT / (2 * np.pi * SP.HOP)) * df / h; w += A[k, t]
        fine[t] = acc / w if w > 0 else f0[t]
        C["onset_noise"][t] = float(np.max(nflux[max(0, t - 6):t + 1]))
    c = 1200 * np.log2(np.maximum(fine, 1.0))
    for t in range(T):
        if f0[t] <= 0: continue
        seg = c[max(0, t - 4):t + 5][fine[max(0, t - 4):t + 5] > 0]
        if len(seg) >= 3: C["wobble"][t] = float(np.std(seg - np.median(seg)))
    # note length: run of frames within 50 cents of this frame's pitch
    cf = 1200 * np.log2(np.maximum(f0, 1.0))
    for t in range(T):
        if f0[t] <= 0: continue
        a = t
        while a > 0 and f0[a - 1] > 0 and abs(cf[a - 1] - cf[t]) <= 50: a -= 1
        b = t
        while b < T - 1 and f0[b + 1] > 0 and abs(cf[b + 1] - cf[t]) <= 50: b += 1
        C["note_len"][t] = (b - a + 1) * SP.HOP / sr
    shift = int(round(VR.N / 2 / SP.HOP))
    return f0[shift:], {k: v[shift:] for k, v in C.items()}


if __name__ == "__main__":
    pool = {"voice": {}, "false": {}}
    for name, mix, stems in VR.dev_tracks("pitch"):
        x, v, sr = TE.excerpt_pair(mix, stems)
        ref = VR.consensus_reference(v, sr)
        if (np.nan_to_num(ref) > 0).mean() < 0.05:
            continue
        f0, C = cues(x, sr)
        n = min(len(ref), len(f0))
        r, e = ref[:n], f0[:n]
        known = ~np.isnan(r)
        voice = known & (r > 0) & (e > 0) & (np.abs(1200 * np.log2(np.maximum(e, 1) / np.maximum(r, 1))) <= 50)
        false = known & (r <= 0) & (e > 0)
        for k, val in C.items():
            pool["voice"].setdefault(k, []).extend(val[:n][voice].tolist())
            pool["false"].setdefault(k, []).extend(val[:n][false].tolist())
        print(f"{name[:22]:22s} voice frames {voice.sum():5d}  false frames {false.sum():5d}")
    import json
    json.dump(pool, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice_cues_pool.json"), "w"))
    print("\ncue          AUC(voice > false)  median voice / false")
    for k in pool["voice"]:
        a = np.array(pool["voice"][k]); b = np.array(pool["false"][k]); a, b = a[~np.isnan(a)], b[~np.isnan(b)]
        auc = TE.np.nan if not (len(a) and len(b)) else float(
            __import__("vocal_feature").auc(np.r_[a, b], np.r_[np.ones(len(a)), np.zeros(len(b))]))
        print(f"{k:12s} {auc:6.3f}            {np.median(a):9.3f} / {np.median(b):9.3f}")


def combined_auc(pool, keys=("hnr_hi", "center", "formant", "salience", "wobble")):
    """Equal-weight sum of rank-normalised cues (no fitted weights)."""
    import vocal_feature as VF
    a = np.array([pool["voice"][k] for k in keys], float).T
    b = np.array([pool["false"][k] for k in keys], float).T
    X = np.r_[a, b]; y = np.r_[np.ones(len(a)), np.zeros(len(b))]
    ok = ~np.isnan(X).any(1); X, y = X[ok], y[ok]
    R = np.argsort(np.argsort(X, axis=0), axis=0) / len(X)
    return VF.auc(R.sum(1), y)
