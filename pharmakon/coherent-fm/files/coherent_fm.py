"""Grouping by common frequency motion (2026-11-24). Private research file.
Finding behind it: the pitch-wobble cue separates voice from steady instruments on clean stems
(AUC 0.85) but only 0.74 in the mix, because overlapping partials beat and make the measured pitch
of steady instruments wobble (synth wobble > 8 cents: 5 % clean -> 16 % in the mix).
A real pitch movement (vibrato, scoop) shifts EVERY harmonic of the sound by the same number of cents
at the same time; beating with a neighbour shifts single partials on their own.
Per frame (YIN grid) and harmonic h = 1..8: instantaneous frequency of the peak near h*f0 by the
phase vocoder (2048 / hop 512), as the fundamental it implies, in cents; each harmonic's track minus
its own 0.36 s running median = its movement r_h(t). Over +-0.17 s:
  common(t)     amplitude-weighted median of r_h(t) over the harmonics = the movement they share
  coh_wobble    std of common(t) (cents): the coherent wobble
  indep_wobble  amplitude-weighted mean over harmonics of std(r_h - common) (cents)
  coh_ratio     var(common) / (var(common) + mean var(r_h - common))
  plain_wobble  the old measure: std of the note-removed YIN pitch (as phys_table vib_depth)
Usage: python coherent_fm.py synth | A | B | report"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy import signal
from scipy.ndimage import median_filter
import voice_ref as VR, vdet_cache as VC, vdet_eval as E, stems_bench as SB

OUT = r"<local>/cohfm"
SRCS = ("voice", "synth", "keys", "guitar", "strings", "winds")
FEATS = ("plain_wobble", "coh_wobble", "indep_wobble", "coh_ratio", "n_harm")
NH, W = 8, 15
MAX_PER = 3000


def measure(x, sr, f0):
    n = len(f0); v = f0 > 0; sh = E.SHIFT; nfft, hop = 2048, VR.HOP
    o = {k: np.full(n, np.nan) for k in FEATS}
    if v.sum() < 20: return o
    f, _, Z = signal.stft(x.astype(np.float32), sr, nperseg=nfft, noverlap=nfft - hop)
    A = np.abs(Z); ph = np.angle(Z); df = f[1] - f[0]
    # implied fundamental of each harmonic, cents, and its level
    C = np.full((n, NH), np.nan); Lv = np.full((n, NH), np.nan)
    for t in np.flatnonzero(v):
        c = t + sh
        if c < 1 or c >= A.shape[1]: continue
        for h in range(1, NH + 1):
            kc = h * f0[t] / df
            if kc + 2 >= len(f): break
            lo, hi = int(max(1, np.floor(kc * 2 ** (-40 / 1200)))), int(np.ceil(kc * 2 ** (40 / 1200)))
            k = lo + int(np.argmax(A[lo:hi + 1, c]))
            d = ph[k, c] - ph[k, c - 1] - 2 * np.pi * k * hop / nfft
            d = (d + np.pi) % (2 * np.pi) - np.pi
            fi = (k + d * nfft / (2 * np.pi * hop)) * sr / nfft
            if fi > 0:
                C[t, h - 1] = 1200 * np.log2(fi / h); Lv[t, h - 1] = A[k, c]
    cents = np.where(v, 1200 * np.log2(np.maximum(f0, 1)), np.nan)
    note = median_filter(np.nan_to_num(cents, nan=0.0), size=31, mode="nearest")
    res = np.where(np.isnan(cents), np.nan, cents - note); res[np.abs(res) > 150] = np.nan
    R = np.full_like(C, np.nan)
    for h in range(NH):
        ch = C[:, h]; ok = ~np.isnan(ch)
        if ok.sum() < 10: continue
        med = median_filter(np.where(ok, ch, np.interp(np.arange(n), np.flatnonzero(ok), ch[ok])), size=31, mode="nearest")
        r = ch - med; r[np.abs(r) > 150] = np.nan; R[:, h] = r
    for t in np.flatnonzero(v):
        seg = res[max(0, t - W):t + W + 1]; seg = seg[~np.isnan(seg)]
        if len(seg) >= 10: o["plain_wobble"][t] = float(np.std(seg - seg.mean()))
        Rs = R[max(0, t - W):t + W + 1]; Ls = Lv[max(0, t - W):t + W + 1]
        good = np.sum(~np.isnan(Rs), 0) >= 0.8 * len(Rs)
        if good.sum() < 3: continue
        Rs, Ls = Rs[:, good], np.nan_to_num(Ls[:, good])
        wts = np.nanmedian(np.where(np.isnan(Rs), np.nan, Ls), 0); wts = wts / (wts.sum() + 1e-12)
        common = np.array([np.average(np.nan_to_num(row), weights=wts * ~np.isnan(row) + 1e-12) for row in Rs])
        dev = Rs - common[:, None]
        vc = np.var(common); vi = np.nansum(wts * np.nanvar(dev, 0))
        o["coh_wobble"][t] = float(np.sqrt(vc)); o["indep_wobble"][t] = float(np.sqrt(vi))
        o["coh_ratio"][t] = float(vc / (vc + vi + 1e-12)); o["n_harm"][t] = float(good.sum())
    return o


def synth_check():
    sr = 44100; T = 5.0; t = np.arange(int(T * sr)) / sr; rng = np.random.default_rng(2)
    def saw(fr):
        return 2 * np.mod(np.cumsum(fr) / sr, 1.0) - 1
    # 1. synth: steady 220 Hz saw; 2. same + a steady interferer near its 3rd harmonic (beating)
    # 3. voice: vibrato 5.5 Hz +-30 cents through 3 formants; 4. same + the same interferer
    syn = signal.sosfilt(signal.butter(2, 3000 / (sr / 2), output="sos"), saw(np.full(len(t), 220.0)))
    interf = 0.5 * np.sin(2 * np.pi * 663.0 * t) + 0.4 * np.sin(2 * np.pi * 437.0 * t)
    fv = 220 * 2 ** (30 / 1200 * np.sin(2 * np.pi * 5.5 * t + 0.3 * np.cumsum(rng.normal(0, 0.01, len(t)))))
    ph = np.cumsum(2 * np.pi * fv / sr); src = (np.mod(ph, 2 * np.pi) < 0.25).astype(float); src -= src.mean()
    voc = src
    for F, Bw in ((700, 90), (1200, 110), (2600, 160)):
        r = np.exp(-np.pi * Bw / sr); th = 2 * np.pi * F / sr
        voc = signal.lfilter([1], [1, -2 * r * np.cos(th), r * r], voc)
    norm = lambda y: y / np.sqrt(np.mean(y ** 2))
    cases = {"synth steady": norm(syn), "synth + beating neighbours": norm(syn) + norm(interf) * 0.6,
             "voice vibrato": norm(voc), "voice vibrato + beating neighbours": norm(voc) + norm(interf) * 0.6}
    for name, y in cases.items():
        f0, _ = VR.yin(norm(syn) if name.startswith("synth") else norm(voc), sr)   # the true pitch path
        M = measure(y, sr, f0); m = f0 > 0
        print(f"{name:36s} " + "  ".join(f"{k} {np.nanmedian(M[k][m]):.2f}" for k in FEATS))


def step(which):
    import phys_table as PT
    rows = []; rng = np.random.default_rng(0)
    for set_ in ("dev", "extra"):
        for name, d in VC.load(set_):
            D = dict(np.load(SB.cpath(set_, name))); sr = int(D["sr"])
            if which == "A":
                for s in SRCS:
                    if f"src_{s}" not in D: continue
                    x = D[f"src_{s}"].astype(float); f0, _ = VR.yin(x, sr)
                    idx = np.flatnonzero(f0 > 0)
                    if len(idx) < 200: continue
                    M = measure(x, sr, f0)
                    pick = np.sort(rng.choice(idx, min(MAX_PER, len(idx)), replace=False))
                    rows += [{"set": set_, "track": name, "source": s, "frame": int(t), **{k: M[k][t] for k in FEATS}} for t in pick]
                print("A", set_, name, flush=True)
            else:
                T = dict(np.load(os.path.join(PT.OUT, set_ + "_" + os.path.basename(VC.path(set_, name)))))
                f0 = T["f0"]; S = np.stack([T[f"share_{g}"] for g in PT.GROUPS], 1); own = np.argmax(S, 1); osh = S.max(1)
                M = measure(D["mix"].astype(float), sr, f0)
                for s in SRCS:
                    idx = np.flatnonzero((f0 > 0) & (own == PT.GROUPS.index(s)) & (osh >= 0.6))
                    if len(idx) < 50: continue
                    pick = np.sort(rng.choice(idx, min(MAX_PER, len(idx)), replace=False))
                    rows += [{"set": set_, "track": name, "source": s, "frame": int(t), **{k: M[k][t] for k in FEATS}} for t in pick]
                print("B", set_, name, flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, f"cohfm_{which}.csv"), index=False)


def report():
    from vocal_feature import auc
    R = {}
    for tag in ("A", "B"):
        D = pd.read_csv(os.path.join(OUT, f"cohfm_{tag}.csv")); R[tag] = {}
        print(f"\n[{tag}] frames:", D.groupby("source").size().to_dict())
        for k in FEATS[:4]:
            med = {s: float(np.nanmedian(D[D.source == s][k])) for s in SRCS if (D.source == s).sum() >= 30}
            v = D[D.source == "voice"][k].dropna().to_numpy()
            res = {}
            for other in ("all", "synth", "keys", "guitar", "winds"):
                o = (D[D.source != "voice"] if other == "all" else D[D.source == other])[k].dropna().to_numpy()
                if len(v) >= 30 and len(o) >= 30:
                    res[other] = float(auc(np.r_[v, o], np.r_[np.ones(len(v)), np.zeros(len(o))]))
            R[tag][k] = {"median": med, "auc": res}
            print(f"[{tag}] {k:13s} AUC " + "  ".join(f"{o} {a:.3f}" for o, a in res.items()) + "   medians " + " / ".join(f"{s} {m:.2f}" for s, m in med.items()))
        for s in ("synth", "keys", "voice"):
            sub = D[D.source == s]
            if len(sub):
                print(f"[{tag}] {s:6s} share > 8 cents: plain {np.mean(sub.plain_wobble > 8):.0%}  coherent {np.mean(sub.coh_wobble > 8):.0%}")
    json.dump(R, open(os.path.join(OUT, "cohfm_report.json"), "w"), indent=1)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    {"synth": synth_check, "A": lambda: step("A"), "B": lambda: step("B"), "report": report}[sys.argv[1]]()
