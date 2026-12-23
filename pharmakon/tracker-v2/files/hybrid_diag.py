"""Where does the hybrid lose Other? Split the oracle in two (README Next 2b ii), tracker =
YIN on the split 3.3 vocal (best pitch so far), plain comb cut from split's Other, no gate:
  oracle             reference pitch on reference-voiced frames (upper bound)
  ref pitch @ trk-voiced   reference pitch where the TRACKER says voice (tests voicing)
                     (tracker-voiced frames where the reference has no pitch: cut nothing)
  trk pitch @ ref-voiced   tracker pitch where the REFERENCE says voice (tests pitch)
  false-voice only   tracker pitch where the tracker says voice but the reference is unvoiced
  tracker            tracker pitch where the tracker says voice (as used)
Also per track and a 1-5 kHz-only cut for the tracker. Usage: python hybrid_diag.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
from scipy import signal
import voice_ref as VR, sep_bench as B, leak_bench as LB, stem_events as SE, sep_pitch as SP
from comb_sep_eval import tracks
from hybrid_bin_eval import comb_take


def band_take(y, sr, f0, lo=1000.0, hi=5000.0):
    """comb_take limited to lo..hi Hz."""
    f = np.fft.rfftfreq(SP.NFFT, 1 / sr)
    n = None
    W = ((f >= lo) & (f <= hi)).astype(float)[:, None] * np.ones((1, len(f0) + 64))
    return comb_take(y, sr, f0, W)


if __name__ == "__main__":
    which = os.environ.get("PHARMAKON_SET", "dev")
    K = ["split3.3", "oracle", "ref pitch @ trk-voiced", "trk pitch @ ref-voiced", "false-voice only", "tracker", "tracker 1-5 kHz"]
    V = {k: [] for k in K}; names = []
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
        shift = int(round(VR.N / 2 / SP.HOP))
        ref = VR.consensus_reference(lead, sr)            # nan = unknown, 0 = unvoiced
        trk, _ = VR.yin(est["vocals"], sr)
        m = min(len(ref), len(trk)); ref = ref[:m]; trk = trk[:m]
        rv = np.nan_to_num(ref) > 0; ru = ref == 0; tvd = trk > 0
        refp = np.nan_to_num(ref)
        P = {
            "oracle": refp,
            "ref pitch @ trk-voiced": np.where(tvd, refp, 0.0),
            "trk pitch @ ref-voiced": np.where(rv, trk, 0.0),
            "false-voice only": np.where(tvd & ru, trk, 0.0),
            "tracker": trk,
        }
        V["split3.3"].append(sc(eo))
        for k, p in P.items():
            V[k].append(sc(eo - comb_take(eo, sr, np.r_[np.zeros(shift), p])))
        V["tracker 1-5 kHz"].append(sc(eo - band_take(eo, sr, np.r_[np.zeros(shift), trk])))
        names.append(name)
        s = V["split3.3"][-1][0]
        print(f"{name[:22]:22s} voiced ref {rv.mean():.0%} trk {tvd.mean():.0%} false {np.mean(tvd & ru):.0%} | dOther: " +
              "  ".join(f"{k.split(' @')[0][:10]} {V[k][-1][0] - s:+.2f}" for k in K[1:]), flush=True)
    base = np.array(V["split3.3"])
    print(f"\n{which}: variant                   Other SI-SDR  dOther   leak    dLeak   worst")
    for k in K:
        r = np.array(V[k]); d = r[:, 0] - base[:, 0]
        print(f"   {k:24s} {r[:, 0].mean():+7.2f}  {d.mean():+6.2f}  {r[:, 1].mean():6.1%}  {(r[:, 1] - base[:, 1]).mean() * 100:+5.1f}  {d.min():+6.2f}  (n={len(r)})")
