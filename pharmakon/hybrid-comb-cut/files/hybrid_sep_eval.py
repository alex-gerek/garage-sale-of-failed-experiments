"""Hybrid separation (README "Next" 2): keep the product split 3.3, and on frames where the
voice gate is confident remove the comb at the tracked f0 from split's Other.
  'drop' = the removed part is discarded (vocal stays split 3.3);
  'move' = the removed part is added to split's vocal.
Scores against Suno stems as comb_sep_eval. Usage: python hybrid_sep_eval.py [dev|test]
(env PHARMAKON_SET=dev|extra|all picks the dev set)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
from scipy import signal
from scipy.ndimage import median_filter
import voice_ref as VR, voice_cues as C, voice_gate_eval as G, sep_bench as B, leak_bench as LB, stem_events as SE, sep_pitch as SP
from comb_sep_eval import tracks


def comb_take(y, sr, f0_full):
    """Part of mono y under the harmonic comb at h*f0 (h<=20, >=150 Hz, harmonic part only)."""
    f, _, Z = signal.stft(y, sr, nperseg=SP.NFFT, noverlap=SP.NFFT - SP.HOP)
    A = np.abs(Z)
    H = median_filter(A, size=(1, 9)); P = median_filter(A, size=(17, 1))
    mh = H ** 2 / (H ** 2 + P ** 2 + 1e-12)
    f0 = np.zeros(Z.shape[1]); m = min(len(f0_full), Z.shape[1]); f0[:m] = f0_full[:m]
    M = np.zeros(Z.shape); logf = np.log2(np.maximum(f, 1.0))[:, None]
    for h in range(1, 21):
        fh = np.where(f0 > 0, f0 * h, 0.0)[None, :]
        d = (logf - np.log2(np.maximum(fh, 1.0))) * 12
        M = np.maximum(M, np.exp(-0.5 * (d / SP.WIDTH) ** 2) * (fh > 0))
    _, t = signal.istft(Z * M * mh * (f >= 150)[:, None], sr, nperseg=SP.NFFT, noverlap=SP.NFFT - SP.HOP)
    out = np.zeros(len(y)); k = min(len(y), len(t)); out[:k] = t[:k]
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "dev"
    THRS = (0.45, 0.55, 0.65)
    rows = {"split3.3": []}
    for t in THRS:
        rows[f"drop {t}"] = []; rows[f"move {t}"] = []
    for name, mix, stems in tracks(which):
        x, sr = sf.read(mix, always_2d=True)
        g, ssr = SE.load_stems(stems); truth = {("other" if k == "music" else k): v for k, v in g.items()}
        n = min(len(x), *(len(v) for v in truth.values())); a = int(0.30 * n); b = min(n, a + int(60 * sr))
        xs = x[a:b]; tv = truth.get("vocals", np.zeros(n))[a:b]; to = truth.get("other", np.zeros(n))[a:b]
        if np.mean(tv ** 2) < np.mean(xs.mean(1) ** 2) * 1e-4:
            print(f"{name[:22]:22s} no voice in excerpt, skipped"); continue
        est = B.pharmakon_split(xs, sr)
        L = len(tv); ev = est["vocals"][:L]; eo = est["other"][:L]
        sc = lambda v, o: (B.si_sdr(tv, v), B.si_sdr(to, o), LB.r2_blocks(o, tv, sr))
        rows["split3.3"].append(sc(ev, eo))
        f0, Cs = C.cues(xs, sr); gs = G.gate_score(Cs)
        shift = int(round(VR.N / 2 / SP.HOP)); f0_stft = np.r_[np.zeros(shift), f0]; gs_stft = np.r_[np.full(shift, np.nan), gs]
        for t in THRS:
            ff = np.where(np.nan_to_num(gs_stft) >= t, f0_stft, 0.0)
            take = comb_take(eo, sr, ff)
            rows[f"drop {t}"].append(sc(ev, eo - take))
            rows[f"move {t}"].append(sc(ev + take, eo - take))
        r = rows["split3.3"][-1]; d = rows["move 0.55"][-1]
        print(f"done {name[:22]:22s} split v {r[0]:+.2f} o {r[1]:+.2f} leak {r[2]:.1%} | move0.55 v {d[0]:+.2f} o {d[1]:+.2f} leak {d[2]:.1%}", flush=True)
    print(f"\n{which}/{os.environ.get('PHARMAKON_SET', 'dev')}: method   vocal SI-SDR   other SI-SDR   voice share in Other")
    for k, r in rows.items():
        r = np.array(r)
        print(f"   {k:14s} {np.nanmean(r[:, 0]):+7.2f}        {np.nanmean(r[:, 1]):+7.2f}        {np.nanmean(r[:, 2]):.1%}   (n={len(r)})")
