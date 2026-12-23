"""Cache for the voicing-detector work (README Next 2c): run split 3.3 ONCE per track and store
everything the detector and end-to-end scoring need, so candidates are cheap to compare.
Per track (60 s excerpt from 30 %, as hybrid_diag): split vocal / other (mono), truth vocal /
other, the lead stem, the consensus reference f0 of the lead stem, and the excerpt bounds.
Usage: python vdet_cache.py dev|extra|test   -> <local>/vdet_cache<set>/<name>.npz
Never run two split-based scripts at once (fixed temp folder)."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
import voice_ref as VR, sep_bench as B, stem_events as SE

ROOT = r"<local>/vdet_cache"


def set_tracks(which):
    if which == "test":
        return [(t["name"], t["mix"], t["stems"]) for t in json.load(open(r"<local>/test_reels.json", encoding="utf-8"))["tracks"]]
    os.environ["PHARMAKON_SET"] = which
    return VR.dev_tracks("separation")


def path(which, name):
    return os.path.join(ROOT, which, re.sub(r"[^\w\- ]", "_", name) + ".npz")


def load(which):
    """[(name, dict)] for every cached track of the set, in set order."""
    out = []
    for name, mix, stems in set_tracks(which):
        p = path(which, name)
        if os.path.exists(p):
            d = dict(np.load(p, allow_pickle=False)); d["mix"] = mix; out.append((name, d))
    return out


def excerpt_mix(d):
    x, sr = sf.read(str(d["mix"]), always_2d=True)
    return x[int(d["a"]):int(d["b"])], sr


if __name__ == "__main__":
    which = sys.argv[1]
    os.makedirs(os.path.join(ROOT, which), exist_ok=True)
    for name, mix, stems in set_tracks(which):
        p = path(which, name)
        if os.path.exists(p):
            print("cached", name); continue
        x, sr = sf.read(mix, always_2d=True)
        g, ssr = SE.load_stems(stems); truth = {("other" if k == "music" else k): v for k, v in g.items()}
        n = min(len(x), *(len(v) for v in truth.values())); a = int(0.30 * n); b = min(n, a + int(60 * sr))
        xs = x[a:b]; tv = truth.get("vocals", np.zeros(n))[a:b]; to = truth.get("other", np.zeros(n))[a:b]
        if np.mean(tv ** 2) < np.mean(xs.mean(1) ** 2) * 1e-4:
            print(name, "no voice in excerpt, skipped"); continue
        lead, _ = VR.lead_vocal(stems); lead = lead[a:b]
        est = B.pharmakon_split(xs, sr)
        ref = VR.consensus_reference(lead, sr)
        np.savez(p, sr=sr, a=a, b=b, tv=tv.astype(np.float32), to=to.astype(np.float32),
                 lead=lead.astype(np.float32), ref=ref,
                 ev=est["vocals"].astype(np.float32), eo=est["other"].astype(np.float32))
        print("done", name, f"ref voiced {np.mean(np.nan_to_num(ref) > 0):.0%}", flush=True)
