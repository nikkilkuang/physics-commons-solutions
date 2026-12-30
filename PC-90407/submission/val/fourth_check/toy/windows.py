"""Fourth check: is the result of rest_quality.py stable? Three mass windows and two sets of classes of r, data and simulated samples (seeds as arguments)."""
import sys
src = open("/workspace/work/check4/toy/rest_quality.py").read(); exec(src[:src.index('if sys.argv[1] == "data":')])
SETS = {"6 classes of r": np.array([-9, -.06, 0, .06, .16, .4, 9.]), "12 classes of r": np.array([-9, -.15, -.1, -.06, -.03, 0, .03, .06, .1, .16, .25, .4, 9.])}
def table(V, fe, pull, m0, pred, ch, R0):
    global ER; o = {}
    for n, e in SETS.items():
        ER = e
        for lo, hi in ((70, 110), (81, 101), (85, 97)): q, _ = measure6(V, fe, pull, m0, pred, ch, R0, lo, hi); o[f"{lo}-{hi} GeV, {n}"] = (q["a"], q["(b)-(d), |eta|"], q["(b)-(d), |eta|, r"], q["(c)-(d), |eta|, r"])
    return o
def measure6(V, fe, pull, m0, pred, ch, R0, lo, hi): return measure(V, fe, pull, m0, pred, ch, R0, 0, lo, hi)
import re
# the cell numbers of the third variant assume 6 classes of r; it is not used here, so it is switched off
exec(re.sub(r', "\|eta\|, r, dxyErr": base \+ 12 \* b\(ER, rr\) \+ 72 \* b\(ED, de\)', '', src[src.index("def measure("):src.index("def quality(")]))
def show(o, e=None): [print(f"  {k:32s} as it is {v[0]:+.2f}  rest (b)-(d): |eta| {v[1]:+.2f}, |eta| and r {v[2]:+.2f};  rest (c)-(d), |eta| and r {v[3]:+.2f}" + (f"   (errors of the means {' '.join(f'{x:.2f}' for x in e[k])})" if e else "")) for k, v in o.items()]
f = np.load("/data/public/skim_trainval.npz"); f = {k: f[k] for k in f.files}; fe, m0, pred, ch, pull = load(f); V = np.zeros((3,) + pred.shape); w = (m0 > 70) & (m0 < 110)
for k in range(5):
    p = f"/workspace/runs/W_c6/fold{k}"; s = ~np.isin(f["run"], L(p + "/training_manifest.json")["train_runs"]); V += fill(L(p + "/corrections.json"), fe, pred, pull & (s & w))
R0 = quality(f, fe, pull, m0); print("data, held-out tables of W"); show(table(V, fe, pull, m0, pred, ch, R0))
cc = (R0 > .4) & (np.abs(np.stack([np.asarray(x["eta"], float) for x in fe])) > .9) & (np.abs(np.stack([np.asarray(x["eta"], float) for x in fe])) < 1.7) & pull & w; print("muons with r > 0.4 and 0.9 < |eta| < 1.7:", cc.sum(), "of", (pull & w).sum(), flush=True)
doc = L("/workspace/submission/corrections.json"); O = []
for seed in sys.argv[1:]:
    p = f"{HERE}/w{seed}.npz"; subprocess.run([sys.executable, "/workspace/submission/val/third_check/toy_make.py", p, seed], check=True, stdout=subprocess.DEVNULL); f = np.load(p); f = {k: f[k] for k in f.files}
    for q in (p, p.replace(".npz", "_truth.npz")): os.remove(q)
    fe, m0, pred, ch, pull = load(f); V = fill(doc, fe, pred, pull & (m0 > 70) & (m0 < 110)); O.append(table(V, fe, pull, m0, pred, ch, quality(f, fe, pull, m0)))
A = {k: np.array([o[k] for o in O]) for k in O[0]}; print("simulation, mean of", len(O), "samples"); show({k: v.mean(0) for k, v in A.items()}, {k: v.std(0, ddof=1) / len(O) ** .5 for k, v in A.items()})
