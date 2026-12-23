"""Sweep of the per-bin wobble hybrid (hybrid_bin_eval): wobble ramp x gate. The winner is
chosen on dev ONLY; extra is a check afterwards. Per track the split, f0, gate and bin
weights are computed once. Saves per-track rows to hybrid_sweep_<set>.json.
Usage: python hybrid_sweep.py  (env PHARMAKON_SET=dev|extra)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
import voice_ref as VR, voice_cues as C, voice_gate_eval as G, sep_bench as B, leak_bench as LB, stem_events as SE, sep_pitch as SP
from comb_sep_eval import tracks
from hybrid_bin_eval import bin_weights, comb_take, ramp

RAMPS = [(2, 15), (4, 20), (6, 25), (8, 30), (10, 40)]
GATES = [0.35, 0.45, 0.55]

if __name__ == "__main__":
    which = os.environ.get("PHARMAKON_SET", "dev")
    out = {"split3.3": []}
    for name, mix, stems in tracks("dev"):
        x, sr = sf.read(mix, always_2d=True)
        g, ssr = SE.load_stems(stems); truth = {("other" if k == "music" else k): v for k, v in g.items()}
        n = min(len(x), *(len(v) for v in truth.values())); a = int(0.30 * n); b = min(n, a + int(60 * sr))
        xs = x[a:b]; tv = truth.get("vocals", np.zeros(n))[a:b]; to = truth.get("other", np.zeros(n))[a:b]
        if np.mean(tv ** 2) < np.mean(xs.mean(1) ** 2) * 1e-4:
            continue
        est = B.pharmakon_split(xs, sr)
        L = len(tv); eo = est["other"][:L]
        sc = lambda o: [B.si_sdr(to, o), LB.r2_blocks(o, tv, sr)]
        out["split3.3"].append([name] + sc(eo))
        f0, Cs = C.cues(xs, sr); gs = G.gate_score(Cs)
        shift = int(round(VR.N / 2 / SP.HOP)); f0_stft = np.r_[np.zeros(shift), f0]; gs_stft = np.r_[np.full(shift, np.nan), gs]
        _, wob = bin_weights(xs[:L], sr)
        for gt in GATES:
            ff = np.where(np.nan_to_num(gs_stft) >= gt, f0_stft, 0.0)
            for lo, hi in RAMPS:
                out.setdefault(f"g{gt} w{lo}-{hi}", []).append([name] + sc(eo - comb_take(eo, sr, ff, ramp(wob, lo, hi))))
        print("done", name, flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(__file__), f"hybrid_sweep_{which}.json"), "w", encoding="utf-8"), indent=1)
    base = np.array([r[1:] for r in out["split3.3"]], float)
    print(f"\n{which}: variant         Other SI-SDR  dOther   leak    dLeak   worst-track dOther")
    for k, rows in out.items():
        r = np.array([q[1:] for q in rows], float)
        d = r[:, 0] - base[:, 0]
        print(f"   {k:16s} {r[:, 0].mean():+7.2f}  {d.mean():+6.2f}  {r[:, 1].mean():6.1%}  {(r[:, 1] - base[:, 1]).mean() * 100:+5.1f}  {d.min():+6.2f}")
