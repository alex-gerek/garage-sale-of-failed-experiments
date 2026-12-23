"""Bass bus diagnosis (2026-11-24). Private research file.
Product split as it is now (split 3.3 + kick step), 16 songs, 60 s excerpts (stems_bench cache).
1. Where does the true bass go? (power-share flow of the bass stem into the four buses, by band)
2. What else is in the Bass bus? (share of the Bass bus power from each source, by band)
3. Ceiling of the Bass bus from the ideal ratio mask, against ours.
Usage: python bass_diag.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, r"<local>/PHARMAKON")
import numpy as np
from scipy import signal
import vdet_cache as VC, stems_bench as SB, sep_bench as B, kick_bass as KB

N, HOP = 4096, 1024
EDGES = (20, 60, 100, 150, 250, 400, 700, 1200, 20000)


def st(y, sr):
    return signal.stft(y.astype(np.float32), sr, nperseg=N, noverlap=N - HOP)


if __name__ == "__main__":
    nb = len(EDGES) - 1
    flow = np.zeros((nb, 4)); inbass = {k: np.zeros(nb) for k in SB.SOURCES}; rows = []
    for which in ("dev", "extra"):
        for name, _ in VC.load(which):
            D = dict(np.load(SB.cpath(which, name))); sr = int(D["sr"])
            if "src_bass" not in D: continue
            ed, eb = D["est_drums"].astype(float), D["est_bass"].astype(float)
            K = KB.METHODS["gate 120 + rehpss t17"](eb, D["mix"].astype(float), sr)
            E = {"vocals": D["est_vocals"], "drums": ed + K, "bass": eb - K, "other": D["est_other"]}
            f, _, _ = st(D["mix"][:N * 2], sr)
            band = np.clip(np.searchsorted(EDGES, f) - 1, 0, nb - 1)
            Pe = {b: np.abs(st(np.asarray(E[b], float), sr)[2]) ** 2 for b in SB.BUSES}
            T = min(v.shape[1] for v in Pe.values()); Pe = {b: v[:, :T] for b, v in Pe.items()}
            tot = sum(Pe.values()) + 1e-20
            Ps = {k: (np.abs(st(D[f"src_{k}"], sr)[2]) ** 2)[:, :T] for k in SB.SOURCES if f"src_{k}" in D}
            for j, b in enumerate(SB.BUSES):
                share = Pe[b] / tot
                np.add.at(flow[:, j], band, (Ps["bass"] * share).sum(1))
            sb = Pe["bass"] / tot
            for k, P in Ps.items():
                np.add.at(inbass[k], band, (P * sb).sum(1))
            # ceiling for the bass bus
            truth = {b: np.zeros(len(D["mix"])) for b in SB.BUSES}
            for k in SB.SOURCES:
                if f"src_{k}" in D: truth[SB.BUS_OF.get(k, "other")] += D[f"src_{k}"].astype(float)
            _, _, X = st(D["mix"].astype(float), sr)
            Ztb = {b: st(truth[b], sr)[2] for b in SB.BUSES}
            Pt = {b: np.abs(v) ** 2 for b, v in Ztb.items()}; tt = sum(Pt.values()) + 1e-20
            yb = signal.istft(X * (Pt["bass"] / tt), sr, nperseg=N, noverlap=N - HOP)[1][:len(truth["bass"])]
            rows.append((name, B.si_sdr(truth["bass"], E["bass"][:len(truth["bass"])]), B.si_sdr(truth["bass"], yb)))
            print(f"{name[:22]:22s} bass ours {rows[-1][1]:+5.1f} ceiling {rows[-1][2]:+5.1f}", flush=True)
    r = np.array([x[1:] for x in rows])
    print(f"\nmean bass SI-SDR ours {r[:, 0].mean():+.2f}, ceiling {r[:, 1].mean():+.2f}")
    print("\n1. where the TRUE bass goes, by band (share of the bass energy in that band; band's share of all bass energy)")
    tb = flow.sum(1)
    for i in range(nb):
        print(f"  {EDGES[i]:5d}-{EDGES[i + 1]:5d} Hz  {100 * tb[i] / tb.sum():5.1f}% of bass | " + "  ".join(f"{b} {100 * flow[i, j] / max(tb[i], 1e-20):5.1f}%" for j, b in enumerate(SB.BUSES)))
    print("\n2. what the BASS BUS holds, by band (share of the bus energy)")
    tot_b = sum(inbass.values())
    for i in range(nb):
        print(f"  {EDGES[i]:5d}-{EDGES[i + 1]:5d} Hz  {100 * tot_b[i] / tot_b.sum():5.1f}% of bus | " + "  ".join(f"{k} {100 * inbass[k][i] / max(tot_b[i], 1e-20):4.1f}%" for k in SB.SOURCES if inbass[k][i] > 0.005 * tot_b[i]))
    json.dump({"rows": rows, "edges": EDGES, "flow": flow.tolist(), "inbass": {k: v.tolist() for k, v in inbass.items()}},
              open(r"<local>/bass_diag.json", "w"), indent=1)
