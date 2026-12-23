"""Track Map: where does the voice come in and go out? (README Next 0, 2026-11-24)
Resolution ~1 s, not per frame. Truth = vocals stem ON/OFF by the stem_events rule (hop 0.25 s,
window 1 s, ON when RMS >= its own p95 - 20 dB, states >= 4 s). Whole tracks, not excerpts.
Candidates (PHARMAKON's own maths):
  vabs   split 3.3 vocal level vs its own p95 (dB)           -- the product split, run once per track
  vrel   split 3.3 vocal level vs mix level (dB)
  vo     split 3.3 vocal level vs split Other level (dB)
  mix    vocal_feature 'fm+share+flux' on the mix (no split; earlier best, for comparison)
Scores: frame AUC vs truth; and with the stem_events ON rule applied to the candidate (threshold
chosen on dev only), frame accuracy and vocal entry/exit F-measure at +-2 s / +-1 s.
Usage: python tm_vocal.py cache dev|extra|test   (runs the split; never two at once)
       python tm_vocal.py eval dev|extra|test"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
import stem_events as SE, sep_bench as B, voice_ref as VR, vocal_feature as VF

ROOT = r"<local>/tm_cache"


def set_tracks(which):
    if which == "test":
        return [(t["name"], t["mix"], t["stems"]) for t in json.load(open(r"<local>/test_reels.json", encoding="utf-8"))["tracks"]]
    os.environ["PHARMAKON_SET"] = which
    return VR.dev_tracks("separation")


def levels(y, sr, n):
    hop, win = int(SE.HOP * sr), int(SE.WIN * sr)
    return np.array([10 * np.log10(np.mean(y[max(0, i * hop - win // 2): i * hop + win // 2] ** 2) + 1e-12) for i in range(n)])


def on_rule(lv, db=SE.ON_DB, min_state=SE.MIN_STATE):
    return SE.fill_short(lv >= np.percentile(lv, 95) - db, int(min_state / SE.HOP))


def edges(on):
    """Times (s) where the state changes, ignoring the first/last 2 s."""
    i = np.flatnonzero(np.diff(on.astype(int)) != 0) + 1
    t = i * SE.HOP; dur = len(on) * SE.HOP
    return [float(x) for x in t if 2.0 < x < dur - 2.0]


def cpath(which, name):
    return os.path.join(ROOT, which, re.sub(r"[^\w\- ]", "_", name) + ".npz")


def cache(which):
    os.makedirs(os.path.join(ROOT, which), exist_ok=True)
    for name, mix, stems in set_tracks(which):
        p = cpath(which, name)
        if os.path.exists(p):
            print("cached", name); continue
        x, sr = sf.read(mix, always_2d=True)
        if x.shape[1] == 1: x = np.repeat(x, 2, axis=1)
        g, ssr = SE.load_stems(stems)
        n = min(len(x), *(len(v) for v in g.values())) // int(SE.HOP * sr)
        est = B.pharmakon_split(x, sr)
        F = VF.features(x, sr)
        mixf = VF.zs(F["fm"]) + VF.zs(F["share"]) + VF.zs(F["flux"])
        np.savez(p, truth=levels(g["vocals"], ssr, n), mix=levels(x.mean(1), sr, n),
                 v=levels(est["vocals"], sr, n), o=levels(est["other"], sr, n), mixf=mixf[:n],
                 ev=est["vocals"].astype(np.float16), mixmono=x.mean(1).astype(np.float16), sr=sr)
        print("done", name, flush=True)


def band_levels(y, sr, n, lo=300.0, hi=4000.0):
    from scipy import signal
    b, a = signal.butter(4, [lo / (sr / 2), hi / (sr / 2)], btype="band")
    return levels(signal.sosfiltfilt(signal.butter(4, [lo / (sr / 2), hi / (sr / 2)], btype="band", output="sos"), y), sr, n)


def per_window(fr, n, sr):
    """YIN-grid frame values -> mean over the 1 s window around each 0.25 s frame."""
    t = (np.arange(len(fr)) * VR.HOP + VR.N / 2) / sr
    out = np.full(n, np.nan)
    for i in range(n):
        m = np.abs(t - i * SE.HOP) <= SE.WIN / 2
        if m.any(): out[i] = np.mean(fr[m])
    return out


def split_feats(which, name, d):
    """Features from the cached split vocal audio (cached again in *_f.npz)."""
    p = cpath(which, name).replace(".npz", "_f.npz")
    if os.path.exists(p):
        return dict(np.load(p))
    import vdet_eval as VE
    sr = int(d["sr"]); ev = d["ev"].astype(float); mm = d["mixmono"].astype(float); n = len(d["truth"])
    f0, ap = VE.yin_full(ev, sr)
    out = dict(yv=per_window((f0 > 0).astype(float), n, sr), ap=per_window(ap, n, sr),
               vb=band_levels(ev, sr, n) - band_levels(mm, sr, n))
    np.savez(p, **out)
    return out


def load(which, feats=True):
    out = []
    for name, _, _ in set_tracks(which):
        p = cpath(which, name)
        if os.path.exists(p):
            d = dict(np.load(p))
            if feats and "ev" in d:
                d.update(split_feats(which, name, d))
            n = len(d["truth"])
            for k in ("mix", "v", "o", "mixf", "yv", "ap", "vb"):
                if k in d: d[k] = d[k][:n]
            out.append((name, d))
    return out


def cands(d):
    c = {"vabs": d["v"] - np.percentile(d["v"], 95), "vrel": d["v"] - d["mix"],
         "vo": d["v"] - d["o"], "mix": d["mixf"]}
    if "yv" in d:
        c.update(yv=np.nan_to_num(d["yv"]), ap=-np.nan_to_num(d["ap"], nan=1.0), vb=d["vb"])
    return c


def score_edges(ref, est, tol):
    h, f = SE.score(ref, est, tol)
    return h, len(ref), len(est)


if __name__ == "__main__":
    mode, which = sys.argv[1], sys.argv[2]
    if mode == "cache":
        cache(which); sys.exit()
    T = load(which)
    print(f"{which}: n={len(T)}")
    # frame AUC per track and pooled
    print("candidate   meanAUC   per track")
    for k in ("vabs", "vrel", "vo", "mix", "yv", "ap", "vb"):
        a = []
        for name, d in T:
            truth = on_rule(d["truth"]); a.append(VF.auc(cands(d)[k], truth))
        print(f"{k:8s}   {np.nanmean(a):.3f}    " + " ".join(f"{x:.2f}" for x in a))
    # thresholded: candidate ON when >= thr (vrel/vo absolute dB; vabs = p95 rule), states >= 4 s
    THR = {"vrel": [-14, -11, -8], "yv": [0.2, 0.3, 0.4, 0.5, 0.6], "vb": [-15, -12, -9, -6]}
    print("\ncandidate thr   frame acc   entry/exit F@2s (P / R)   F@1s")
    for k, ts in THR.items():
        for t in ts:
            acc = []; H2 = R = E = H1 = 0
            for name, d in T:
                truth = on_rule(d["truth"]); c = cands(d)[k]
                on = SE.fill_short(c >= t, int(SE.MIN_STATE / SE.HOP))
                acc.append(np.mean(on == truth))
                re_, es = edges(truth), edges(on)
                h, nr, ne = score_edges(re_, es, 2.0); H2 += h; R += nr; E += ne
                H1 += score_edges(re_, es, 1.0)[0]
            P2, R2 = H2 / max(1, E), H2 / max(1, R); P1, R1 = H1 / max(1, E), H1 / max(1, R)
            print(f"{k:6s} {t:+6.1f}    {np.mean(acc):.3f}      {2*P2*R2/max(1e-9,P2+R2):.2f} ({P2:.2f} / {R2:.2f})   "
                  f"{2*P1*R1/max(1e-9,P1+R1):.2f}   edges true {R} est {E}")
