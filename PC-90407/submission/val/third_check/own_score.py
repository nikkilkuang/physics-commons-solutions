"""Own recomputation of S on V, T and W (third check). Own table application, own mass, own line-shape fit (scipy, finer grid); the task's fit_z on the same masses for comparison.
usage: own_score.py OUT.json"""
import json, sys, numpy as np
from scipy.optimize import minimize
sys.path.insert(0, "/task")
import dimuon as D
R = "/workspace/runs/"
f = np.load("/data/public/skim_trainval.npz"); d = {k: f[k] for k in f.files}
NEED = ("eta", "phi", "pt", "charge", "dxyErr", "dxybs", "nTrackerLayers", "nStations", "dzErr", "tunepRelPt")

def feats(i, s):
    x = {k: d[f"mu{i}_{k}"][s].astype(float) for k in NEED}
    x["relPtErr"] = (d[f"mu{i}_ptErr"][s] / d[f"mu{i}_pt"][s]).astype(float)
    return x

def apply(doc, x):                                            # q/pt -> a q/pt + b + sum c_f x_f, bin by bin
    q, k = x["charge"], x["charge"] / x["pt"]
    for t in doc["tables"]:
        y = dict(x, pt=q / k); shape = [len(g["edges"]) - 1 for g in t["features"]]
        ix = [np.clip(np.digitize(y[g["name"]], g["edges"]) - 1, 0, n - 1) for g, n in zip(t["features"], shape)]
        j = np.ravel_multi_index(ix, shape)
        k = np.array(t["a"])[j] * k + np.array(t["b"])[j] + sum(np.array(c)[j] * y[n] for n, c in t.get("linear", {}).items())
        assert (k * q > 0).all()
    return q / k

def mass(p1, x1, p2, x2):                                      # via the angles, masses of the muons included
    M = 0.1056583755; e1, e2 = np.sqrt((p1 * np.cosh(x1["eta"])) ** 2 + M * M), np.sqrt((p2 * np.cosh(x2["eta"])) ** 2 + M * M)
    return np.sqrt(2 * M * M + 2 * (e1 * e2 - p1 * p2 * (np.cos(x1["phi"] - x2["phi"]) + np.sinh(x1["eta"]) * np.sinh(x2["eta"]))))

ROCH = json.load(open("/task/reference/rochester_2016bUL.json"))
TAILS = ((1.7391, 1.01), (1.7775, 1.01), (1.6494, 1.431)); GZ = 2.4955
g = np.arange(45, 135, 0.0125) + 0.00625; ing = (g > 70) & (g < 110); bi = np.clip(np.floor((g - 75) / 0.25), -1, 120).astype(int) + 1
def model(p, tail):
    M, ls, fs, sl = p; s = np.exp(ls); al, n = tail; u = np.arange(-25, 25.0001, 0.0125); t = u / s
    A = (n / al) ** n * np.exp(-al * al / 2); B = n / al - al
    cb = np.where(t > -al, np.exp(-t * t / 2), A * np.maximum(B - t, 1e-300) ** (-n)); cb /= cb.sum()
    bw = 1 / ((g - M) ** 2 + GZ ** 2 / 4)
    N = len(g) + len(u) - 1; L = 2 ** int(np.ceil(np.log2(N))); c = np.fft.irfft(np.fft.rfft(bw, L) * np.fft.rfft(cb, L), L)[len(u) // 2: len(u) // 2 + len(g)]
    c = c[ing] / c[ing].sum(); b = np.exp(sl * (g[ing] - 75)); b /= b.sum()
    return np.bincount(bi[ing], fs * c + (1 - fs) * b, minlength=122)
def own_sigma(m, tail):
    c = np.bincount(np.clip(np.floor((m - 75) / 0.25), -1, 120).astype(int) + 1, minlength=122).astype(float); N = c.sum()
    def nll(p):
        e = np.maximum(N * model(p, tail), 1e-12); return 2 * (e - c + np.where(c > 0, c * np.log(np.maximum(c, 1) / e), 0)).sum()
    r = minimize(nll, [91.0, np.log(1.2), 0.97, -0.03], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-7, maxiter=4000, initial_simplex=np.array([[91, .18, .97, -.03], [91.1, .18, .97, -.03], [91, .3, .97, -.03], [91, .18, .95, -.03], [91, .18, .97, -.05]])))
    return float(np.exp(r.x[1])), float(r.x[0]), float(r.fun)

def S_of(m, z, emax, own=True):
    cats = [z & (emax >= a) & (emax < b) for a, b in ((0, .9), (.9, 1.6), (1.6, 2.4))]; w = np.array([c.sum() for c in cats], float); w /= w.sum()
    a = [D.fit_z(m[c], tails=t) for c, t in zip(cats, TAILS)]; o = [own_sigma(m[c], t) for c, t in zip(cats, TAILS)] if own else None
    return dict(S_task_fit=float(w @ [x.values["sigma"] for x in a]), sigma=[x.values["sigma"] for x in a], S_own_fit=float(w @ [x[0] for x in o]) if own else None, w=w.tolist(), n=int(z.sum()), M=[x.values["M"] for x in a])

split = json.load(open("/task/split.json")); tr, va = split["train"]["runs"], split["validation"]["runs"]; out = {}
load = lambda p: json.load(open(R + p + "/corrections.json")); man = lambda p: set(json.load(open(R + p + "/training_manifest.json"))["train_runs"])
def masses(doc, s):
    a, b = feats(1, s), feats(2, s); return mass(apply(doc, a), a, apply(doc, b), b)
def setup(runs):
    s = np.isin(d["run"], runs); m0 = masses(ROCH, s); return s, m0, (m0 > 70) & (m0 < 110), np.maximum(abs(d["mu1_eta"][s]), abs(d["mu2_eta"][s])).astype(float)
pub, ship = json.load(open("/task/reference/geofit_2016_rochester.json")), json.load(open("/task/reference/pilot_table.json"))
late = sorted(tr)[-6:]
for name, runs, tab, line in (("V", va, "c6_V", "pilot_retrained"), ("T", late, "c6_T", "pilot_early")):
    assert not man(tab) & set(runs) and not man(line) & set(runs); s, m0, z, em = setup(runs); out[name] = dict(runs=[int(r) for r in runs], pairs=int(s.sum()))
    for lab, doc in (("rochester", ROCH), ("published", pub), ("pilot_shipped", ship), ("pilot_refitted", load(line)), ("this_work", load(tab))):
        out[name][lab] = S_of(masses(doc, s), z, em); print(name, lab, {k: v for k, v in out[name][lab].items() if k.startswith("S")}, flush=True)
W = {k: [] for k in ("rochester", "published", "pilot_refitted", "this_work")}; zz, ee, held = [], [], []
for k in range(5):
    p = f"W_c6/fold{k}"; fit = man(p); runs = sorted(set(tr + va) - fit); held += runs; pr = json.load(open(R + p + "/pilot/split.json")); assert set(pr["train"]["runs"]) == fit
    s, m0, z, em = setup(runs); zz.append(z); ee.append(em); q = {"rochester": m0, "published": masses(pub, s), "pilot_refitted": masses(load(p + "/pilot"), s), "this_work": masses(load(p), s)}
    for n, v in q.items(): W[n].append(v)
    b = {n: S_of(v, z, em, own=False)["S_task_fit"] for n, v in q.items()}; out[f"W_block{k}"] = dict(runs=[int(r) for r in runs], **b, gain=b["pilot_refitted"] - b["this_work"]); print(k, runs[0], runs[-1], len(runs), b, "gain", b["pilot_refitted"] - b["this_work"], flush=True)
assert sorted(held) == sorted(tr + va)
z, em = np.concatenate(zz), np.concatenate(ee); out["W"] = {n: S_of(np.concatenate(v), z, em) for n, v in W.items()}
for n, v in out["W"].items(): print("W", n, {k: x for k, x in v.items() if k.startswith("S") or k == "n"})
json.dump(out, open(sys.argv[1], "w"), indent=1)
