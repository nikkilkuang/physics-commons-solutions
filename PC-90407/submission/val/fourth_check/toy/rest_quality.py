"""Fourth check, README line 67-68: how large is the part of the slope of the mean shift by dxybs (against ln of the pt predicted by the partner, 25-70 GeV, pairs with 81-101 GeV) that stays unexplained, and what is its error?
Same definitions as third_check/shift_cause.py: (a) as it is, (b) c at the predicted pt, (c) and relPtErr scaled, (d) part from the mean of charge * dxybs in classes of |eta| and predicted pt. New: (1) the errors of the differences (c)-(d) and (b)-(d) from
Poisson resampling of the pairs, because (a)-(c) and (d) fluctuate together; (2) the same from the scatter of simulated samples; (3) part (d) with the mean in finer classes that do not contain the momentum error of the muon (signed eta, dxyErr, layers). No S, no fit, nothing tuned. usage: rest.py data | rest.py SEED ..."""
import sys, os, json, subprocess, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "/task"); sys.path.insert(0, "/workspace/submission/code"); import dimuon as D
from bsc import model
cfg = json.load(open("/workspace/submission/code/settings.json"))["model"]; ER = np.array([-9, -.06, 0, .06, .16, .4, 9.])
HERE = "/workspace/work/check4/toy"; L = lambda p: json.load(open(p)); roch = L("/task/reference/rochester_2016bUL.json")
E = np.array([20, 25, 28, 32, 35, 38, 41, 44, 47, 50, 54, 58, 65, 70, 80, 200.]); EA = np.array([0, .3, .6, .9, 1.1, 1.3, 1.5, 1.7, 1.9, 2.1, 2.2, 2.3, 2.41]); ED = np.array([0, 13, 14.5, 16, 18, 21, 26, 1e5]) * 1e-4
def shift(doc, x): return 1e4 * np.log(D.apply_tables(doc, x) / D.apply_tables(doc, dict(x, dxybs=0 * x["dxybs"])))
def variants(doc, x, pred):
    t = lambda a, like: np.asarray(a, dtype=like.dtype); ratio = pred / x["pt"]
    return np.stack([shift(doc, x), shift(doc, dict(x, pt=t(pred, x["pt"]))), shift(doc, dict(x, pt=t(pred, x["pt"]), relPtErr=t(x["relPtErr"] * ratio, x["relPtErr"])))])
def load(f):
    fe = [D.muon_features(f, i) for i in (1, 2)]; m0, r1, r2 = D.corrected_mass(f, roch); r = np.stack([r1, r2]); ch = np.stack([f["mu1_charge"], f["mu2_charge"]]).astype(float)
    return fe, m0, r * (91.19 / m0) ** 2, ch, np.stack([np.abs(x["dxybs"]) < 5 * np.sqrt(0.5 * x["dxyErr"] ** 2 + 1e-6) for x in fe])
def measure(V, fe, pull, m0, pred, ch, R0, nb=0, lo=81, hi=101):
    g = lambda q: np.stack([np.asarray(x[q], float) for x in fe]); s_d = np.sqrt(0.5 * g("dxyErr") ** 2 + 1e-6); t = pull & (np.stack([m0, m0]) > lo) & (np.stack([m0, m0]) < hi); pair = np.tile(np.arange(len(m0)), (2, 1))[t]
    lp = np.log(pred[t]); v = V[:, t]; dd = (g("dxybs") / s_d * ch)[t]; eta = g("eta")[t]; de = g("dxyErr")[t]; lay = g("nTrackerLayers")[t]; rr = R0[t]; b = lambda e, x: np.clip(np.searchsorted(e, x, side="right") - 1, 0, len(e) - 2)
    ip, nE = b(E, np.exp(lp)), len(E) - 1; side = (eta > 0).astype(int); base = b(EA, np.abs(eta)); cells = {"|eta|": base, "signed eta": base + 12 * side, "|eta|, dxyErr": base + 12 * b(ED, de), "signed eta, dxyErr": base + 12 * side + 24 * b(ED, de), "|eta|, r": base + 12 * b(ER, rr), "|eta|, r, dxyErr": base + 12 * b(ER, rr) + 72 * b(ED, de)}
    for n in ("signed eta", "signed eta, dxyErr"): cells.pop(n)
    u = (lp > np.log(25)) & (lp < np.log(70))
    def run(w):
        def slope(y): ww, xx, yy = w[u], lp[u], y[u]; xm = (ww * xx).sum() / ww.sum(); return (ww * (xx - xm) * yy).sum() / (ww * (xx - xm) ** 2).sum()
        o = {k: slope(v[j]) for j, k in enumerate("abc")}
        for n, c in cells.items():
            cc = c * nE + ip; N = int(cc.max()) + 1; f = np.bincount(cc, w * dd * v[0], N) / np.maximum(np.bincount(cc, w * dd * dd, N), 1e-9); m = np.bincount(cc, w * dd, N) / np.maximum(np.bincount(cc, w, N), 1e-9); o["d: " + n] = slope((f * m)[cc])
        for n in cells: o["(c)-(d), " + n] = o["c"] - o["d: " + n]; o["(b)-(d), " + n] = o["b"] - o["d: " + n]
        return o
    first = run(np.ones(len(lp))); r = np.random.default_rng(5); boot = [run(r.poisson(1.0, len(m0)).astype(float)[pair]) for _ in range(nb)]
    return first, {k: np.std([q[k] for q in boot], ddof=1) for k in first} if nb else None
def quality(f, fe, pull, m0):
    """r = ln(relPtErr / median at |eta| and measured pt) as in the submitted code; the medians from the pairs of the Z set"""
    _, r1, r2 = D.corrected_mass(f, roch); rpt = np.stack([r1, r2]); g = lambda q: np.stack([np.asarray(x[q], float) for x in fe]); z = (m0 > 70) & (m0 < 110)
    ref = model.Reference(dict(eta=g("eta")[:, z], rpt=rpt[:, z], relPtErr=g("relPtErr")[:, z]), cfg); return ref.r(np.abs(g("eta")), rpt, g("relPtErr"))
def fill(doc, fe, pred, sel):
    V = np.zeros((3,) + pred.shape)
    for i in (0, 1): s = sel[i]; V[:, i, s] = variants(doc, {q: v[s] for q, v in fe[i].items()}, pred[i, s])
    return V
if sys.argv[1] == "data":
    f = np.load("/data/public/skim_trainval.npz"); f = {k: f[k] for k in f.files}; fe, m0, pred, ch, pull = load(f); V = np.zeros((3,) + pred.shape); w = (m0 > 70) & (m0 < 110)
    for k in range(5):
        p = f"/workspace/runs/W_c6/fold{k}"; s = ~np.isin(f["run"], L(p + "/training_manifest.json")["train_runs"]); V += fill(L(p + "/corrections.json"), fe, pred, pull & (s & w))
    o, e = measure(V, fe, pull, m0, pred, ch, quality(f, fe, pull, m0), 25); print("data, held-out tables of W, 81-101 GeV (error from 25 Poisson resamples of the pairs)"); [print(f"  {k:32s} {o[k]:+.2f} +- {e[k]:.2f}") for k in o]
else:
    doc = L("/workspace/submission/corrections.json"); R = []
    for seed in sys.argv[1:]:
        p = f"{HERE}/q{seed}.npz"; subprocess.run([sys.executable, "/workspace/submission/val/third_check/toy_make.py", p, seed], check=True, stdout=subprocess.DEVNULL); f = np.load(p); f = {k: f[k] for k in f.files}
        for q in (p, p.replace(".npz", "_truth.npz")): os.remove(q)
        fe, m0, pred, ch, pull = load(f); V = fill(doc, fe, pred, pull & (m0 > 70) & (m0 < 110)); R.append(measure(V, fe, pull, m0, pred, ch, quality(f, fe, pull, m0))[0]); print("  seed", seed, " ".join(f"{k} {R[-1][k]:+.2f}" for k in ("a", "b", "c", "d: |eta|", "(c)-(d), |eta|")), flush=True)
    print(f"simulation (third check's toy_make.py), {len(R)} samples, 81-101 GeV: mean +- error of the mean (scatter of one sample)"); [print(f"  {k:32s} {np.mean([r[k] for r in R]):+.2f} +- {np.std([r[k] for r in R], ddof=1) / len(R) ** .5:.2f} ({np.std([r[k] for r in R], ddof=1):.2f})") for k in R[0]]
