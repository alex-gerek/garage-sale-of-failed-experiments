"""Kick gate that spares the bass notes (2026-11-25). Private research file.
bass_diag.py: the shipped kick step (remaster_engine._kick_part_of_bass: gate 120 ms + fine HPSS)
also moves about a quarter of the bass at 60-150 Hz into Drums, when a bass note starts on a hit.
Here the bass pitch is tracked on the Bass bus (bass_harm.bass_pitch, own YIN at 4.41 kHz,
30-300 Hz) and the bins on that note's harmonics are protected: the kick mask there is scaled by
(1 - alpha). Variants: protect in the gate only / in both passes; comb width; alpha.
Scores: SI-SDR change of Drums and Bass vs the shipped kick step, stems_bench cache (60 s).
Usage: python kick_spare.py dev|extra|test [frozen]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, r"<local>/PHARMAKON")
import numpy as np
from scipy import signal
from scipy.ndimage import median_filter
import vdet_cache as VC, stems_bench as SB, sep_bench as B, bass_harm as BH
import remaster_engine as R
import track_map_engine as TM


def comb_mask(f, t_s, tt, f0, width=0.03, fmax=400.0):
    F = np.interp(t_s, tt, f0, left=0, right=0)
    vf = np.interp(t_s, tt, (f0 > 0).astype(float), left=0, right=0) > 0.5
    F = np.where(vf, F, 0.0)
    S = np.zeros((len(f), len(t_s)), np.float32)
    for h in range(1, 16):
        fh = F * h
        ok = (fh > 0) & (fh <= fmax)
        if not ok.any(): continue
        sig = np.maximum(width * fh, (f[1] - f[0]) * 0.6)
        S = np.maximum(S, np.exp(-0.5 * ((f[:, None] - fh[None, :]) / sig[None, :]) ** 2) * ok[None, :])
    return S


def note_comb(f, f_note, width=0.03, fmax=400.0):
    S = np.zeros(len(f), np.float32)
    for h in range(1, 16):
        fh = f_note * h
        if fh > fmax: break
        sig = max(width * fh, (f[1] - f[0]) * 0.6)
        S = np.maximum(S, np.exp(-0.5 * ((f - fh) / sig) ** 2))
    return S


def kick_part(bass, sr, onsets, tt=None, f0=None, alpha=0.0, width=0.03, both=False, note=None):
    """The shipped _kick_part_of_bass, with the bass-note bins protected by (1 - alpha * comb)."""
    bass = np.asarray(bass, dtype=np.float32); n_len = len(bass)
    n, hop = 4096, 256
    f, t, Z = signal.stft(bass, fs=sr, nperseg=n, noverlap=n - hop)
    A2 = np.abs(Z) ** 2; ft = t * sr
    M = np.zeros(A2.shape, np.float32)
    for o in onsets:
        inside = (ft >= o - R.STEM_KICK_PRE_S * sr) & (ft <= o + R.STEM_KICK_GATE_S * sr)
        ctx = (np.abs(ft - (o + R.STEM_KICK_GATE_S * sr / 2)) <= R.STEM_KICK_FLOOR_S * sr) & ~inside
        if inside.sum() == 0 or ctx.sum() < 3: continue
        floor = np.median(A2[:, ctx], axis=1, keepdims=True)
        sub = np.clip(A2[:, inside] - floor, 0, None) / (A2[:, inside] + 1e-20)
        if note and f0 is not None:
            # the bass note around this hit, measured where the kick is gone (after) or not yet (before)
            prot = np.zeros(len(f), np.float32)
            def med(a_, b_):
                sel = (tt >= o / sr + a_) & (tt <= o / sr + b_); v = f0[sel]
                return float(np.median(v[v > 0])) if sel.sum() >= 3 and np.mean(v > 0) >= 0.6 else 0.0
            if note in ("after", "both"):
                for a_, b_ in ({"after": [(0.15, 0.30)], "both": [(0.15, 0.30), (-0.20, -0.03)]}[note]):
                    fm = med(a_, b_)
                    if fm > 0: prot = np.maximum(prot, note_comb(f, fm, width))
            elif note == "held":                       # the same note before and after the hit
                fb, fa = med(-0.25, -0.03), med(0.20, 0.45)
                if fb > 0 and fa > 0 and abs(1200 * np.log2(fa / fb)) < 50:
                    prot = note_comb(f, 0.5 * (fa + fb), width)
            elif note == "late":                       # the note still sounding when the kick is gone
                fl, fm2 = med(0.30, 0.50), med(0.15, 0.30)
                if fl > 0 and fm2 > 0 and abs(1200 * np.log2(fl / fm2)) < 50:
                    prot = note_comb(f, fl, width)
            sub = sub * (1 - alpha * prot)[:, None]
        M[:, inside] = np.maximum(M[:, inside], sub)
    if alpha > 0 and f0 is not None and not note:
        M = M * (1 - alpha * comb_mask(f, t, tt, f0, width))
    k1 = signal.istft(Z * np.sqrt(M), fs=sr, nperseg=n, noverlap=n - hop)[1]
    gate = np.zeros(n_len, np.float32); gate[:min(n_len, len(k1))] = k1[:n_len]
    rest = bass - gate
    n2, hop2 = 8192, 512
    f2, t2, Z2 = signal.stft(rest, fs=sr, nperseg=n2, noverlap=n2 - hop2)
    A = np.abs(Z2); H = median_filter(A, size=(1, 17)); P = median_filter(A, size=(9, 1))
    m = P ** 2 / (P ** 2 + H ** 2 + 1e-12)
    if both and alpha > 0 and f0 is not None:
        m = m * (1 - alpha * comb_mask(f2, t2, tt, f0, width))
    k2 = signal.istft(Z2 * m, fs=sr, nperseg=n2, noverlap=n2 - hop2)[1]
    out = gate.copy(); out[:min(n_len, len(k2))] += k2[:n_len]
    return out


VARIANTS = {
    "spare gate, a=1, w 3 %": dict(alpha=1.0, width=0.03),
    "spare gate, a=0.7, w 3 %": dict(alpha=0.7, width=0.03),
    "spare gate, a=1, w 1.5 %": dict(alpha=1.0, width=0.015),
    "spare both, a=1, w 3 %": dict(alpha=1.0, width=0.03, both=True),
    "spare both, a=0.7, w 3 %": dict(alpha=0.7, width=0.03, both=True),
}

if "strict" in sys.argv:
    VARIANTS = {
        "held across the hit, a=1": dict(alpha=1.0, note="held"),
        "late note (0.3-0.5 s), a=1": dict(alpha=1.0, note="late"),
        "held, a=1, both passes": dict(alpha=1.0, note="held", both=True),
    }
if "note" in sys.argv:
    VARIANTS = {
        "note after, a=1": dict(alpha=1.0, note="after"),
        "note after, a=0.7": dict(alpha=0.7, note="after"),
        "note before+after, a=1": dict(alpha=1.0, note="both"),
        "note before+after, a=0.7": dict(alpha=0.7, note="both"),
    }

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "dev"
    if "frozen" in sys.argv:
        import json
        VARIANTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kick_spare_frozen.json")))
    rows = {k: [] for k in ["shipped kick step", *VARIANTS]}
    for name, _ in VC.load(which):
        D = dict(np.load(SB.cpath(which, name))); sr = int(D["sr"])
        if "src_bass" not in D or "src_drums" not in D: continue
        td, tb = D["src_drums"].astype(float), D["src_bass"].astype(float)
        mix, ed, eb = D["mix"].astype(float), D["est_drums"].astype(float), D["est_bass"].astype(float)
        on = TM.detect_kick_onsets(mix, sr)
        sc = lambda K: (B.si_sdr(td, ed + K), B.si_sdr(tb, eb - K))
        rows["shipped kick step"].append(sc(kick_part(eb, sr, on)))
        tt, f0 = BH.bass_pitch(eb, sr)
        for k, v in VARIANTS.items():
            rows[k].append(sc(kick_part(eb, sr, on, tt, f0, **v)))
        b0 = rows["shipped kick step"][-1]
        print(f"{name[:22]:22s} drums {b0[0]:+5.1f} bass {b0[1]:+5.1f} | " +
              "  ".join(f"{k[:14]}: {rows[k][-1][0] - b0[0]:+.2f}/{rows[k][-1][1] - b0[1]:+.2f}" for k in VARIANTS), flush=True)
    base = np.array(rows["shipped kick step"])
    print(f"\n{which}: variant                    drums (mean / change / worst)   bass (mean / change / worst)   both >= 0")
    print(f"   shipped kick step          {base[:, 0].mean():+6.2f}                         {base[:, 1].mean():+6.2f}")
    for k in VARIANTS:
        r = np.array(rows[k]); d = r - base
        print(f"   {k:26s} {r[:, 0].mean():+6.2f} {d[:, 0].mean():+5.2f} {d[:, 0].min():+5.2f}        {r[:, 1].mean():+6.2f} {d[:, 1].mean():+5.2f} {d[:, 1].min():+5.2f}     {np.sum(np.all(d >= -0.005, 1))}/{len(d)}")
