"""End-to-end score of a tracker through the hybrid (split 3.3 + comb cut from Other):
cues and gate are computed along THAT tracker's f0. Variants: plain comb at gate 0.35/0.45
(the oracle showed the plain comb is right once the pitch is right) and wobble 8-30 at 0.45.
Usage: python hybrid_e2e.py <tracker>   tracker in: A | steady | splitA | splitYIN   (env PHARMAKON_SET=dev|extra)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
import voice_ref as VR, voice_cues as C, voice_gate_eval as G, sep_bench as B, leak_bench as LB, stem_events as SE, sep_pitch as SP
import tracker_eval as T, tracker_v2 as T2
from comb_sep_eval import tracks
from hybrid_bin_eval import bin_weights, comb_take, ramp

TRACKERS = {
    "A": lambda x, sr: T.breathing_tracker(x, sr, f0_lo=110.0),
    "steady": lambda x, sr: T2.steady_tracker(x, sr, *T2.BEST),
    "splitA": lambda x, sr: T2.split_vocal_tracker(x, sr, "A"),
    "splitYIN": lambda x, sr: T2.split_vocal_tracker(x, sr, "yin"),
    "consensus": lambda x, sr: T2.consensus_tracker(x, sr),
}

if __name__ == "__main__":
    tn = sys.argv[1] if len(sys.argv) > 1 else "A"
    which = os.environ.get("PHARMAKON_SET", "dev")
    V = {"split3.3": [], "comb g0.35": [], "comb g0.45": [], "wob8-30 g0.45": []}
    for name, mix, stems in tracks("dev"):
        x, sr = sf.read(mix, always_2d=True)
        g, ssr = SE.load_stems(stems); truth = {("other" if k == "music" else k): v for k, v in g.items()}
        n = min(len(x), *(len(v) for v in truth.values())); a = int(0.30 * n); b = min(n, a + int(60 * sr))
        xs = x[a:b]; tv = truth.get("vocals", np.zeros(n))[a:b]; to = truth.get("other", np.zeros(n))[a:b]
        if np.mean(tv ** 2) < np.mean(xs.mean(1) ** 2) * 1e-4:
            continue
        est = B.pharmakon_split(xs, sr)
        L = len(tv); eo = est["other"][:L]
        sc = lambda o: (B.si_sdr(to, o), LB.r2_blocks(o, tv, sr))
        V["split3.3"].append(sc(eo))
        shift = int(round(VR.N / 2 / SP.HOP))
        f0 = np.r_[np.zeros(shift), TRACKERS[tn](xs, sr)]
        _, Cs = C.cues(xs, sr, f0_given=f0); gs = np.r_[np.full(shift, np.nan), G.gate_score(Cs)]
        f0 = np.r_[f0, np.zeros(max(0, len(gs) - len(f0)))][:len(gs)]
        _, wob = bin_weights(xs[:L], sr)
        for gt, key, W in ((0.35, "comb g0.35", None), (0.45, "comb g0.45", None), (0.45, "wob8-30 g0.45", ramp(wob, 8, 30))):
            ff = np.where(np.nan_to_num(gs) >= gt, f0[:len(gs)], 0.0)
            V[key].append(sc(eo - comb_take(eo, sr, ff, W)))
        print("done", name, flush=True)
    base = np.array(V["split3.3"])
    print(f"\n{which} tracker {tn}: variant   Other SI-SDR  dOther   leak    dLeak   worst dOther")
    for k, r in V.items():
        r = np.array(r); d = r[:, 0] - base[:, 0]
        print(f"   {k:16s} {r[:, 0].mean():+7.2f}  {d.mean():+6.2f}  {r[:, 1].mean():6.1%}  {(r[:, 1] - base[:, 1]).mean() * 100:+5.1f}  {d.min():+6.2f}  (n={len(r)})")
