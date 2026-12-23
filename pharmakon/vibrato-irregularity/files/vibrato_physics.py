"""Two physical properties of vibrato that could tell a voice from a synth (2026-11-24, Lex).
Private research file.
A. Vibrato irregularity. A synth LFO is a perfect sine with fixed rate and depth; a singer's
   vibrato drifts from cycle to cycle. On the pitch residual (cents minus a 0.36 s running median),
   cycles are cut at upward zero crossings; over +-0.6 s:
     vib_rate_cv    std / mean of the cycle durations
     vib_depth_cv   std / mean of the cycle peak-to-peak depths
     vib_sine_resid share of the residual's variance NOT explained by one best-fit sine
   Only where vibrato is present: 3-9 Hz, at least 3 cycles, median depth >= 8 cents.
B. AM-FM coupling ("the vibrato scans the vocal tract"). When the pitch swings, every harmonic
   slides along the resonance it sits on: on a rising slope it gets louder as the pitch rises, on a
   falling slope quieter. A vocal tract has several resonances, so the signs differ from harmonic to
   harmonic; a synth with one fixed low-pass filter moves them all the same way (or not at all).
   Per harmonic h = 1..10 the level (dB) is correlated with the pitch residual over +-0.3 s:
     amfm_spread    std of the correlations across harmonics
     amfm_signmix   share of the (level-weighted) harmonics whose sign is the minority sign
     amfm_mean      mean correlation
Steps (as voice_passport): A on each clean Suno stem alone; B in the mix at frames whose comb has a
clear owner, pitch = YIN on the split 3.3 vocal.
Usage: python vibrato_physics.py synth | A | B | report"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy import signal
from scipy.ndimage import median_filter
import voice_ref as VR, vdet_cache as VC, vdet_eval as E, stems_bench as SB

OUT = r"<local>/vibrato"
SRCS = ("voice", "synth", "keys", "guitar", "strings", "winds")
FEATS = ("vib_present", "vib_rate", "vib_depth", "vib_rate_cv", "vib_depth_cv", "vib_sine_resid",
         "amfm_spread", "amfm_signmix", "amfm_mean")
MAX_PER = 3000


def measure(x, sr, f0):
    n = len(f0); fr = sr / VR.HOP; v = f0 > 0
    o = {k: np.full(n, np.nan) for k in FEATS}
    if v.sum() < 20: return o
    cents = np.where(v, 1200 * np.log2(np.maximum(f0, 1)), np.nan)
    note = median_filter(np.nan_to_num(cents, nan=0.0), size=31, mode="nearest")
    r = np.where(v, cents - note, np.nan); r[np.abs(r) > 150] = np.nan
    f, _, Z = signal.stft(x, sr, nperseg=2048, noverlap=2048 - VR.HOP)
    A = 20 * np.log10(np.abs(Z) + 1e-9); df = f[1] - f[0]; sh = E.SHIFT
    # harmonic levels per frame (h = 1..10), NaN outside voiced frames
    H = np.full((n, 10), np.nan)
    for t in np.flatnonzero(v):
        c = t + sh
        if c >= A.shape[1]: continue
        for h in range(1, 11):
            kc = h * f0[t] / df
            if kc + 2 >= len(f): break
            lo, hi = int(max(1, np.floor(kc * 2 ** (-40 / 1200)))), int(np.ceil(kc * 2 ** (40 / 1200)))
            H[t, h - 1] = A[lo:hi + 1, c].max()
    wa, wb = int(0.6 * fr), int(0.3 * fr)
    tt = np.arange(n) / fr
    for t in np.flatnonzero(v):
        seg = r[max(0, t - wa):t + wa + 1]; ts = tt[max(0, t - wa):t + wa + 1]
        ok = ~np.isnan(seg)
        if ok.sum() < 0.8 * len(seg) or len(seg) < 2 * wa: continue
        s = np.interp(ts, ts[ok], seg[ok]); s = s - s.mean()
        up = np.flatnonzero((s[:-1] < 0) & (s[1:] >= 0))
        if len(up) < 4: continue
        per = np.diff(up) / fr
        depth = np.array([s[a:b].max() - s[a:b].min() for a, b in zip(up[:-1], up[1:])])
        rate = 1 / np.median(per)
        if not (3 <= rate <= 9) or np.median(depth) < 8:
            o["vib_present"][t] = 0; continue
        o["vib_present"][t] = 1; o["vib_rate"][t] = rate; o["vib_depth"][t] = np.median(depth)
        o["vib_rate_cv"][t] = np.std(per) / np.mean(per)
        o["vib_depth_cv"][t] = np.std(depth) / np.mean(depth)
        w = 2 * np.pi * rate; M = np.c_[np.sin(w * ts), np.cos(w * ts), np.ones(len(ts))]
        coef, *_ = np.linalg.lstsq(M, s, rcond=None)
        o["vib_sine_resid"][t] = float(np.var(s - M @ coef) / (np.var(s) + 1e-9))
        # AM-FM coupling over +-0.3 s
        sl = slice(max(0, t - wb), t + wb + 1)
        rr = r[sl]; Hs = H[sl]
        cs, ws = [], []
        for h in range(10):
            a = Hs[:, h]; okh = ~np.isnan(a) & ~np.isnan(rr)
            if okh.sum() < 0.8 * len(rr) or np.std(a[okh]) < 1e-6 or np.std(rr[okh]) < 1e-6: continue
            cs.append(np.corrcoef(a[okh], rr[okh])[0, 1]); ws.append(10 ** (np.nanmedian(a) / 20))
        if len(cs) >= 4:
            cs, ws = np.array(cs), np.array(ws)
            o["amfm_spread"][t] = float(np.std(cs)); o["amfm_mean"][t] = float(np.mean(cs))
            pos = ws[cs > 0].sum(); neg = ws[cs < 0].sum()
            o["amfm_signmix"][t] = float(min(pos, neg) / (pos + neg + 1e-12))
    return o


def synth_check():
    """Known answers: an LFO-vibrato synth through one fixed low-pass, and a 'voice' (glottal pulses
    through three formants) with drifting vibrato."""
    sr = 44100; T = 6.0; t = np.arange(int(T * sr)) / sr; rng = np.random.default_rng(1)
    # synth: sawtooth, LFO 5.5 Hz, 30 cents, fixed 1.5 kHz low-pass
    f_syn = 220 * 2 ** (30 / 1200 * np.sin(2 * np.pi * 5.5 * t))
    saw = 2 * (np.mod(np.cumsum(f_syn) / sr, 1.0)) - 1
    syn = signal.sosfilt(signal.butter(2, 1500 / (sr / 2), output="sos"), saw)
    # voice: rate and depth drift (random walk), pulses through formants 700 / 1200 / 2600
    rate = 5.5 + np.cumsum(rng.normal(0, 0.002, len(t))); rate = np.clip(rate, 4.5, 6.8)
    dep = 30 + 10 * np.sin(2 * np.pi * 0.4 * t) + np.cumsum(rng.normal(0, 0.003, len(t)))
    f_v = 220 * 2 ** (dep / 1200 * np.sin(np.cumsum(2 * np.pi * rate / sr)))
    ph = np.cumsum(2 * np.pi * f_v / sr); src = (np.mod(ph, 2 * np.pi) < 0.25).astype(float); src -= src.mean()
    voc = src
    for F, Bw in ((700, 90), (1200, 110), (2600, 160)):
        rr = np.exp(-np.pi * Bw / sr); th = 2 * np.pi * F / sr
        voc = signal.lfilter([1], [1, -2 * rr * np.cos(th), rr * rr], voc)
    out = {}
    for name, y in (("synth (LFO, one low-pass)", syn), ("voice (drifting vibrato, 3 formants)", voc)):
        y = y / np.abs(y).max(); f0, _ = VR.yin(y, sr); M = measure(y, sr, f0); m = M["vib_present"] == 1
        out[name] = {k: float(np.nanmedian(M[k][m])) for k in FEATS[1:]}
        out[name]["vibrato frames"] = float(m.mean())
        print(name, {k: round(v, 3) for k, v in out[name].items()})
    return out


def step(which_signal):
    import phys_table as PT
    rows = []; rng = np.random.default_rng(0)
    for set_ in ("dev", "extra"):
        for name, d in VC.load(set_):
            D = dict(np.load(SB.cpath(set_, name))); sr = int(D["sr"])
            if which_signal == "A":
                for s in SRCS:
                    if f"src_{s}" not in D: continue
                    x = D[f"src_{s}"].astype(float); f0, _ = VR.yin(x, sr)
                    if (f0 > 0).sum() < 200: continue
                    M = measure(x, sr, f0)
                    idx = np.flatnonzero(~np.isnan(M["vib_present"]))
                    pick = np.sort(rng.choice(idx, min(MAX_PER, len(idx)), replace=False)) if len(idx) else idx
                    rows += [{"set": set_, "track": name, "source": s, "frame": int(t), **{k: M[k][t] for k in FEATS}} for t in pick]
                    print("A", set_, name, s, len(pick), flush=True)
            else:
                T = dict(np.load(os.path.join(PT.OUT, set_ + "_" + os.path.basename(VC.path(set_, name)))))
                f0 = T["f0"]; S = np.stack([T[f"share_{g}"] for g in PT.GROUPS], 1); own = np.argmax(S, 1); osh = S.max(1)
                M = measure(D["mix"].astype(float), sr, f0)
                for s in SRCS:
                    gi = PT.GROUPS.index(s)
                    idx = np.flatnonzero((f0 > 0) & (own == gi) & (osh >= 0.6) & ~np.isnan(M["vib_present"]))
                    pick = np.sort(rng.choice(idx, min(MAX_PER, len(idx)), replace=False)) if len(idx) else idx
                    rows += [{"set": set_, "track": name, "source": s, "frame": int(t), **{k: M[k][t] for k in FEATS}} for t in pick]
                print("B", set_, name, flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, f"vibrato_{which_signal}.csv"), index=False)


def report():
    from vocal_feature import auc
    R = {}
    for tag in ("A", "B"):
        D = pd.read_csv(os.path.join(OUT, f"vibrato_{tag}.csv"))
        vib = D[D.vib_present == 1]
        share = D.groupby("source").vib_present.mean().to_dict()
        print(f"\n[{tag}] share of pitched frames WITH vibrato:", {k: round(v, 3) for k, v in share.items()})
        print(f"[{tag}] vibrato frames:", vib.groupby("source").size().to_dict())
        R[tag] = {"vib_share": share, "n_vib": vib.groupby("source").size().to_dict(), "feat": {}}
        for k in FEATS[1:]:
            med = {s: float(np.nanmedian(vib[vib.source == s][k])) for s in SRCS if (vib.source == s).sum() >= 30}
            def pa(other):
                a = vib[vib.source == "voice"][k].dropna().to_numpy()
                b = (vib[vib.source != "voice"] if other == "all" else vib[vib.source == other])[k].dropna().to_numpy()
                if len(a) < 30 or len(b) < 30: return float("nan")
                x = auc(np.r_[a, b], np.r_[np.ones(len(a)), np.zeros(len(b))]); return float(x)
            R[tag]["feat"][k] = {"median": med, "auc_vs_all": pa("all"), "auc_vs_synth": pa("synth")}
            print(f"[{tag}] {k:15s} AUC voice vs all {R[tag]['feat'][k]['auc_vs_all']:.3f}  vs synth {R[tag]['feat'][k]['auc_vs_synth']:.3f}   medians "
                  + " / ".join(f"{s} {v:.3g}" for s, v in med.items()))
    json.dump(R, open(os.path.join(OUT, "vibrato_report.json"), "w"), indent=1)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    {"synth": synth_check, "A": lambda: step("A"), "B": lambda: step("B"), "report": report}[sys.argv[1]]()
