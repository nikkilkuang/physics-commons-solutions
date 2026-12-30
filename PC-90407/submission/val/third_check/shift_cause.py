"""Third check, README 65-66: does the fall of the mean shift by dxybs with the predicted pt come from the muon's own measured pt and relPtErr inside c, as README says? The same tables are evaluated (a) as they are, (b) with the pt predicted by the
partner in place of the measured pt, relPtErr unchanged, (c) in addition relPtErr scaled with (predicted / measured pt), its behaviour at high pt. dxybs is as measured in all three. If README is right, the slope goes to about zero between (b) and (c), up to
the part that comes from the mean of dxybs in the class (d: that mean times the mean factor, per |eta| bin and class). Only muons of pairs with 70-110 GeV and |dxybs| < 5 widths are evaluated: for J/psi pairs the predicted pt is meaningless (hundreds of times the measured one). Slope of the mean of ln(pt' / pt[dxybs = 0]) against ln(predicted pt), 25-70 GeV, 1e-4 per unit. No S. usage: shift_cause.py TOY.npz ..."""
import json, sys, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "/task"); import dimuon as D
L = lambda p: json.load(open(p)); roch = L("/task/reference/rochester_2016bUL.json"); WIN = ((70, 110), (81, 101), (85, 97))
E = np.array([20, 25, 28, 32, 35, 38, 41, 44, 47, 50, 54, 58, 65, 70, 80, 200.]); EA = np.array([0, .3, .6, .9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.2, 2.3, 2.41])
def shift(doc, x): return 1e4 * np.log(D.apply_tables(doc, x) / D.apply_tables(doc, dict(x, dxybs=0 * x["dxybs"])))
def slope(x, v): u = (x > np.log(25)) & (x < np.log(70)); xx = x[u] - x[u].mean(); s = (xx * v[u]).sum() / (xx ** 2).sum(); return s, np.sqrt((((v[u] - v[u].mean() - s * xx) * xx) ** 2).sum()) / (xx ** 2).sum()
def load(f):
    fe = [D.muon_features(f, i) for i in (1, 2)]; m0, r1, r2 = D.corrected_mass(f, roch); r = np.stack([r1, r2]); ch = np.stack([f["mu1_charge"], f["mu2_charge"]]).astype(float)
    return fe, m0, r * (91.19 / m0) ** 2, ch, np.stack([np.abs(x["dxybs"]) < 5 * np.sqrt(0.5 * x["dxyErr"] ** 2 + 1e-6) for x in fe])
def variants(doc, x, pred):
    t = lambda a, like: np.asarray(a, dtype=like.dtype); ratio = pred / x["pt"]
    return np.stack([shift(doc, x), shift(doc, dict(x, pt=t(pred, x["pt"]))), shift(doc, dict(x, pt=t(pred, x["pt"]), relPtErr=t(x["relPtErr"] * ratio, x["relPtErr"])))])
def fill(V, i, sel, doc, x, pred): V[:, i, sel] = variants(doc, {q: v[sel] for q, v in x.items()}, pred[i, sel])
def report(name, V, fe, pull, m0, pred, ch):
    eta = np.stack([np.abs(x["eta"]) for x in fe]); d = np.stack([x["dxybs"] / np.sqrt(0.5 * x["dxyErr"] ** 2 + 1e-6) for x in fe]) * ch; ie = np.clip(np.searchsorted(EA, eta, side="right") - 1, 0, 11); ip = np.clip(np.searchsorted(E, pred, side="right") - 1, 0, len(E) - 2)
    for lo, hi in WIN:
        t = pull & (m0 > lo) & (m0 < hi); lp = np.log(pred[t]); out = [slope(lp, V[j][t]) for j in range(3)]
        dd, vv, cell, eb = d[t], V[0][t], ie[t] * (len(E) - 1) + ip[t], ie[t]; n = 12 * (len(E) - 1); fac = np.bincount(cell, dd * vv, n) / np.maximum(np.bincount(cell, dd * dd, n), 1e-9); mean = np.bincount(cell, dd, n) / np.maximum(np.bincount(cell, minlength=n), 1)
        meanpart = slope(lp, (fac * mean)[cell])
        print(f"  {name:24s} window {lo}-{hi}: (a) as it is {out[0][0]:+.2f} +- {out[0][1]:.2f};  (b) c at the predicted pt {out[1][0]:+.2f} +- {out[1][1]:.2f};  (c) and relPtErr scaled {out[2][0]:+.2f} +- {out[2][1]:.2f};  (d) part from the mean of dxybs in the class {meanpart[0]:+.2f}", flush=True)
for toy in sys.argv[1:]:
    f = np.load(toy); fe, m0, pred, ch, pull = load(f); doc = L("/workspace/submission/corrections.json"); print(toy.split("/")[-1]); V = np.zeros((3,) + pred.shape)
    for i in (0, 1): fill(V, i, pull[i] & (m0 > 70) & (m0 < 110), doc, fe[i], pred)
    report("submitted table", V, fe, pull, np.stack([m0, m0]), pred, ch)
f = np.load("/data/public/skim_trainval.npz"); fe, m0, pred, ch, pull = load(f); run = f["run"]; print("data, held-out tables of W, all 46 runs"); V = np.zeros((3,) + pred.shape)
for k in range(5):
    p = f"/workspace/runs/W_c6/fold{k}"; s = ~np.isin(run, L(p + "/training_manifest.json")["train_runs"]); doc = L(p + "/corrections.json")
    for i in (0, 1): fill(V, i, s & pull[i] & (m0 > 70) & (m0 < 110), doc, fe[i], pred)
report("tables of this work", V, fe, pull, np.stack([m0, m0]), pred, ch)
