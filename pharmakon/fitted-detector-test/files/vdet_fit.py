"""Option 1 (2026-11-24, agreed with Lex): fitted weights on PHARMAKON's own frame features.
Question: is the voice / false-voice ceiling of our features higher with learned weights than
with single features (best AUC 0.68) or the equal-weight rank sum (0.79 on the A-tracker pool)?
Frames: YIN-voiced frames of the split 3.3 vocal with a known reference (as vdet_eval).
Label: reference voiced (consensus_reference of the lead stem). Second label: 'cut helps'.
Model: L2 logistic regression written here in numpy (Newton steps), standardised inputs,
NaN -> median + missing flag, balanced class weights. Variants: raw features, + temporal context
(means over 0.25 s and 1 s of YIN-voiced frames), + pairwise products.
Protocol: leave-one-track-out on dev (honest dev number); then fit on all dev, score extra once.
Usage: python vdet_fit.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.ndimage import uniform_filter1d
import vdet_cache as VC, vdet_eval as E, voice_cues as C

CUES = ("center", "wobble", "harm_count", "formant", "hnr_hi", "note_len", "onset_noise", "salience")
BASE = ("ap", "erel", "eabs", "cvo", "ctake", "gate") + CUES


def cue_feats(which, name, d, F):
    """All single voice cues along the YIN path (cached in *_cues.npz)."""
    p = VC.path(which, name).replace(".npz", "_cues.npz")
    if not os.path.exists(p):
        xs, sr = VC.excerpt_mix(d)
        _, Cs = C.cues(xs, sr, f0_given=np.r_[np.zeros(E.SHIFT), F["f0"]])
        np.savez(p, **Cs)
    Cs = dict(np.load(p)); n = len(F["f0"])
    return {k: np.r_[Cs[k], np.full(max(0, n - len(Cs[k])), np.nan)][:n] for k in CUES}


def ctx(v, m, w):
    ok = m & ~np.isnan(v)
    return uniform_filter1d(np.where(ok, v, 0.0), w) / np.maximum(uniform_filter1d(ok.astype(float), w), 1e-9)


def track_rows(which, name, d, context):
    F = E.features(which, name, d); F.update(cue_feats(which, name, d, F))
    m = F["f0"] > 0
    cols, names = [], []
    for k in BASE:
        cols.append(F[k]); names.append(k)
        if context:
            for w in (21, 87):
                cols.append(ctx(F[k], m, w)); names.append(f"{k}@{w}")
    if context:
        cols.append(uniform_filter1d(m.astype(float), 87)); names.append("density@87")
    X = np.stack(cols, 1)
    sel = m & ~np.isnan(F["ref"])
    return X[sel], (F["ref"][sel] > 0), (F["gain"][sel] > 0), names


class Logit:
    def __init__(self, lam=1.0, pairs=False):
        self.lam, self.pairs = lam, pairs

    def _prep(self, X, fit=False):
        if fit:
            self.med = np.nanmedian(X, 0)
        miss = np.isnan(X)
        X = np.where(miss, self.med, X)
        if fit:
            self.mu, self.sd = X.mean(0), X.std(0) + 1e-9
        Z = (X - self.mu) / self.sd
        if self.pairs:
            i, j = np.triu_indices(Z.shape[1], 1)
            Z = np.c_[Z, Z[:, i] * Z[:, j]]
        return np.c_[np.ones(len(Z)), Z, miss.astype(float)]

    def fit(self, X, y, iters=25):
        A = self._prep(X, fit=True); y = y.astype(float)
        w_pos = 0.5 / max(y.mean(), 1e-9); w_neg = 0.5 / max(1 - y.mean(), 1e-9)
        sw = np.where(y > 0, w_pos, w_neg)
        b = np.zeros(A.shape[1]); R = self.lam * np.eye(A.shape[1]); R[0, 0] = 0
        for _ in range(iters):
            p = 1 / (1 + np.exp(-np.clip(A @ b, -30, 30)))
            g = A.T @ (sw * (p - y)) + R @ b
            H = (A * (sw * p * (1 - p))[:, None]).T @ A + R
            step = np.linalg.solve(H, g); b -= step
            if np.abs(step).max() < 1e-6: break
        self.b = b
        return self

    def score(self, X):
        return self._prep(X) @ self.b


def auc(s, y):
    return E.auc(s, y)


def run(variants):
    dev = [(n, track_rows("dev", n, d, True)) for n, d in VC.load("dev")]
    ext = [(n, track_rows("extra", n, d, True)) for n, d in VC.load("extra")]
    names = dev[0][1][3]
    out = {}
    for vname, (cols, pairs, lam) in variants.items():
        idx = [i for i, k in enumerate(names) if cols(k)]
        # leave one track out on dev
        S, Y, G, per = [], [], [], []
        for t in range(len(dev)):
            tr = [r for i, (_, r) in enumerate(dev) if i != t]
            X = np.concatenate([r[0][:, idx] for r in tr]); y = np.concatenate([r[1] for r in tr])
            mdl = Logit(lam, pairs).fit(X, y)
            Xt, yt, gt, _ = dev[t][1]
            s = mdl.score(Xt[:, idx]); S.append(s); Y.append(yt); G.append(gt)
            if 0.02 < yt.mean() < 0.98: per.append(auc(s, yt))
        S, Y, G = map(np.concatenate, (S, Y, G))
        # fit on all dev, score extra once
        X = np.concatenate([r[0][:, idx] for _, r in dev]); y = np.concatenate([r[1] for _, r in dev])
        mdl = Logit(lam, pairs).fit(X, y)
        Se = np.concatenate([mdl.score(r[0][:, idx]) for _, r in ext]); Ye = np.concatenate([r[1] for _, r in ext])
        Ge = np.concatenate([r[2] for _, r in ext])
        o = np.argsort(-S); prec = np.cumsum(Y[o]) / np.arange(1, len(S) + 1); rec = np.cumsum(Y[o]) / Y.sum()
        r85 = rec[np.flatnonzero(prec >= 0.85)].max() if (prec >= 0.85).any() else 0.0
        out[vname] = (auc(S, Y), np.mean(per), auc(S, G), r85, auc(Se, Ye), auc(Se, Ge), len(idx))
        print(f"{vname:28s} dev LOTO AUC {out[vname][0]:.3f} (per-track {out[vname][1]:.3f}) vs cut-helps {out[vname][2]:.3f} "
              f"recall@P.85 {r85:.3f} | extra AUC {out[vname][4]:.3f} vs cut-helps {out[vname][5]:.3f}  ({len(idx)} inputs)", flush=True)
    return out, names


if __name__ == "__main__":
    base = lambda k: "@" not in k and k != "density@87"
    V = {
        "single erel (reference)": (lambda k: k == "erel", False, 1.0),
        "gate only (equal-weight sum)": (lambda k: k == "gate", False, 1.0),
        "14 features, linear": (base, False, 1.0),
        "+ context, linear": (lambda k: True, False, 1.0),
        "14 features, + pairs": (base, True, 10.0),
        "+ context, + pairs": (lambda k: True, True, 30.0),
    }
    run(V)
