"""Whisper out of Drums (2026-11-24, Lex). Private research file.
cells_physics.py showed that unvoiced voice (whisper, breath, consonants) above 1.5 kHz can be told
from drums in the mix (AUC 0.84): it lasts longer, its noise is shaped by the mouth (formant peaks,
low flatness), it decays slowly and does not repeat on the beat grid.
Here: after the product split (with the kick step), every Drums bin above 1.5 kHz gets a whisper
probability from the physics of its 1/3-octave band and its frame, measured on the MIX; that share
of the bin moves from Drums to Vocals.
  feature maps: same definitions as cells_physics (dur_ms, attack_db, decay_db, periodic, syll,
                flat_hi, slope_hi, peaky), computed for every band x frame at once
  model:        HistGradientBoosting on the cells of cells.csv (P1: unvoiced voice vs drums);
                dev: trained on the other dev songs; extra: trained on all dev
  rule:         the readable depth-3 rule: duration > 190 ms and formant peak > 6 dB -> whisper
Scores: SI-SDR of Drums and Vocals against the Suno truth, change vs the product split (kick step
included), on the stems_bench cache (60 s excerpts).
Usage: python whisper_rule.py dev|extra"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, r"<local>/PHARMAKON")
import numpy as np, pandas as pd
from scipy import signal
import vdet_cache as VC, stems_bench as SB, sep_bench as B, kick_bass as KB, phys_model as PM
import cells_physics as CP

FEATS = ("dur_ms", "attack_db", "decay_db", "periodic", "syll", "flat_hi", "slope_hi", "peaky")
OUT = r"<local>/whisper"
N, HOP = CP.N, CP.HOP


def maps(mix, sr):
    """Feature maps: band features [nb, T] and frame features [T]; band index per bin."""
    f, Z = CP.spec(mix, sr); P = np.abs(Z) ** 2 + 1e-20; T = P.shape[1]; fr = sr / HOP
    hi = (f >= 1500) & (f <= 13000)
    flat = np.exp(np.mean(np.log(P[hi]), 0)) / np.mean(P[hi], 0)
    lf = np.log2(f[hi]); slope = np.linalg.lstsq(np.c_[lf, np.ones_like(lf)], 10 * np.log10(P[hi]), rcond=None)[0][0]
    L = np.log(P); C = np.fft.irfft(L, axis=0); C[30:-30] = 0
    Ls = 10 / np.log(10) * np.fft.rfft(C, axis=0).real[:len(f)]
    pkb = (f >= 1500) & (f <= 6000); peaky = Ls[pkb].max(0) - Ls[pkb].mean(0)
    bidx, nb = CP.band_index(f, 100, 16000)
    M = {k: np.full((nb, T), np.nan) for k in ("dur_ms", "attack_db", "decay_db", "periodic", "syll")}
    lags = np.arange(int(0.1 * fr), int(0.6 * fr) + 1); W1 = int(fr)
    mf = np.fft.rfftfreq(W1, 1 / fr); syl = (mf >= 2) & (mf <= 8); rng_ = (mf >= 0.5) & (mf <= 20)
    for b in range(nb):
        m = bidx == b
        if not m.any(): continue
        e = 10 * np.log10(P[m].sum(0))
        # duration: contiguous run within 6 dB of each frame's own level, searched up to 1 s each
        # side (vectorised: a running AND over the offsets)
        cap = int(fr)
        run = np.ones(T)
        for sgn in (1, -1):
            alive = np.ones(T, bool)
            for dd in range(1, cap + 1):
                idx = np.arange(T) + sgn * dd
                ok = (idx >= 0) & (idx < T)
                cmp = np.zeros(T, bool); cmp[ok] = e[idx[ok]] >= e[ok] - 6
                alive &= cmp
                if not alive.any(): break
                run += alive
        M["dur_ms"][b] = run / fr * 1000
        pad = np.r_[np.full(3, np.inf), e, np.full(3, np.inf)]
        prev = np.min(np.stack([pad[3 - j:3 - j + T] for j in (1, 2, 3)]), 0)
        nxt = np.min(np.stack([pad[3 + j:3 + j + T] for j in (1, 2, 3)]), 0)
        M["attack_db"][b] = e - prev; M["decay_db"][b] = e - nxt
        M["attack_db"][b][~np.isfinite(M["attack_db"][b])] = np.nan; M["decay_db"][b][~np.isfinite(M["decay_db"][b])] = np.nan
        for t0 in range(0, T, 8):
            t = t0
            seg = e[max(0, t - W1):t + W1 + 1]; seg = seg - seg.mean()
            per = (np.max([np.dot(seg[:-l], seg[l:]) for l in lags]) / np.dot(seg, seg)) if (len(seg) > lags[-1] + 5 and np.dot(seg, seg) > 0) else np.nan
            s2 = e[max(0, t - W1 // 2):max(0, t - W1 // 2) + W1]
            if len(s2) == W1:
                sp = np.abs(np.fft.rfft((s2 - s2.mean()) * np.hanning(W1))) ** 2; sy = sp[syl].sum() / (sp[rng_].sum() + 1e-12)
            else:
                sy = np.nan
            M["periodic"][b, t0:t0 + 8] = per; M["syll"][b, t0:t0 + 8] = sy
    return f, bidx, nb, M, {"flat_hi": flat, "slope_hi": slope, "peaky": peaky}


def X_at(M, Fr, b, t):
    return np.c_[[M[k][b, t] for k in FEATS[:5]] + [Fr[k][t] for k in FEATS[5:]]].T if np.ndim(b) else None


ALLNEG = "allneg" in sys.argv[2:]


def track_data(which, name):
    """Training cells. Default: cells_physics P1 cells (unvoiced voice vs drums). With 'allneg': every
    loud bin above 1.5 kHz, label = the voice owns >= 70 % of its power vs the voice has <= 10 %
    (whatever else owns it: drums, synth, keys, FX, cymbal tails ...)."""
    if ALLNEG:
        return track_data_allneg(which, name)
    p = os.path.join(OUT, f"{which}_{os.path.basename(VC.path(which, name))}")
    if os.path.exists(p):
        z = np.load(p, allow_pickle=True); return z["X"], z["y"], z["G"].item()
    D = dict(np.load(SB.cpath(which, name))); sr = int(D["sr"])
    f, bidx, nb, M, Fr = maps(D["mix"].astype(float), sr)
    cells = pd.read_csv(os.path.join(CP.OUT, "cells.csv"))
    c = cells[(cells.track == name) & cells.group.isin(["P1_voice_unvoiced", "P1_drums"])]
    b = bidx[c.k.to_numpy()]; t = np.minimum(c.t.to_numpy(), M["dur_ms"].shape[1] - 1)
    X = np.stack([M[k][b, t] for k in FEATS[:5]] + [Fr[k][t] for k in FEATS[5:]], 1)
    y = (c.group == "P1_voice_unvoiced").to_numpy(int)
    G = {"f": f, "bidx": bidx, "M": M, "Fr": Fr}
    os.makedirs(OUT, exist_ok=True); np.savez(p, X=X, y=y, G=np.array(G, dtype=object))
    return X, y, G


def track_data_allneg(which, name, per=6000):
    p = os.path.join(OUT, f"allneg_{which}_{os.path.basename(VC.path(which, name))}")
    if os.path.exists(p):
        z = np.load(p, allow_pickle=True); return z["X"], z["y"], z["G"].item()
    _, _, G = track_data_plain(which, name)
    D = dict(np.load(SB.cpath(which, name))); sr = int(D["sr"])
    f, Zm = CP.spec(D["mix"], sr)
    srcs = [k for k in SB.SOURCES if f"src_{k}" in D]
    P = {k: np.abs(CP.spec(D[f"src_{k}"], sr)[1]) ** 2 for k in srcs}
    T = min(Zm.shape[1], G["M"]["dur_ms"].shape[1], *(v.shape[1] for v in P.values()))
    tot = sum(v[:, :T] for v in P.values()) + 1e-20
    vs = (P["voice"][:, :T] / tot) if "voice" in P else np.zeros(tot.shape)
    loud = 10 * np.log10(np.abs(Zm[:, :T]) ** 2 + 1e-20)
    hi = ((f >= 1500) & (G["bidx"] >= 0))[:, None] & (loud > np.percentile(loud[f >= 1500], 99) - 50)
    rng = np.random.default_rng(0); X, y = [], []
    for lab, m in ((1, hi & (vs >= 0.7)), (0, hi & (vs <= 0.1))):
        ks, ts = np.nonzero(m)
        if len(ks) == 0: continue
        pick = rng.choice(len(ks), min(per, len(ks)), replace=False); k, t = ks[pick], ts[pick]
        b = G["bidx"][k]
        X.append(np.stack([G["M"][q][b, t] for q in FEATS[:5]] + [G["Fr"][q][t] for q in FEATS[5:]], 1)); y.append(np.full(len(k), lab))
    X, y = np.concatenate(X), np.concatenate(y)
    np.savez(p, X=X, y=y, G=np.array(G, dtype=object))
    return X, y, G


def track_data_plain(which, name):
    global ALLNEG
    a = ALLNEG; ALLNEG = False
    try:
        return track_data(which, name)
    finally:
        ALLNEG = a


def prob_map(model, G, T):
    f, bidx, M, Fr = G["f"], G["bidx"], G["M"], G["Fr"]
    nb = M["dur_ms"].shape[0]
    Xb = np.stack([np.stack([M[k][b] for k in FEATS[:5]] + [Fr[k] for k in FEATS[5:]], 1) for b in range(nb)])   # nb, T, F
    pb = model.predict_proba(Xb.reshape(-1, len(FEATS)))[:, 1].reshape(nb, -1) if model is not None else None
    return pb


def rule_map(G):
    M, Fr = G["M"], G["Fr"]
    return ((M["dur_ms"] > 190) & (Fr["peaky"][None, :] > 6.0)).astype(float)


def move(drums, vocals, sr, pb, bidx, f, gamma=1.0, thr=None):
    _, Z = CP.spec(drums, sr)
    T = min(Z.shape[1], pb.shape[1])
    m = np.zeros(Z.shape, np.float32)
    hi = (f >= 1500) & (bidx >= 0)
    p = pb[bidx[hi]][:, :T]
    p = np.nan_to_num(p)
    m[hi, :T] = (p >= thr).astype(float) if thr is not None else p ** gamma
    k = signal.istft(Z * m, sr, nperseg=N, noverlap=N - HOP)[1]
    K = np.zeros(len(drums)); j = min(len(drums), len(k)); K[:j] = k[:j]
    return drums - K, vocals + K


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "dev"
    dev = [n for n, _ in VC.load("dev")]
    data = {n: track_data("dev", n) for n in dev}
    tracks = dev if which == "dev" else [n for n, _ in VC.load(which)]
    V = ("product split (kick step)", "rule dur>190 & formant>6", "model p>=0.5", "model p>=0.7", "model soft p", "model soft p^2")
    TO_OTHER = "other" in sys.argv[2:]          # move to Other instead of Vocals: score Drums and Other
    rows = {k: [] for k in V}
    for name in tracks:
        X_t, y_t, G = data[name] if which == "dev" else track_data(which, name)
        tr = [n for n in dev if n != name]
        model = PM.hgb().fit(np.concatenate([data[n][0] for n in tr]), np.concatenate([data[n][1] for n in tr]))
        D = dict(np.load(SB.cpath(which, name))); sr = int(D["sr"])
        truth = {b: np.zeros(len(D["mix"])) for b in SB.BUSES}
        for k in SB.SOURCES:
            if f"src_{k}" in D: truth[SB.BUS_OF.get(k, "other")] += D[f"src_{k}"].astype(float)
        ed, eb, ev = D["est_drums"].astype(float), D["est_bass"].astype(float), D["est_vocals"].astype(float)
        if TO_OTHER: ev = D["est_other"].astype(float)
        K = KB.METHODS["gate 120 + rehpss t17"](eb, D["mix"].astype(float), sr); ed = ed + K
        pb = prob_map(model, G, None); rb = rule_map(G); f, bidx = G["f"], G["bidx"]
        dest = "other" if TO_OTHER else "vocals"
        sc = lambda d, v: (B.si_sdr(truth["drums"], d), B.si_sdr(truth[dest], v))
        rows[V[0]].append(sc(ed, ev))
        rows[V[1]].append(sc(*move(ed, ev, sr, rb, bidx, f, thr=0.5)))
        rows[V[2]].append(sc(*move(ed, ev, sr, pb, bidx, f, thr=0.5)))
        rows[V[3]].append(sc(*move(ed, ev, sr, pb, bidx, f, thr=0.7)))
        rows[V[4]].append(sc(*move(ed, ev, sr, pb, bidx, f, gamma=1.0)))
        rows[V[5]].append(sc(*move(ed, ev, sr, pb, bidx, f, gamma=2.0)))
        b0 = rows[V[0]][-1]
        print(f"{name[:22]:22s} drums {b0[0]:+5.1f} vocals {b0[1]:+5.1f} | " + "  ".join(f"{k[:12]}: {rows[k][-1][0] - b0[0]:+.2f}/{rows[k][-1][1] - b0[1]:+.2f}" for k in V[1:]), flush=True)
    base = np.array(rows[V[0]])
    print(f"\n{which}: variant                    drums mean / change / worst      vocals mean / change / worst    both >= 0")
    for k in V:
        r = np.array(rows[k]); dd = r[:, 0] - base[:, 0]; dv = r[:, 1] - base[:, 1]
        print(f"   {k:28s} {r[:, 0].mean():+6.2f} {dd.mean():+5.2f} {dd.min():+5.2f}     {r[:, 1].mean():+6.2f} {dv.mean():+5.2f} {dv.min():+5.2f}    {np.sum((dd >= -0.005) & (dv >= -0.005))}/{len(dd)}")
