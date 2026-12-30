"""Do the inputs of the coefficient carry the muon's own momentum error? Instrument: q*dxybs (within 3 widths) is correlated with the own error of 1/pt and with nothing else.
For an input X:  s_X = Cov(ln X, q d) / Cov(ln pt_measured, q d)  = d ln X / d ln pt_measured caused by the own error. Train+validation muons, inputs only (no mass except the 80-100 GeV window)."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
import sys, json; sys.path.insert(0, "/task"); sys.path.insert(0, "/workspace/work/audit2/clean/code"); sys.dont_write_bytecode = True
import numpy as np, dimuon as D, train as TR
from bsc import model, data
cfg = json.load(open("/workspace/work/audit2/clean/code/settings.json")); _, roch = TR.load_task("/task"); sp = json.load(open("/task/split.json")); SK = "/data/public/skim_trainval.npz"; runs = sorted(sp["train"]["runs"] + sp["validation"]["runs"])
mu = data.load_declared(SK, runs); p = data.apply_doc(D, roch, mu); m = data.mass(D, mu, p); z = data.stack(mu, (m > 70) & (m < 110), p); mz = m[(m > 70) & (m < 110)]; ref = model.Reference(z, cfg["model"])
with np.load(SK) as f: s = np.isin(f["run"], runs); sel = (m > 70) & (m < 110); lay = np.stack([f[f"mu{i}_nTrackerLayers"][s][sel] for i in (1, 2)])
ae = np.abs(z["eta"]); r = ref.r(ae, z["rpt"], z["relPtErr"]); at = z["rpt"] * (91.19 / mz) ** 2; qd = z["charge"] * z["dxybs"] / z["dxyErr"]; ok = (np.abs(z["dxybs"]) < 3 * np.sqrt(.5 * z["dxyErr"] ** 2 + 1e-6)) & (np.tile(mz, (2, 1)) > 80) & (np.tile(mz, (2, 1)) < 100)
lp = np.log(z["rpt"]) - np.log(at)                 # own error + Breit-Wigner + partner error; only the own error is correlated with q d
X = {"r": r, "ln relPtErr": np.log(z["relPtErr"]), "ln sigma_k = relPtErr/pt": np.log(z["relPtErr"] / z["rpt"]), "ln dxyErr": np.log(z["dxyErr"])}
cell = model.bins(ae, np.linspace(0, 2.4, 13)) * 12 + model.bins(at, np.exp(np.linspace(np.log(15), np.log(120), 13)))   # inside cells of |eta| and predicted pt
def cov(y, w, t): c = cell[t]; n = np.maximum(np.bincount(c), 1); y0 = y[t] - (np.bincount(c, y[t]) / n)[c]; w0 = w[t] - (np.bincount(c, w[t]) / n)[c]; v = y0 * w0; return v
def slope(y, t):
    a, b = cov(y, qd, t), cov(lp, qd, t); s_ = a.mean() / b.mean(); e = (a - s_ * b).std() / len(a) ** .5 / abs(b.mean()); return s_, e
cl = {"all": ok, "|eta| 0-0.9": ok & (ae < .9), "|eta| 0.9-1.6": ok & (ae >= .9) & (ae < 1.6), "|eta| 1.6-2.4": ok & (ae >= 1.6), "predicted pt < 35": ok & (at < 35), "35-50": ok & (at >= 35) & (at < 50), "> 50": ok & (at >= 50),
      "layers <= 11": ok & (lay <= 11), "layers <= 9": ok & (lay <= 9), "layers >= 13": ok & (lay >= 13)}
print(f"{'class':20s} {'muons':>9s} " + " ".join(f"{k:>26s}" for k in X))
for k, t in cl.items(): print(f"{k:20s} {t.sum():9d} " + " ".join("%+17.3f +- %.3f" % slope(v, t) for v in X.values()))
