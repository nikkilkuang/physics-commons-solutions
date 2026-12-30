"""Third check: slope of the mean shift of ln pt by the dxybs terms, against ln pt (25-70 GeV), for the submitted table and the refitted pilot. Simulation (true pt known): classes of the true pt and of the pt predicted by the partner; data (held-out
tables of W, all 46 runs): classes of the predicted pt. Three windows on the pair mass after Rochester, because the window itself selects on the errors. No S. usage: toy_shift.py TOY.npz [TOY.npz ...]"""
import json, sys, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "/task"); import dimuon as D
roch = json.load(open("/task/reference/rochester_2016bUL.json")); WIN = ((70, 110), (81, 101), (85, 97)); L = lambda p: json.load(open(p))
def shift(doc, x): return 1e4 * np.log(D.apply_tables(doc, x) / D.apply_tables(doc, dict(x, dxybs=0 * x["dxybs"])))
def slope(x, v): u = (x > np.log(25)) & (x < np.log(70)); xx = x[u] - x[u].mean(); s = (xx * v[u]).sum() / (xx ** 2).sum(); return f"{s:+.2f} +- {np.sqrt((((v[u] - v[u].mean() - s * xx) * xx) ** 2).sum()) / (xx ** 2).sum():.2f}"
def rows(name, V, pull, m0, pred, true=None):
    for lo, hi in WIN:
        t = pull & (m0 > lo) & (m0 < hi) & (True if true is None else true > 0); print(f"  {name:28s} mass window {lo}-{hi} GeV: " + ("" if true is None else f"classes of the true pt {slope(np.log(true[t]), V[t])};  ") + f"classes of the predicted pt {slope(np.log(pred[t]), V[t])}", flush=True)
print("slope of the mean shift by dxybs, 1e-4 per unit of ln pt, muons with |dxybs| < 5 widths")
def load(f): fe = [D.muon_features(f, i) for i in (1, 2)]; m0, r1, r2 = D.corrected_mass(f, roch); r = np.stack([r1, r2]); return fe, m0, r * (91.19 / m0) ** 2, np.stack([np.abs(x["dxybs"]) < 5 * np.sqrt(0.5 * x["dxyErr"] ** 2 + 1e-6) for x in fe])
for toy in sys.argv[1:]:
    fe, m0, pred, pull = load(np.load(toy)); tp = np.load(toy.replace(".npz", "_truth.npz"))["tpt"]; mm = np.stack([m0, m0])
    for n, p in (("submitted table", "/workspace/submission/corrections.json"), ("refitted pilot", "/workspace/runs/pilot_retrained/corrections.json")): print(toy.split("/")[-1]) if n[0] == "s" else None; rows(n, np.stack([shift(L(p), x) for x in fe]), pull, mm, pred, tp)
f = np.load("/data/public/skim_trainval.npz"); fe, m0, pred, pull = load(f); run = f["run"]; ALL = np.unique(run); print("data, held-out tables of W")
for n, sub in (("tables of this work", ""), ("refitted pilots", "/pilot")):
    V = np.zeros_like(pred)
    for k in range(5):
        p = f"/workspace/runs/W_c6/fold{k}"; s = ~np.isin(run, L(p + "/training_manifest.json")["train_runs"]); doc = L(p + sub + "/corrections.json")
        for i in (0, 1): V[i, s] = shift(doc, {q: v[s] for q, v in fe[i].items()})
    rows(n, V, pull, np.stack([m0, m0]), pred)
