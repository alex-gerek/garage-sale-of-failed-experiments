"""Stem masks as a point on the simplex (idea_stem_masks_simplex.md), 2026-12-20.
Private research file (never to GitHub).

A copy of the product split (remaster_engine.split_audio_to_stems, _split_block) with options,
scored on dev + extra (60 s excerpts, Suno stems as the ruler, as stems_bench.py):
  - SI-SDR per bus (mono, as sep_bench / stems_bench), change vs the product split per track
  - consistency: mix - (sum of the 4 buses), dB below the mix (stereo)
Variants:
  other_k     Other = harmonic - other_k * Vocals (product 0.85; 1.0 = shares sum to 1)
  low_side    where the harmonic Side below 150 Hz goes (product: nowhere; 'other')
  gamma       Aitchison power on the vocal/other share of the harmonic mid: m^g / (m^g + (1-m)^g)
  vscale      vocal share = vscale * m, Other gets the rest (0.85 = product Other, sum exact)
  smooth      average the vocal share over a (freq, time) window in 'fr' (sqrt) or 'ait' (log-ratio) space
Usage: python simplex_eval.py [variant names...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, r"<local>/PHARMAKON")
import numpy as np
from scipy import signal
from scipy.ndimage import median_filter, uniform_filter
import remaster_engine as R
import re, soundfile as sf
import sep_bench as B

# voice_ref.py is damaged on disk (2026-12-20: holds a git object from another project), so the
# set lists and cache paths of vdet_cache / stems_bench are read here directly.
VDET = r"<local>/vdet_cache"
SBENCH = r"<local>/stems_bench"
SETS = {"dev": r"<local>/dev_set.json", "extra": r"<local>/dev_set_extra.json"}
SOURCES = ("voice", "drums", "bass", "synth", "keys", "guitar", "strings", "winds", "other")
BUS_OF = {"voice": "vocals", "drums": "drums", "bass": "bass"}


def set_load(which):
    out = []
    for t in json.load(open(SETS[which], encoding="utf-8"))["tracks"]:
        if "separation" not in t.get("use", []):
            continue
        fn = re.sub(r"[^\w\- ]", "_", t["name"]) + ".npz"
        pv, ps = os.path.join(VDET, which, fn), os.path.join(SBENCH, which, fn)
        if not os.path.exists(ps):
            continue
        d = {"mix": t["mix"]}
        if os.path.exists(pv) and os.path.getsize(pv) > 0:
            v = np.load(pv, allow_pickle=False); d["a"], d["b"] = int(v["a"]), int(v["b"])
        out.append((t["name"], d, ps))
    return out


def _locate(d, ref):
    """Start of the 60 s excerpt when its vdet_cache file is missing or empty (seen 2026-12-20):
    match the cached mono mix against the full mix near 30 %."""
    x, sr = sf.read(str(d["mix"]), always_2d=True)
    m = x.mean(1); L = len(ref); w = ref[:sr].astype(float)
    lo, hi = int(0.2 * len(m)), min(len(m) - L, int(0.4 * len(m)))
    seg = m[lo:hi + sr]
    c = signal.fftconvolve(seg, w[::-1], mode="valid")
    a = lo + int(np.argmax(c))
    d["a"], d["b"] = a, a + L
    err = np.max(np.abs(m[a:a + L] - ref))
    assert err < 1e-3, f"excerpt not found ({err})"


def excerpt_mix(d):
    x, sr = sf.read(str(d["mix"]), always_2d=True)
    return x[int(d["a"]):int(d["b"])], sr

OUT = r"<local>/simplex"
BUSES = ("vocals", "drums", "bass", "other")

VARIANTS = {
    "product":   dict(),
    "sum1":      dict(other_k=1.0, low_side="other"),
    "k85":       dict(other_k=1.0, low_side="other", vscale=0.85),
    "k85_g07":   dict(other_k=1.0, low_side="other", vscale=0.85, gamma=0.7),
    "k85_fr":    dict(other_k=1.0, low_side="other", vscale=0.85, smooth=("fr", 3, 3)),
    "k85_ait":   dict(other_k=1.0, low_side="other", vscale=0.85, smooth=("ait", 3, 3)),
    "sum1_g13":  dict(other_k=1.0, low_side="other", gamma=1.3),
    "sum1_g07":  dict(other_k=1.0, low_side="other", gamma=0.7),
    "sum1_fr":   dict(other_k=1.0, low_side="other", smooth=("fr", 3, 3)),
    "sum1_ait":  dict(other_k=1.0, low_side="other", smooth=("ait", 3, 3)),
    "sum1_lin":  dict(other_k=1.0, low_side="other", smooth=("lin", 3, 3)),
}


def _share_smooth(m, kind, nf, nt, eps=1e-4):
    """Mean of a 2-part composition (m, 1-m) over a window, in the given geometry."""
    if kind == "lin":
        return uniform_filter(m, size=(nf, nt), mode="nearest")
    if kind == "fr":         # Fisher-Rao: average on the sphere (sqrt map), renormalise
        a = uniform_filter(np.sqrt(m), size=(nf, nt), mode="nearest")
        b = uniform_filter(np.sqrt(1 - m), size=(nf, nt), mode="nearest")
        return a ** 2 / (a ** 2 + b ** 2 + 1e-12)
    if kind == "ait":        # Aitchison: average of the log-ratio, back through the logistic
        mm = np.clip(m, eps, 1 - eps)
        lr = uniform_filter(np.log(mm / (1 - mm)), size=(nf, nt), mode="nearest")
        return 1.0 / (1.0 + np.exp(-lr))
    raise ValueError(kind)


def split_block(audio, sr, other_k=0.85, low_side=None, gamma=1.0, smooth=None, vscale=1.0):
    orig_len = len(audio)
    eps = 1e-9
    hp_n, hp_hop = 4096, 1024
    f_hp, _, ZL_hp = signal.stft(audio[:, 0], fs=sr, nperseg=hp_n, noverlap=hp_n - hp_hop)
    ZR_hp = signal.stft(audio[:, 1], fs=sr, nperseg=hp_n, noverlap=hp_n - hp_hop)[2]
    Z_mid_hp = 0.5 * (ZL_hp + ZR_hp)
    mag_hp = np.abs(Z_mid_hp)
    harm_hp = median_filter(mag_hp, size=(1, 17))
    perc_hp = median_filter(mag_hp, size=(17, 1))
    mask_p_hp = perc_hp ** 2 / (perc_hp ** 2 + harm_hp ** 2 + eps)
    mask_h_hp = 1.0 - mask_p_hp
    low_hp = (f_hp < R.STEM_BASS_HZ)[:, None]

    def _istft_hp(Z):
        return signal.istft(Z, fs=sr, nperseg=hp_n, noverlap=hp_n - hp_hop)[1][:orig_len]

    drums_low = np.column_stack([_istft_hp(ZL_hp * mask_p_hp * low_hp), _istft_hp(ZR_hp * mask_p_hp * low_hp)])
    bass_mono = _istft_hp(Z_mid_hp * mask_h_hp * low_hp)
    bass_stem = np.column_stack([bass_mono, bass_mono])
    audio_hi = np.column_stack([_istft_hp(ZL_hp * (~low_hp)), _istft_hp(ZR_hp * (~low_hp))])
    low_side_sig = None
    if low_side:
        Z_side_hp = 0.5 * (ZL_hp - ZR_hp)
        s = _istft_hp(Z_side_hp * mask_h_hp * low_hp)
        low_side_sig = np.column_stack([s, -s])

    nperseg, noverlap = 2048, 1536
    f, t_stft, Zxx_L = signal.stft(audio_hi[:, 0], fs=sr, nperseg=nperseg, noverlap=noverlap)
    Zxx_R = signal.stft(audio_hi[:, 1], fs=sr, nperseg=nperseg, noverlap=noverlap)[2]
    harm_L = median_filter(np.abs(Zxx_L), size=(1, 15)); harm_R = median_filter(np.abs(Zxx_R), size=(1, 15))
    perc_L = median_filter(np.abs(Zxx_L), size=(15, 1)); perc_R = median_filter(np.abs(Zxx_R), size=(15, 1))
    mask_h_L = 1.0 - perc_L ** 1.8 / (perc_L ** 1.8 + harm_L ** 1.8 + eps)
    mask_h_R = 1.0 - perc_R ** 1.8 / (perc_R ** 1.8 + harm_R ** 1.8 + eps)
    _, drums_hi_L = signal.istft(Zxx_L * (1.0 - mask_h_L), fs=sr, nperseg=nperseg, noverlap=noverlap)
    _, drums_hi_R = signal.istft(Zxx_R * (1.0 - mask_h_R), fs=sr, nperseg=nperseg, noverlap=noverlap)
    n_d = min(len(drums_hi_L), orig_len)
    drums_stem = drums_low.copy()
    drums_stem[:n_d] += np.column_stack([drums_hi_L[:n_d], drums_hi_R[:n_d]])

    Z_harm_L = Zxx_L * mask_h_L; Z_harm_R = Zxx_R * mask_h_R
    Z_mid = 0.5 * (Z_harm_L + Z_harm_R); Z_side = 0.5 * (Z_harm_L - Z_harm_R)
    mag_mid = np.abs(Z_mid); mag_side = np.abs(Z_side)
    stereo_ratio = mag_side / (mag_mid + mag_side + 1e-7)
    panning_mask = np.clip(1.0 - 1.8 * stereo_ratio, 0.0, 1.0)
    wiener_gain = (mag_mid ** 2) / (mag_mid ** 2 + mag_side ** 2 + 1e-7)
    vocal_mask = panning_mask * np.sqrt(wiener_gain)
    formant_weight = np.exp(-0.5 * ((np.log2(np.maximum(20.0, f[:, None]) / 1400.0)) / 1.6) ** 2)
    m = vocal_mask * (0.30 + 0.70 * formant_weight)
    if smooth:
        m = _share_smooth(m, *smooth)
    if gamma != 1.0:
        mm = np.clip(m, 0.0, 1.0)
        m = mm ** gamma / (mm ** gamma + (1 - mm) ** gamma + 1e-12)
    Z_voc = Z_mid * (vscale * m)
    _, voc_L = signal.istft(Z_voc, fs=sr, nperseg=nperseg, noverlap=noverlap)
    vocals_stem = np.column_stack([voc_L[:orig_len], voc_L[:orig_len]])
    _, hL = signal.istft(Z_harm_L, fs=sr, nperseg=nperseg, noverlap=noverlap)
    _, hR = signal.istft(Z_harm_R, fs=sr, nperseg=nperseg, noverlap=noverlap)
    harm_sig = np.column_stack([hL[:orig_len], hR[:orig_len]])
    other_stem = harm_sig - vocals_stem * other_k

    def _fit(arr):
        if len(arr) < orig_len:
            return np.vstack([arr, np.zeros((orig_len - len(arr), 2), dtype=arr.dtype)])
        return arr[:orig_len]
    drums_stem, bass_stem, vocals_stem, other_stem = map(_fit, (drums_stem, bass_stem, vocals_stem, other_stem))
    if low_side_sig is not None:
        other_stem = other_stem + _fit(low_side_sig)
    return drums_stem, bass_stem, vocals_stem, other_stem


_KICK = {}


def split(audio, sr, **opt):
    orig_len = len(audio)
    blk, ctx = int(30 * sr) // 4096 * 4096, int(3 * sr) // 4096 * 4096
    outs = [np.zeros((orig_len, 2)) for _ in range(4)]
    for a in range(0, orig_len, blk):
        b = min(orig_len, a + blk)
        lo, hi = max(0, a - ctx), min(orig_len, b + ctx)
        for o, part in zip(outs, split_block(audio[lo:hi], sr, **opt)):
            o[a:b] = part[a - lo:b - lo]
    d, bs, v, o = outs
    # Drums and Bass do not depend on the vocal/other options: the kick step (the slow part)
    # runs once per track and is reused while its inputs are bit-identical.
    key = (audio.shape, hash(audio[::997].tobytes()), hash(d.tobytes()), hash(bs.tobytes()))
    if _KICK.get("key") != key:
        _KICK["key"], _KICK["val"] = key, R._move_kick_to_drums(d, bs, audio, sr)
    d, bs = _KICK["val"]
    return {"drums": d, "bass": bs, "vocals": v, "other": o}


def db(x):
    return 10 * np.log10(np.mean(np.asarray(x, float) ** 2) + 1e-20)


def run(names):
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for which in ("dev", "extra"):
        for name, d, p in set_load(which):
            D = dict(np.load(p))
            if "a" not in d:
                _locate(d, D["mix"].astype(float))
            x, sr = excerpt_mix(d)
            x = x.astype(np.float64)
            n = len(D["mix"])
            truth = {b: np.zeros(n) for b in BUSES}
            for k in SOURCES:
                if f"src_{k}" in D:
                    truth[BUS_OF.get(k, "other")] += D[f"src_{k}"].astype(float)
            pm = np.mean(D["mix"].astype(float) ** 2)
            row = {"set": which, "track": name}
            for vn in names:
                est = split(x, sr, **VARIANTS[vn])
                tot = sum(est.values())
                row[f"{vn}/resid_db"] = db(x) - db(x[:len(tot)] - tot)
                for b in BUSES:
                    quiet = np.mean(truth[b] ** 2) < pm * 1e-4
                    e = est[b].mean(1)[:n]
                    row[f"{vn}/{b}"] = float("nan") if quiet else B.si_sdr(truth[b][:len(e)], e)
            rows.append(row)
            print(f"{which:5s} {name[:20]:20s} " + " | ".join(
                f"{vn}: " + " ".join(f"{row[f'{vn}/{b}']:+5.2f}" for b in BUSES) + f" r{row[f'{vn}/resid_db']:4.1f}"
                for vn in names), flush=True)
    json.dump(rows, open(os.path.join(OUT, "simplex_eval_" + "_".join(names) + ".json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    base = "product"
    print("\nchange vs product, mean / worst / tracks not worse (>= -0.005 dB), per bus; residual below mix")
    for vn in names:
        parts = []
        for b in BUSES:
            dlt = np.array([r[f"{vn}/{b}"] - r[f"{base}/{b}"] for r in rows if np.isfinite(r[f"{base}/{b}"])])
            parts.append(f"{b} {dlt.mean():+.2f}/{dlt.min():+.2f}/{int((dlt >= -0.005).sum())}of{len(dlt)}")
        res = np.array([r[f"{vn}/resid_db"] for r in rows])
        print(f"  {vn:10s} " + "  ".join(parts) + f"  resid {res.mean():.1f} dB (min {res.min():.1f})")


if __name__ == "__main__":
    names = sys.argv[1:] or ["product", "sum1"]
    if "product" not in names:
        names = ["product"] + names
    run(names)
