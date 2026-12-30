"""width of dxybs of prompt Z muons in the five time blocks of W (no masses beyond the Z selection, no S): does README line 244 ("no trend in the widths of dxybs") hold?"""
import sys, json; sys.dont_write_bytecode = True; sys.path.insert(0, "/task")
import numpy as np, dimuon as D
d = D.load_skim("/data/public/skim_trainval.npz"); m0 = D.corrected_mass(d, D.load_json("/task/reference/rochester_2016bUL.json"))[0]; z = (m0 > 81) & (m0 < 101); B = json.load(open("/workspace/runs/W_c5/crossval.json"))
q = lambda k: np.concatenate([d["mu1_" + k][z], d["mu2_" + k][z]]).astype(float); run = np.tile(d["run"][z], 2); x, e, eta, rel = 1e4 * q("dxybs"), 1e4 * q("dxyErr"), q("eta"), q("ptErr") / q("pt"); u = x / np.sqrt(.5 * e ** 2 + 100)
hw = lambda v: (np.quantile(v, .8413) - np.quantile(v, .1587)) / 2
def err(v, n=12): p = np.array_split(np.random.default_rng(1).permutation(v), n); return np.std([hw(a) for a in p], ddof=1) / n ** .5
print("block   runs              muons  | 68 % half width of dxybs (um): |eta|<0.9  0.9-1.6  1.6-2.4 | of dxybs / expected width: all | share beyond 5 widths | median dxyErr | median relPtErr | gain of W")
for k, b in enumerate(B["blocks"]):
    t = np.isin(run, b); a = np.abs(eta); c = [t & (a < .9), t & (a >= .9) & (a < 1.6), t & (a >= 1.6)]; g = B["per_block"][k]
    print(f"{k}  {b[0]}-{b[-1]} {t.sum():8d}  | " + "  ".join(f"{hw(x[s]):6.2f}+-{err(x[s]):.2f}" for s in c) + f" | {hw(u[t]):.4f}+-{err(u[t]):.4f} | {np.mean(np.abs(u[t]) > 5):.5f} | {np.median(e[t]):.3f} | {np.median(rel[t]):.5f} | {g['pilot'] - g['table']:+.4f}")
