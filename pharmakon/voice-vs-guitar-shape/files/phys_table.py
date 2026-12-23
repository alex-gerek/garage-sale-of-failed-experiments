"""Physics table for the 'who is this pitched sound' model (2026-11-24, Lex: own ML as a research
instrument, combined with the maths). One row = one frame where YIN on the split 3.3 vocal hears a
pitch (60 s excerpts of vdet_cache, dev + extra sets).
Label = whose harmonics sit on that pitch: comb energy at the YIN f0 measured on every Suno stem
separately; the stem group with the largest share owns the frame.
  groups: voice (lead + backing vocals), synth, keys, guitar, strings, winds (brass + woodwinds),
          other; drums / percussion / bass stems are left out (not melodic owners of a comb)
Features (all PHARMAKON's own measurements, ~60): the vdet / voice_cues set, plus harmonic profile
h1..h8, odd/even balance, inharmonicity, spectral shape and cepstrum of the split vocal, high-band
noise, jitter, shimmer, vibrato depth/rate, glide, time since note start, side/mid of the comb,
and 1 s context means of the key ones.
Output: <local>/phys_table.csv (+ one .npz per track as cache).
Usage: python phys_table.py"""
import sys, os, io, re, glob, zipfile, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
from scipy import signal
from scipy.ndimage import uniform_filter1d, median_filter
import vdet_cache as VC, vdet_eval as E, vdet_fit as FT, sep_pitch as SP
from hybrid_bin_eval import STFT

OUT = r"<local>/phys"
GROUPS = ("voice", "synth", "keys", "guitar", "strings", "winds", "other")
SKIP = ("drum", "percussion", "bass")


def group_of(fname):
    n = os.path.basename(fname).lower()
    if "vocal" in n: return "voice"
    if any(k in n for k in SKIP): return None
    for g, keys in (("synth", ("synth",)), ("keys", ("keyboard", "piano", "keys")), ("guitar", ("guitar",)),
                    ("strings", ("string",)), ("winds", ("brass", "woodwind", "sax", "flute"))):
        if any(k in n for k in keys): return g
    return "other"


def load_groups(stems, a, b):
    out = {}
    if stems.lower().endswith(".zip"):
        z = zipfile.ZipFile(stems)
        items = [(m, lambda m=m: io.BytesIO(z.read(m))) for m in z.namelist() if m.lower().endswith((".wav", ".mp3"))]
    else:
        items = [(p, lambda p=p: p) for p in glob.glob(os.path.join(stems, "*")) if p.lower().endswith((".wav", ".mp3"))]
    for name, opener in items:
        g = group_of(name)
        if g is None: continue
        y, sr = sf.read(opener(), always_2d=True); y = y.mean(1)[a:b]
        if g in out:
            n = min(len(out[g]), len(y)); out[g] = out[g][:n] + y[:n]
        else:
            out[g] = y
    return out, sr


def comb_energy(y, sr, f0s):
    Z, M = E.comb_mask(y, sr, f0s)
    return np.sum(np.abs(Z * M) ** 2, 0)


def physics(ev, xs, sr, f0):
    """New per-frame physics on the YIN grid (frame t <-> STFT column t + SHIFT)."""
    n = len(f0); sh = E.SHIFT
    f, _, ZL = signal.stft(xs[:, 0], sr, **STFT); _, _, ZR = signal.stft(xs[:, 1], sr, **STFT)
    Mx = np.abs(0.5 * (ZL + ZR)); Sx = np.abs(0.5 * (ZL - ZR))
    _, _, ZV = signal.stft(ev, sr, **STFT); V = np.abs(ZV)
    df = f[1] - f[0]
    o = {k: np.full(n, np.nan) for k in
         [f"h{i}" for i in range(1, 9)] + ["odd_even", "inharm", "v_centroid", "v_flatness", "hf_noise",
                                            "comb_side", "shimmer"] + [f"cep{i}" for i in range(1, 9)]}
    band = (f >= 150) & (f <= 8000)
    hf = (f >= 5000) & (f <= 12000)
    lev = np.full(n, np.nan)
    for t in range(n):
        c = t + sh
        if c >= Mx.shape[1] or f0[t] <= 0: continue
        k0 = f0[t] / df
        amps = []; dev = []; wts = []
        for h in range(1, 9):
            kc = h * k0
            if kc + 2 >= len(f): amps.append(np.nan); continue
            lo, hi = int(max(1, np.floor(kc * 2 ** (-40 / 1200)))), int(np.ceil(kc * 2 ** (40 / 1200)))
            seg = Mx[lo:hi + 1, c]; j = lo + int(np.argmax(seg))
            amps.append(Mx[j, c])
            if h >= 2 and 1 <= j < len(f) - 1:
                a_, b_, g_ = np.log(Mx[j - 1:j + 2, c] + 1e-12); den = a_ - 2 * b_ + g_
                pj = j + (0.5 * (a_ - g_) / den if den < 0 else 0.0)
                if pj > 0:
                    dev.append(abs(1200 * np.log2(pj / kc))); wts.append(Mx[j, c])
        amps = np.array(amps, float)
        db = 20 * np.log10(amps + 1e-12); ref = np.nanmean(db)
        for i in range(8): o[f"h{i + 1}"][t] = db[i] - ref
        odd, even = np.nansum(amps[0::2] ** 2), np.nansum(amps[1::2] ** 2)
        o["odd_even"][t] = 10 * np.log10((odd + 1e-12) / (even + 1e-12))
        if wts: o["inharm"][t] = float(np.average(dev, weights=wts))
        vb = V[band, c]; p = vb ** 2 + 1e-18
        o["v_centroid"][t] = float(np.sum(f[band] * p) / np.sum(p))
        o["v_flatness"][t] = float(np.exp(np.mean(np.log(p))) / np.mean(p))
        ks = (np.arange(1, 17) * k0).round().astype(int); ks = ks[(ks > 0) & (ks < len(f))]
        harm = np.sum(Mx[ks, c] ** 2)
        o["hf_noise"][t] = 10 * np.log10((np.sum(Mx[hf, c] ** 2) + 1e-12) / (harm + 1e-12))
        o["comb_side"][t] = 10 * np.log10((np.sum(Sx[ks, c] ** 2) + 1e-12) / (harm + 1e-12))
        lev[t] = 10 * np.log10(harm + 1e-12)
        cep = np.fft.irfft(np.log(V[:, c] + 1e-9))
        for i in range(8): o[f"cep{i + 1}"][t] = cep[i + 1]
    o["shimmer"] = np.r_[np.nan, np.abs(np.diff(lev))]
    cents = np.where(f0 > 0, 1200 * np.log2(np.maximum(f0, 1)), np.nan)
    o["log_f0"] = np.where(f0 > 0, np.log2(np.maximum(f0, 1)), np.nan)
    o["jitter"] = np.r_[np.nan, np.abs(np.diff(cents))]
    # vibrato (as in PTS: remove the note with a running median of ~0.36 s, then measure the swing
    # over +-0.17 s; jumps > 150 cents are octave errors or note changes and are left out) and glide
    hop_s = VR_HOP() / sr
    note = median_filter(np.nan_to_num(cents, nan=0.0), size=31, mode="nearest")
    res = np.where(np.isnan(cents), np.nan, cents - note)
    res[np.abs(res) > 150] = np.nan
    w = 15
    vib_d = np.full(n, np.nan); vib_r = np.full(n, np.nan); glide = np.full(n, np.nan); since = np.full(n, np.nan)
    run = 0
    for t in range(n):
        run = run + 1 if f0[t] > 0 else 0
        since[t] = run * hop_s
        if f0[t] <= 0: continue
        seg = res[max(0, t - w):t + w + 1]; seg = seg[~np.isnan(seg)]
        if len(seg) >= 10:
            r = seg - seg.mean()
            vib_d[t] = float(np.std(r))
            vib_r[t] = np.sum(np.diff(np.sign(r)) != 0) / 2 / (len(seg) * hop_s)
        nt = note[max(0, t - w):t + w + 1]
        if len(nt) >= 10 and np.all(f0[max(0, t - w):t + w + 1] > 0):
            glide[t] = float(np.polyfit(np.arange(len(nt)) * hop_s, nt, 1)[0])
    o.update(vib_depth=vib_d, vib_rate=vib_r, glide=glide, since_onset=since)
    return o


def VR_HOP():
    import voice_ref as VR
    return VR.HOP


CTX = ("erel", "gate", "hnr_hi", "center", "vib_depth", "hf_noise", "inharm", "v_flatness", "h2", "cvo")


GUITAR = ("decay_from_peak", "level_slope", "level_fit_resid", "attack_jump", "bright_slope", "note_age")


def note_shape(xs, sr, f0):
    """(2026-11-24, voice vs guitar) How the note's level and brightness move after its start.
    A plucked string is struck once (a sharp jump, a pick noise burst) and then rings down freely:
    its comb level falls steadily from the onset peak and its upper partials die first, so the
    brightness falls too. A voice is fed by the breath the whole time: level holds or swells.
    Notes = runs of YIN-voiced frames, gaps of <= 2 frames bridged, a new note where the pitch
    moves > 100 cents. Per frame:
      decay_from_peak  comb level now minus its maximum since the note start (dB, <= 0)
      level_slope      slope of the comb level over the last 12 frames (~140 ms), dB/s
      level_fit_resid  how far the level is from a straight dB line since the note start (dB)
      attack_jump      largest level rise in the first 3 frames of the note (dB per frame)
      bright_slope     slope of the comb's energy-weighted frequency over 12 frames, octaves/s
      note_age         time since the note start (s)"""
    n = len(f0); hop_s = VR_HOP() / sr; sh = E.SHIFT
    f, _, ZL = signal.stft(xs[:, 0], sr, **STFT); _, _, ZR = signal.stft(xs[:, 1], sr, **STFT)
    A = np.abs(0.5 * (ZL + ZR)); df = f[1] - f[0]
    lev = np.full(n, np.nan); bri = np.full(n, np.nan)
    for t in range(n):
        c = t + sh
        if f0[t] <= 0 or c >= A.shape[1]: continue
        ks = (np.arange(1, 17) * f0[t] / df).round().astype(int); ks = ks[(ks > 0) & (ks < len(f))]
        e = A[ks, c] ** 2
        lev[t] = 10 * np.log10(e.sum() + 1e-12)
        bri[t] = np.log2(np.sum(f[ks] * e) / (e.sum() + 1e-12) + 1e-9)
    cents = np.where(f0 > 0, 1200 * np.log2(np.maximum(f0, 1)), np.nan)
    sm = np.full(n, np.nan); v = np.flatnonzero(f0 > 0)
    if len(v): sm[v] = median_filter(cents[v], size=5, mode="nearest")   # smoothed over voiced frames
    start = np.full(n, -1); s = -1; last = -100; ref = np.nan
    for t in range(n):
        if f0[t] <= 0: continue
        if t - last > 8 or s < 0 or abs(sm[t] - ref) > 150:            # gap > ~90 ms or a new note
            s = t
        ref = sm[t] if np.isnan(ref) or t == s else 0.8 * ref + 0.2 * sm[t]
        last = t; start[t] = s
    o = {k: np.full(n, np.nan) for k in GUITAR}
    for t in range(n):
        s = start[t]
        if s < 0 or np.isnan(lev[t]): continue
        seg = lev[s:t + 1]; ok = ~np.isnan(seg)
        o["note_age"][t] = (t - s) * hop_s
        o["decay_from_peak"][t] = lev[t] - np.nanmax(seg)
        first = lev[s:min(t + 1, s + 4)]
        if np.sum(~np.isnan(first)) >= 2: o["attack_jump"][t] = float(np.nanmax(np.diff(first)))
        if ok.sum() >= 5:
            x = np.flatnonzero(ok); pf = np.polyfit(x, seg[ok], 1)
            o["level_fit_resid"][t] = float(np.std(seg[ok] - np.polyval(pf, x)))
        w0 = max(s, t - 11)
        for key, arr, scale in (("level_slope", lev, 1.0), ("bright_slope", bri, 1.0)):
            ww = arr[w0:t + 1]; okw = ~np.isnan(ww)
            if okw.sum() >= 5:
                o[key][t] = float(np.polyfit(np.flatnonzero(okw) * hop_s, ww[okw], 1)[0]) * scale
    return o


def track(which, name, d, stems):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, which + "_" + os.path.basename(VC.path(which, name)))
    if os.path.exists(p):
        out = dict(np.load(p, allow_pickle=False))
        if out.get("note_v", 0) < 2:                       # add / refresh the note-shape features
            xs, _ = VC.excerpt_mix(d); m = out["f0"] > 0
            out.update(note_shape(xs, int(d["sr"]), out["f0"]))
            for k in ("decay_from_peak", "level_slope"):
                out[f"{k}@1s"] = FT.ctx(out[k], m, 87)
            out["note_v"] = np.array(2)
            np.savez(p, **out)
        return out
    F = E.features(which, name, d); F.update(FT.cue_feats(which, name, d, F))
    sr = int(d["sr"]); f0 = F["f0"]; n = len(f0)
    xs, _ = VC.excerpt_mix(d)
    ph = physics(d["ev"].astype(float), xs, sr, f0)
    G, ssr = load_groups(stems, int(d["a"]), int(d["b"]))
    f0s = np.r_[np.zeros(E.SHIFT), f0]
    ce = {g: comb_energy(y, ssr, f0s)[E.SHIFT:E.SHIFT + n] for g, y in G.items()}
    tot = sum(ce.values()) + 1e-20
    share = {g: np.r_[ce[g], np.zeros(max(0, n - len(ce[g])))][:n] / np.r_[tot, np.ones(max(0, n - len(tot)))][:n] for g in ce}
    out = {k: F[k][:n] for k in ("f0", "ap", "erel", "eabs", "cvo", "ctake", "gate", "ref", "gain") + FT.CUES}
    out.update({k: v[:n] for k, v in ph.items()})
    out.update({k: v[:n] for k, v in note_shape(xs, sr, f0).items()})
    m = f0 > 0
    for k in ("decay_from_peak", "level_slope"):
        out[f"{k}@1s"] = FT.ctx(out[k], m, 87)
    for k in CTX:
        out[f"{k}@1s"] = FT.ctx(out[k], m, 87)
    out["voiced_density@1s"] = uniform_filter1d(m.astype(float), 87)
    for g in GROUPS:
        out[f"share_{g}"] = share.get(g, np.zeros(n))
    np.savez(p, **out)
    return out


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rows = []; header = None
    for which in ("dev", "extra"):
        stems_of = {n: s for n, _, s in VC.set_tracks(which)}
        for name, d in VC.load(which):
            T = track(which, name, d, stems_of[name])
            m = T["f0"] > 0
            feats = [k for k in T if not k.startswith("share_") and k not in ("f0", "ref", "gain", "note_v")]
            if header is None:
                header = ["set", "track", "frame", "t_s"] + feats + ["owner", "owner_share"] + [f"share_{g}" for g in GROUPS] + ["ref_voiced", "cut_helps"]
            S = np.stack([T[f"share_{g}"] for g in GROUPS], 1)
            own = np.argmax(S, 1)
            for t in np.flatnonzero(m):
                rows.append([which, name, t, round(t * VR_HOP() / int(d["sr"]), 3)] + [float(T[k][t]) for k in feats]
                            + [GROUPS[own[t]], float(S[t, own[t]])] + [float(S[t, i]) for i in range(len(GROUPS))]
                            + [("" if np.isnan(T["ref"][t]) else int(T["ref"][t] > 0)), int(T["gain"][t] > 0)])
            print("done", which, name, int(m.sum()), "frames;", "owners", {g: int(np.sum(own[m] == i)) for i, g in enumerate(GROUPS)}, flush=True)
    with open(os.path.join(OUT, "phys_table.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(header)
        for r in rows:
            w.writerow([("" if isinstance(v, float) and np.isnan(v) else (round(v, 5) if isinstance(v, float) else v)) for v in r])
    print("rows", len(rows), "columns", len(header))
