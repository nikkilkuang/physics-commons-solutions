"""Third check: what would a genuine pull toward 45 GeV be worth in S, and what is the mean shift of the submitted table worth? My simulation, no data. (1) After the table every muon is moved by -s (ln pt - ln 45), pt as the table gives it. The slopes seen
in the data (2e-4 per unit of ln pt in classes of the predicted pt, 0.6e-4 of it unexplained) are inserted as if they were such a pull. (2) The mean shift of the table as a straight line in ln(TRUE pt), 20-100 GeV, is divided out (as in shift_worth.py).
The fit is binned: for such tiny moves events crossing a bin edge change S by about 1e-4 GeV, so one fit says little (first version of this file, and shift_worth.py). Here every S is the mean over 16 common scale offsets that move the peak through the bins;
errors: spread of the paired differences / sqrt(16). usage: pull_worth.py TOY.npz"""
import json, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True; sys.path.insert(0, "/task"); import dimuon as D
L = lambda p: json.load(open(p)); f = np.load(sys.argv[1]); tp = np.load(sys.argv[1].replace(".npz", "_truth.npz"))["tpt"]; roch = L("/task/reference/rochester_2016bUL.json"); m0 = D.corrected_mass(f, roch)[0]; z = (m0 > 70) & (m0 < 110) & (tp[0] > 0)
fe = [{k: v[z] for k, v in D.muon_features(f, i).items()} for i in (1, 2)]; tp = np.log(tp[:, z]); em = np.maximum(abs(fe[0]["eta"]), abs(fe[1]["eta"])); c = [(em >= a) & (em < b) for a, b in ((0, .9), (.9, 1.6), (1.6, 2.4))]; w = np.array([x.sum() for x in c], float); w /= w.sum()
TA = D.Z_TAILS if hasattr(D, "Z_TAILS") else ((1.7391, 1.01), (1.7775, 1.01), (1.6494, 1.431)); TA = [TA[k] for k in TA] if isinstance(TA, dict) else TA; OFF = np.arange(16) / 16 * 1.0 / 91.19
mass = lambda p: D.pair_mass(p[0], fe[0]["eta"], fe[0]["phi"], p[1], fe[1]["eta"], fe[1]["phi"]); q = [D.apply_tables(L("/workspace/submission/corrections.json"), x) for x in fe]; r = [D.apply_tables(roch, x) for x in fe]
ok = np.stack([np.abs(x["dxybs"]) < 5 * np.sqrt(0.5 * x["dxyErr"] ** 2 + 1e-6) for x in fe]) & (tp > np.log(20)) & (tp < np.log(100)); sl = np.polyfit(tp[ok], np.stack([np.log(a / b) for a, b in zip(q, r)])[ok], 1)[0]
PULL = (0.6e-4, 2e-4, 5e-4, 1e-3); M = [mass(q)] + [mass([x * np.exp(-s * np.log(x / 45.)) for x in q]) for s in PULL] + [mass([x * np.exp(-sl * (np.clip(v, np.log(20), np.log(100)) - np.log(42))) for x, v in zip(q, tp)])]
def S(a): i, o = a; return float(w @ [D.fit_z(M[i][x] * (1 + o), tails=t).values["sigma"] / (1 + o) for x, t in zip(c, TA)])
if __name__ == "__main__":
    with ProcessPoolExecutor(8) as ex: R = np.array(list(ex.map(S, [(i, o) for i in range(len(M)) for o in OFF]))).reshape(len(M), -1)
    d = R[1:] - R[0]; e = d.std(1, ddof=1) / 4; print(f"S with the submitted table: mean {R[0].mean():.6f}, spread over the 16 offsets {R[0].std(ddof=1):.6f} GeV")
    for j, s in enumerate(PULL): print(f"  pull s = {s:.1e} per unit of ln pt: change of S {d[j].mean():+.6f} +- {e[j]:.6f} GeV = {d[j].mean() / s:+.2f} +- {e[j] / s:.2f} GeV * s   (single fits differ by {d[j].std(ddof=1):.6f})")
    print(f"  mean shift of the table (slope {1e4 * sl:+.2f}e-4 in ln true pt) divided out: change of S {d[-1].mean():+.6f} +- {e[-1]:.6f} GeV   (single fits differ by {d[-1].std(ddof=1):.6f})")
