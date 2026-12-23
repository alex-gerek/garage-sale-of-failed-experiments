"""Safety for the fitted detector (2026-11-24). Model = vdet_fit '+ context, linear' trained on the
label 'cut helps' (dev: leave one track out; extra/test: fitted on all dev). Per-track quantile
cuts (vdet_fit_e2e) force a 30 % cut even on a track where the model trusts nothing (Metro).
Variants decided without any truth:
  abs t        cut frames whose model logit >= t (a global threshold: a doubtful track gets few cuts)
  abs t, cap q same, at most the top q of the track's YIN frames
  gate g       track-level: cut nothing when the track's median logit over YIN frames < g
Also a diagnosis per track: logit quantiles, share of YIN frames where the cut truly helps.
Scores are cached per set in work/vdet_cache/<set>/_fit_scores.npz.
Usage: python vdet_fit_safe.py dev|extra|test [diag]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import sep_bench as B, leak_bench as LB
import vdet_cache as VC, vdet_eval as E, vdet_e2e as D, vdet_fit_e2e as FE


def scores(which):
    p = os.path.join(VC.ROOT, which, "_fit_scores.npz")
    if os.path.exists(p):
        return dict(np.load(p))
    S = FE.frame_scores(which, "gain")
    out = {n: s for n, (s, _) in S.items()}
    np.savez(p, **out)
    return out


VARIANTS = {
    "quantile 30 % (previous)": dict(q=0.3),
    "abs 0.0": dict(t=0.0), "abs 0.5": dict(t=0.5), "abs 1.0": dict(t=1.0), "abs 1.5": dict(t=1.5),
    "abs 0.5 cap 30 %": dict(t=0.5, q=0.3), "abs 1.0 cap 30 %": dict(t=1.0, q=0.3),
    "gate -0.5, q 30 %": dict(g=-0.5, q=0.3), "gate 0.0, q 30 %": dict(g=0.0, q=0.3),
    "gate 0.0, abs 0.5": dict(g=0.0, t=0.5), "gate 0.0, abs 1.0": dict(g=0.0, t=1.0),
}


def keep_mask(s, t=None, q=None, g=None):
    v = np.isfinite(s)
    m = v.copy()
    if g is not None and np.median(s[v]) < g:
        return np.zeros_like(m)
    if t is not None:
        m &= np.nan_to_num(s, nan=-np.inf) >= t
    if q is not None:
        m &= np.nan_to_num(s, nan=-np.inf) >= np.nanquantile(s, 1 - q)
    return m


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "dev"
    if "frozen" in sys.argv:          # pre-registered variant only (README, before the test run)
        VARIANTS = {"gate -0.5, q 30 % (frozen)": dict(g=-0.5, q=0.3)}
    S = scores(which)
    data = VC.load(which)
    if "diag" in sys.argv:
        print("track                   logit q10  q50  q70  q90   cut helps   ref voiced (of YIN frames)")
        for name, d in data:
            F = E.features(which, name, d); s = S[name]; v = np.isfinite(s)
            print(f"{name[:22]:22s}  {np.quantile(s[v], .1):+5.2f} {np.quantile(s[v], .5):+5.2f} {np.quantile(s[v], .7):+5.2f} {np.quantile(s[v], .9):+5.2f}"
                  f"    {np.mean(F['gain'][v] > 0):.2f}        {np.mean(np.nan_to_num(F['ref'][v]) > 0):.2f}")
    rows = {k: [] for k in ["split3.3", *VARIANTS]}
    for name, d in data:
        F = E.features(which, name, d); s = S[name]; sr = int(d["sr"])
        to, tv = d["to"].astype(float), d["tv"].astype(float); L = len(tv); eo = d["eo"].astype(float)[:L]
        sc = lambda o: (B.si_sdr(to, o), LB.r2_blocks(o, tv, sr))
        rows["split3.3"].append(sc(eo))
        Z, M = D.comb_parts(eo, sr, np.r_[np.zeros(E.SHIFT), F["f0"]])
        for k, v in VARIANTS.items():
            m = keep_mask(s, **v)
            keep = np.r_[np.zeros(E.SHIFT), m.astype(float)]
            rows[k].append(sc(eo - D.take_cols(Z, M, keep, sr, L)) + (float(m.sum() / max(1, np.isfinite(s).sum())),))
        b0 = rows["split3.3"][-1][0]
        print(f"{name[:22]:22s} " + " ".join(f"{rows[k][-1][0] - b0:+.2f}" for k in VARIANTS), flush=True)
    base = np.array(rows["split3.3"])
    print(f"\n{which}: variant                      dOther  worst   dLeak   cut share  tracks>=0 (n={len(base)})")
    for k in VARIANTS:
        r = np.array(rows[k]); dd = r[:, 0] - base[:, 0]
        print(f"   {k:28s} {dd.mean():+6.2f}  {dd.min():+6.2f}  {(r[:, 1] - base[:, 1]).mean() * 100:+5.1f}   {r[:, 2].mean():6.1%}   {np.sum(dd >= -0.005)}/{len(dd)}")
