"""Add the coherent-FM measures (coherent_fm.py) for every YIN frame of the mix to the v3 table ->
work/phys/phys_table_v4.csv, and compare owner AUC v3 vs v4 (HistGradientBoosting, leave one song out).
Private research file (2026-11-24). Usage: python cohfm_table.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import vdet_cache as VC, stems_bench as SB, coherent_fm as CF, phys_model as PM, phys_table as PT, phys_tune as TU

if __name__ == "__main__":
    v3 = pd.read_csv(os.path.join(PM.OUT, "phys_table_v3.csv")); parts = []
    for which in ("dev", "extra"):
        for name, _ in VC.load(which):
            D = dict(np.load(SB.cpath(which, name))); sr = int(D["sr"])
            T = dict(np.load(os.path.join(PT.OUT, which + "_" + os.path.basename(VC.path(which, name)))))
            M = CF.measure(D["mix"].astype(float), sr, T["f0"]); fr = np.flatnonzero(T["f0"] > 0)
            parts.append(pd.DataFrame({"track": name, "frame": fr, **{f"cf_{k}": M[k][fr] for k in ("coh_wobble", "indep_wobble", "coh_ratio")}}))
            print("done", which, name, flush=True)
    v4 = v3.merge(pd.concat(parts), on=["track", "frame"], how="left"); assert len(v4) == len(v3)
    v4.to_csv(os.path.join(PM.OUT, "phys_table_v4.csv"), index=False)
    c = v4[v4.owner_share >= 0.6].reset_index(drop=True); y = (c.owner == "voice").to_numpy(int)
    meta = {"set", "track", "frame", "t_s", "owner", "owner_share", "ref_voiced", "cut_helps"}
    f4 = [k for k in c.columns if k not in meta and not k.startswith("share_")]; f3 = [k for k in f4 if not k.startswith("cf_")]
    for tag, feats in (("v3", f3), ("v4 = v3 + coherent FM", f4)):
        for mname in ("hgb base (current)", "logistic"):
            oof = TU.loto_oof(c, feats, y, TU.CANDIDATES[mname]); r = TU.report(mname, y, oof, c.track.values)
            print(f"{tag:24s} {mname:20s} AUC {r['auc']:.3f} track mean {r['track_mean']:.3f} worst {r['worst_track']:.3f}", flush=True)
