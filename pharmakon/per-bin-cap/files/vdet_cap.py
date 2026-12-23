"""README Next 2d: no binary frame decision; cap HOW MUCH the comb takes from split's Other.
Pitch = YIN on the split 3.3 vocal, cut on every YIN-voiced frame (or a detector), but each comb
bin's take is limited:
  vocal a      |take| <= a * |split vocal| in the same bin (leaked voice in Other is a weaker
               copy of the voice the split found; an instrument that sits in Other is not)
  depth b      mask capped at b (take at most a share b of each Other bin)
  frame r      per frame, take energy <= r (dB) of Other's frame energy (soft version of ctake)
Scores as vdet_e2e (Other SI-SDR change / worst / voice-in-Other change vs split 3.3).
Usage: python vdet_cap.py dev|extra|test"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import signal
import sep_bench as B, leak_bench as LB
import vdet_cache as VC, vdet_eval as E, vdet_e2e as D
from hybrid_bin_eval import STFT

VARIANTS = {
    "full cut (tracker as is)": dict(),
    "ref voicing (oracle)": dict(ref=True),
    "vocal a=1.0": dict(a=1.0), "vocal a=0.5": dict(a=0.5), "vocal a=0.25": dict(a=0.25),
    "depth b=0.5": dict(b=0.5), "depth b=0.3": dict(b=0.3),
    "frame r=-6": dict(r=-6), "frame r=-9": dict(r=-9), "frame r=-12": dict(r=-12),
    "vocal a=0.5 + frame r=-9": dict(a=0.5, r=-9),
    "vocal a=0.5 + depth 0.5": dict(a=0.5, b=0.5),
}


def take(Zo, M, Zv, keep, a=None, b=None, r=None):
    Mk = M * keep[None, :]
    if b is not None:
        Mk = np.minimum(Mk, b)
    T = Zo * Mk
    if a is not None:
        lim = a * np.abs(Zv)
        mag = np.abs(T)
        T = T * np.minimum(1.0, lim / (mag + 1e-12))
    if r is not None:
        te = np.sum(np.abs(T) ** 2, 0); oe = np.sum(np.abs(Zo) ** 2, 0)
        T = T * np.minimum(1.0, np.sqrt(10 ** (r / 10) * oe / (te + 1e-20)))[None, :]
    return T


def run(which, variants=VARIANTS):
    rows = {k: [] for k in ["split3.3", *variants]}
    for name, d in VC.load(which):
        F = E.features(which, name, d); sr = int(d["sr"])
        to, tv = d["to"].astype(float), d["tv"].astype(float)
        L = len(tv); eo = d["eo"].astype(float)[:L]; ev = d["ev"].astype(float)[:L]
        sc = lambda o: (B.si_sdr(to, o), LB.r2_blocks(o, tv, sr))
        rows["split3.3"].append(sc(eo))
        Zo, M = E.comb_mask(eo, sr, np.r_[np.zeros(E.SHIFT), F["f0"]])
        _, _, Zv = signal.stft(ev, sr, **STFT)
        n = min(Zo.shape[1], Zv.shape[1]); Zo, M, Zv = Zo[:, :n], M[:, :n], Zv[:, :n]
        for k, v in variants.items():
            v = dict(v); ref = v.pop("ref", False)
            m = (F["f0"] > 0) & ((np.nan_to_num(F["ref"]) > 0) if ref else True)
            keep = np.zeros(n); kk = np.r_[np.zeros(E.SHIFT), m.astype(float)][:n]; keep[:len(kk)] = kk
            _, t = signal.istft(take(Zo, M, Zv, keep, **v), sr, **STFT)
            out = np.zeros(L); j = min(L, len(t)); out[:j] = t[:j]
            rows[k].append(sc(eo - out))
        s = rows["split3.3"][-1][0]
        print(f"{name[:22]:22s} " + "  ".join(f"{rows[k][-1][0] - s:+.2f}" for k in variants), flush=True)
    base = np.array(rows["split3.3"])
    print(f"\n{which}: variant                         dOther  worst   dLeak   (n={len(base)})")
    print(f"   {'split3.3':30s} Other {base[:, 0].mean():+.2f} dB, leak {base[:, 1].mean():.1%}")
    for k in variants:
        r = np.array(rows[k]); dd = r[:, 0] - base[:, 0]
        print(f"   {k:30s} {dd.mean():+6.2f}  {dd.min():+6.2f}  {(r[:, 1] - base[:, 1]).mean() * 100:+5.1f}"
              f"   tracks >= 0: {np.sum(dd >= -0.005)}/{len(dd)}")
    return rows


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "dev")
