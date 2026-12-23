"""Bass harmonics above 150 Hz back into the Bass bus (2026-11-24). Private research file.
bass_diag.py: the split gives the bass only what is below 150 Hz; the bass's own harmonics above
(about 17 % of its energy) end in Other (75 % at 150-250 Hz), Vocals and Drums.
Here, after the product split (kick step included): the bass pitch is tracked on the Bass bus (own YIN
at 4.41 kHz, 30-300 Hz); a harmonic comb at h * f0 between 150 Hz and an upper limit, on the harmonic
(HPSS) part of the Other bus (and optionally Vocals), moves that energy into Bass.
Scores: SI-SDR change of Bass, Other and Vocals vs the product split, stems_bench cache.
Usage: python bass_harm.py dev|extra"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, r"<local>/PHARMAKON")
import numpy as np
from scipy import signal
from scipy.ndimage import median_filter
import voice_ref as VR, vdet_cache as VC, stems_bench as SB, sep_bench as B, kick_bass as KB

N, HOP = 4096, 1024


def bass_pitch(bass, sr):
    """Own YIN on the bass bus, resampled to 4410 Hz (frame 512 = 116 ms, hop 51), 30-300 Hz.
    Returns (times in s, f0 in Hz, 0 = unvoiced)."""
    y = signal.resample_poly(bass, 1, 10); sr2 = sr / 10
    keep = (VR.N, VR.HOP, VR.F0_LO, VR.F0_HI, VR.YIN_THR)
    VR.N, VR.HOP, VR.F0_LO, VR.F0_HI, VR.YIN_THR = 512, 51, 30.0, 300.0, 0.2
    try:
        f0, _ = VR.yin(y, sr2)
    finally:
        VR.N, VR.HOP, VR.F0_LO, VR.F0_HI, VR.YIN_THR = keep
    t = (np.arange(len(f0)) * 51 + 256) / sr2
    return t, f0


def comb_take(y, sr, tt, f0, fmax=800.0, width=0.03, hpss=True, cap_ref=None, roll_db=6.0):
    """cap_ref: the Bass bus signal; if given, the take at each harmonic is capped at the level of the
    highest bass harmonic below 150 Hz (from the Bass bus) rolled off by roll_db per octave."""
    f, t, Z = signal.stft(y.astype(np.float32), sr, nperseg=N, noverlap=N - HOP)
    F = np.interp(t, tt, f0, left=0, right=0)
    # nearest-voiced only: zero where the tracker was unvoiced at the frame time
    vf = np.interp(t, tt, (f0 > 0).astype(float), left=0, right=0) > 0.5
    F = np.where(vf, F, 0.0)
    M = np.zeros(Z.shape, np.float32)
    for h in range(2, 40):
        fh = F * h
        ok = (fh >= 150) & (fh <= fmax)
        if not ok.any(): continue
        sig = np.maximum(width * fh, (f[1] - f[0]) * 0.6)
        g = np.exp(-0.5 * ((f[:, None] - fh[None, :]) / sig[None, :]) ** 2) * ok[None, :]
        M = np.maximum(M, g)
    if hpss:
        A = np.abs(Z); H = median_filter(A, size=(1, 9)); P = median_filter(A, size=(9, 1))
        M = M * (H ** 2 / (H ** 2 + P ** 2 + 1e-12))
    T_ = Z * M
    if cap_ref is not None:
        Zb = signal.stft(cap_ref.astype(np.float32), sr, nperseg=N, noverlap=N - HOP)[2]
        Ab = np.abs(Zb[:, :Z.shape[1]]); df = f[1] - f[0]
        cap = np.zeros(Z.shape, np.float32)
        for c in np.flatnonzero(F > 0):
            hl = int(np.floor(149.0 / F[c]))
            if hl < 1: continue
            k0 = int(round(hl * F[c] / df)); ref = Ab[max(0, k0 - 1):k0 + 2, c].max(); fref = hl * F[c]
            cap[:, c] = ref * (np.maximum(f, fref) / fref) ** (-roll_db / 6.0206)
        mag = np.abs(T_)
        T_ = T_ * np.minimum(1.0, cap / (mag + 1e-12))
    k = signal.istft(T_, sr, nperseg=N, noverlap=N - HOP)[1]
    out = np.zeros(len(y)); j = min(len(y), len(k)); out[:j] = k[:j]
    return out


VARIANTS = {
    "from Other, to 400 Hz": dict(src=("other",), fmax=400.0),
    "from Other, to 800 Hz": dict(src=("other",), fmax=800.0),
    "from Other + Vocals, to 800 Hz": dict(src=("other", "vocals"), fmax=800.0),
    "from Other, to 800 Hz, narrow": dict(src=("other",), fmax=800.0, width=0.015),
    "from Other, to 800 Hz, no HPSS": dict(src=("other",), fmax=800.0, hpss=False),
}

if "only250" in sys.argv:
    VARIANTS = {"to 250 Hz": dict(src=("other",), fmax=250.0)}
if "round3" in sys.argv:
    VARIANTS = {
        "to 250 Hz (round 2 best)": dict(src=("other",), fmax=250.0),
        "to 250 Hz, cap -6 dB/oct": dict(src=("other",), fmax=250.0, cap=6.0),
        "to 400 Hz, cap -6 dB/oct": dict(src=("other",), fmax=400.0, cap=6.0),
        "to 400 Hz, cap -12 dB/oct": dict(src=("other",), fmax=400.0, cap=12.0),
    }
if "round2" in sys.argv:
    VARIANTS = {
        "from Other, to 250 Hz": dict(src=("other",), fmax=250.0),
        "from Other, to 300 Hz": dict(src=("other",), fmax=300.0),
        "from Other, to 250 Hz, narrow": dict(src=("other",), fmax=250.0, width=0.015),
        "from Other, to 400 Hz, narrow": dict(src=("other",), fmax=400.0, width=0.015),
    }

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "dev"
    rows = {k: [] for k in ["product", *VARIANTS]}
    for name, _ in VC.load(which):
        D = dict(np.load(SB.cpath(which, name))); sr = int(D["sr"])
        if "src_bass" not in D: continue
        truth = {b: np.zeros(len(D["mix"])) for b in SB.BUSES}
        for k in SB.SOURCES:
            if f"src_{k}" in D: truth[SB.BUS_OF.get(k, "other")] += D[f"src_{k}"].astype(float)
        eb = D["est_bass"].astype(float); K = KB.METHODS["gate 120 + rehpss t17"](eb, D["mix"].astype(float), sr)
        E = {"vocals": D["est_vocals"].astype(float), "drums": D["est_drums"].astype(float) + K, "bass": eb - K, "other": D["est_other"].astype(float)}
        sc = lambda E_: tuple(B.si_sdr(truth[b], E_[b]) for b in ("bass", "other", "vocals"))
        rows["product"].append(sc(E))
        tt, f0 = bass_pitch(E["bass"], sr)
        for k, v in VARIANTS.items():
            E2 = dict(E)
            for s in v["src"]:
                take = comb_take(E[s], sr, tt, f0, fmax=v["fmax"], width=v.get("width", 0.03), hpss=v.get("hpss", True),
                                 cap_ref=E["bass"] if "cap" in v else None, roll_db=v.get("cap", 6.0))
                E2[s] = E2[s] - take; E2["bass"] = E2["bass"] + take
            rows[k].append(sc(E2))
        b0 = rows["product"][-1]
        print(f"{name[:22]:22s} bass {b0[0]:+5.1f} other {b0[1]:+5.1f} voiced bass {np.mean(f0 > 0):.0%} | " +
              "  ".join(f"{k[:18]}: {rows[k][-1][0] - b0[0]:+.2f}/{rows[k][-1][1] - b0[1]:+.2f}/{rows[k][-1][2] - b0[2]:+.2f}" for k in VARIANTS), flush=True)
    base = np.array(rows["product"])
    print(f"\n{which}: variant                         bass (mean / change / worst)   other (change / worst)   vocals (change / worst)   all three >= 0")
    print(f"   product split (kick step)       {base[:, 0].mean():+6.2f}")
    for k in VARIANTS:
        r = np.array(rows[k]); d = r - base
        print(f"   {k:31s} {r[:, 0].mean():+6.2f} {d[:, 0].mean():+5.2f} {d[:, 0].min():+5.2f}      {d[:, 1].mean():+5.2f} {d[:, 1].min():+5.2f}      {d[:, 2].mean():+5.2f} {d[:, 2].min():+5.2f}     {np.sum(np.all(d >= -0.005, 1))}/{len(d)}")
