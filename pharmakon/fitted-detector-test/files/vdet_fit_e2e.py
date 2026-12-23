"""Fitted detector end to end (2026-11-24). The '+ context, linear' logistic model of vdet_fit,
trained on label 'ref voiced' or on label 'cut helps' (what the hybrid needs). Dev: each track
is scored by a model fitted on the other dev tracks (leave one track out); the cut keeps the
top q of a track's YIN-voiced frames by model score. Extra: model fitted on all dev, same q.
Usage: python vdet_fit_e2e.py dev|extra"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import signal
import sep_bench as B, leak_bench as LB
import vdet_cache as VC, vdet_eval as E, vdet_e2e as D, vdet_fit as FT

QS = (0.1, 0.2, 0.3, 0.5)


def frame_scores(which, label):
    """{name: score per frame (NaN where not YIN-voiced)}."""
    dev = [(n, d) for n, d in VC.load("dev")]
    rows = {n: FT.track_rows("dev", n, d, True) for n, d in dev}
    li = 1 if label == "ref" else 2
    tgt = dev if which == "dev" else VC.load(which)
    out = {}
    for name, d in tgt:
        train = [r for n, r in rows.items() if n != name]
        X = np.concatenate([r[0] for r in train]); y = np.concatenate([r[li] for r in train])
        mdl = FT.Logit(1.0).fit(X, y)
        F = E.features(which, name, d); F.update(FT.cue_feats(which, name, d, F))
        # all YIN-voiced frames (also those with unknown reference), same columns as track_rows
        m = F["f0"] > 0
        cols = []
        for k in FT.BASE:
            cols.append(F[k])
            for w in (21, 87): cols.append(FT.ctx(F[k], m, w))
        cols.append(FT.uniform_filter1d(m.astype(float), 87))
        s = np.full(len(m), np.nan); s[m] = mdl.score(np.stack(cols, 1)[m])
        out[name] = (s, F)
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "dev"
    res = {}
    for label in ("ref", "gain"):
        S = frame_scores(which, label)
        for q in QS:
            res[(label, q)] = []
        res.setdefault("split3.3", [])
        for name, d in VC.load(which):
            s, F = S[name]; sr = int(d["sr"])
            to, tv = d["to"].astype(float), d["tv"].astype(float); L = len(tv); eo = d["eo"].astype(float)[:L]
            sc = lambda o: (B.si_sdr(to, o), LB.r2_blocks(o, tv, sr))
            if label == "ref": res["split3.3"].append(sc(eo))
            Z, M = D.comb_parts(eo, sr, np.r_[np.zeros(E.SHIFT), F["f0"]])
            for q in QS:
                thr = np.nanquantile(s, 1 - q)
                m = np.nan_to_num(s, nan=-np.inf) >= thr
                keep = np.r_[np.zeros(E.SHIFT), m.astype(float)]
                res[(label, q)].append(sc(eo - D.take_cols(Z, M, keep, sr, L)))
            print(f"{label} {name[:22]:22s} " + " ".join(f"q{q}:{res[(label, q)][-1][0] - res['split3.3'][len(res[(label, q)]) - 1][0]:+.2f}" for q in QS), flush=True)
    base = np.array(res["split3.3"])
    print(f"\n{which}: model label, share cut   dOther  worst   dLeak   tracks>=0 (n={len(base)})")
    for k, v in res.items():
        if k == "split3.3": continue
        r = np.array(v); dd = r[:, 0] - base[:, 0]
        print(f"   {k[0]:5s} top {k[1]:.0%} of YIN frames   {dd.mean():+6.2f}  {dd.min():+6.2f}  {(r[:, 1] - base[:, 1]).mean() * 100:+5.1f}   {np.sum(dd >= -0.005)}/{len(dd)}")
