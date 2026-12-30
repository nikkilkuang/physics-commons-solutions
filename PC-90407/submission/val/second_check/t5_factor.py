"""Does the TABLE (not only the smooth function) contain the spectrum pattern? Factor on the applied dxybs correction wanted by the Z line shape, in classes of the pt predicted by the partner
(does not contain the muon's own error). Held-out blocks of the 35 TRAIN runs only (folds 0-3 of W): no validation run is used here. Pattern learnt from the spectrum: the wanted factor would be > 0 at 38-47 GeV and < 0 at 54-70 GeV."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
import sys, json; sys.path.insert(0, "/task"); sys.path.insert(0, "/workspace/tools"); sys.dont_write_bytecode = True
import numpy as np, dimuon as D, lnl2
from concurrent.futures import ProcessPoolExecutor
J = lambda p: json.load(open(p)); R = J("/task/reference/rochester_2016bUL.json"); B = J("/workspace/runs/W_c5/crossval.json")["blocks"][:4]; assert not set(sum(B, [])) & set(J("/task/split.json")["validation"]["runs"])
E = np.array([0, 30, 35, 38, 41, 44, 47, 50, 54, 58, 65, 80, 1e9]); names = {"c5": "/workspace/runs/W_c5/fold%d/corrections.json", "c4": "/workspace/runs/W_c4/fold%d/corrections.json", "pilot": "/workspace/runs/W_c5/fold%d/pilot/corrections.json"}
def fold(k):
    with np.load("/data/public/skim_trainval.npz") as f: s = np.isin(f["run"], B[k]); d = {q: f[q][s] for q in f.files if q.startswith("mu")}
    F = [D.muon_features(d, i) for i in (1, 2)]; p0 = [D.apply_tables(R, q) for q in F]; m0 = D.pair_mass(p0[0], F[0]["eta"], F[0]["phi"], p0[1], F[1]["eta"], F[1]["phi"]); z = (m0 > 70) & (m0 < 110)
    F = [{a: v[z] for a, v in q.items()} for q in F]; p0 = [p[z] for p in p0]; m0 = m0[z]; st = lambda v: np.stack(v, 1); o = dict(eta=st([q["eta"] for q in F]), rel=st([q["relPtErr"] for q in F]), pull=st([np.abs(q["dxybs"]) / np.sqrt(.5 * q["dxyErr"] ** 2 + 1e-6) for q in F]), pred=st([p * (91.19 / m0) ** 2 for p in p0]), meas=st(p0))
    for n, path in names.items():
        doc = J(path % k); p1 = [D.apply_tables(doc, q) for q in F]; pz = [D.apply_tables(doc, dict(q, dxybs=0 * q["dxybs"])) for q in F]; o["m_" + n] = D.pair_mass(p1[0], F[0]["eta"], F[0]["phi"], p1[1], F[1]["eta"], F[1]["phi"]); o["dl_" + n] = st([-.5 * (1 - b / a) for a, b in zip(pz, p1)])   # d ln m / d factor = -1/2 (k'-k(d=0)) / k'
    return o
if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex: Q = list(ex.map(fold, range(4)))
    A = {k: np.concatenate([q[k] for q in Q]) for k in Q[0]}; ok = (A["pull"] < 5).all(1)
    print(f"{len(ok)} held-out pairs of the 35 train runs; classes of predicted (or measured) pt from", E[:-1].tolist())
    for n in names:
        P = lnl2.Pairs(A["eta"], A["rel"], A["pull"]).fit(A["m_" + n]); sh = P.zf.sh; m = A["m_" + n]; s = P.su * m; u = np.where((m > 60) & (m < 130), m * sh.mix(m, s, P.f)[1] + 1, 0); u = u - 0.0; I = sh.info(np.clip(s, .26, 8.9)) * m ** 2 * (1 - P.f)
        dl = A["dl_" + n]; G, H = (u[:, None] * dl)[ok], (I[:, None] * dl ** 2)[ok]; print(f"{n:6s} all muons: factor - 1 = {G.sum() / H.sum():+.4f} +- {H.sum() ** -.5:.4f}")
        for lab in ("pred", "meas"):
            c = np.clip(np.searchsorted(E, A[lab][ok], side="right") - 1, 0, len(E) - 2).ravel(); g, h = np.bincount(c, G.ravel(), minlength=len(E) - 1), np.bincount(c, H.ravel(), minlength=len(E) - 1); a, e = g / h, h ** -.5
            print(f"   {lab} pt: " + " ".join(f"{100 * x:+5.1f}({100 * y:.1f})" for x, y in zip(a, e)) + f" %   chi2 {(a ** 2 / e ** 2).sum():.1f} / {len(a)}")
            # amplitude of the c4 pattern (simulation: fitted / true - 1 at the measured pt)
            pat = np.interp([25, 32.5, 36.5, 39.5, 42.5, 45.5, 48.5, 52, 56, 61.5, 72, 100], [27, 32, 36.5, 39.5, 42.5, 45.5, 48.5, 52, 56, 60.5, 66, 77, 110], [.8, 1, -1.8, -4, -4.8, -5.1, -3.3, 1.3, 6.3, 8.2, 7, 5.6, 2.1]) / 100; amp = -(pat * a / e ** 2).sum() / (pat ** 2 / e ** 2).sum(); print(f"        amplitude of the simulated c4 pattern contained in the table: {amp:+.2f} +- {(pat ** 2 / e ** 2).sum() ** -.5:.2f}  (0 = none, 1 = as c4 in the simulation)")
