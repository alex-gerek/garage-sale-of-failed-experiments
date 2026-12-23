"""Oracle check of the hybrid (README Next 2a): the same cut from split's Other, but with the
reference f0 of the clean lead-vocal stem (consensus_reference; unknown frames = no cut)
instead of the tracker. Tells whether the comb-in-Other design is worth the tracker work.
Usage: python hybrid_oracle.py  (env PHARMAKON_SET=dev|extra)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
import voice_ref as VR, voice_cues as C, voice_gate_eval as G, sep_bench as B, leak_bench as LB, stem_events as SE, sep_pitch as SP
from comb_sep_eval import tracks
from hybrid_bin_eval import bin_weights, comb_take, ramp

if __name__ == "__main__":
    which = os.environ.get("PHARMAKON_SET", "dev")
    V = {"split3.3": [], "tracker g0.45 w8-30": [], "oracle frame": [], "oracle w2-15": [], "oracle w8-30": []}
    for name, mix, stems in tracks("dev"):
        x, sr = sf.read(mix, always_2d=True)
        g, ssr = SE.load_stems(stems); truth = {("other" if k == "music" else k): v for k, v in g.items()}
        n = min(len(x), *(len(v) for v in truth.values())); a = int(0.30 * n); b = min(n, a + int(60 * sr))
        xs = x[a:b]; tv = truth.get("vocals", np.zeros(n))[a:b]; to = truth.get("other", np.zeros(n))[a:b]
        if np.mean(tv ** 2) < np.mean(xs.mean(1) ** 2) * 1e-4:
            continue
        lead, _ = VR.lead_vocal(stems); lead = lead[a:b]
        est = B.pharmakon_split(xs, sr)
        L = len(tv); eo = est["other"][:L]
        sc = lambda o: (B.si_sdr(to, o), LB.r2_blocks(o, tv, sr))
        V["split3.3"].append(sc(eo))
        shift = int(round(VR.N / 2 / SP.HOP))
        f0, Cs = C.cues(xs, sr); gs = G.gate_score(Cs)
        ft = np.where(np.nan_to_num(np.r_[np.full(shift, np.nan), gs]) >= 0.45, np.r_[np.zeros(shift), f0], 0.0)
        fo = np.r_[np.zeros(shift), np.nan_to_num(VR.consensus_reference(lead, sr))]
        _, wob = bin_weights(xs[:L], sr)
        V["tracker g0.45 w8-30"].append(sc(eo - comb_take(eo, sr, ft, ramp(wob, 8, 30))))
        V["oracle frame"].append(sc(eo - comb_take(eo, sr, fo)))
        V["oracle w2-15"].append(sc(eo - comb_take(eo, sr, fo, ramp(wob, 2, 15))))
        V["oracle w8-30"].append(sc(eo - comb_take(eo, sr, fo, ramp(wob, 8, 30))))
        s = V["split3.3"][-1]; o = V["oracle frame"][-1]
        print(f"done {name[:22]:22s} split {s[0]:+.2f} {s[1]:.0%} | oracle frame {o[0]:+.2f} {o[1]:.0%}", flush=True)
    base = np.array(V["split3.3"])
    print(f"\n{which}: variant              Other SI-SDR  dOther   leak    dLeak")
    for k, r in V.items():
        r = np.array(r)
        print(f"   {k:20s} {r[:, 0].mean():+7.2f}  {(r[:, 0] - base[:, 0]).mean():+6.2f}  {r[:, 1].mean():6.1%}  {(r[:, 1] - base[:, 1]).mean() * 100:+5.1f}  (n={len(r)})")
