"""Fourth check: slope of the mean shift of ln pt by the dxybs terms of the submitted table against ln(generated pt), 25-70 GeV, in the third check's own simulation (toy_make.py, unchanged),
for no mass window and for three mass windows. Written because README line 68 quotes one window of one sample. usage: own_slope.py MODE SEED [SEED ...]"""
import sys, os, json, subprocess, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "/task"); import dimuon as D
MODE, SEEDS = sys.argv[1], sys.argv[2:]; HERE = "/workspace/work/check4/toy"
doc = json.load(open("/workspace/submission/corrections.json")); roch = json.load(open("/task/reference/rochester_2016bUL.json"))
WIN = (("none", 0, 1e9), ("70-110", 70, 110), ("81-101", 81, 101), ("85-97", 85, 97))
def slope(x, v):
    xx = x - x.mean(); s = (xx * v).sum() / (xx ** 2).sum(); return s, np.sqrt((((v - v.mean() - s * xx) * xx) ** 2).sum()) / (xx ** 2).sum()
res = {w[0]: [] for w in WIN}; res2 = {w[0]: [] for w in WIN}
for seed in SEEDS:
    p = f"{HERE}/s{MODE}{seed}.npz"
    if not os.path.exists(p): subprocess.run([sys.executable, "/workspace/submission/val/third_check/toy_make.py", p, seed] + ([MODE] if MODE != "fit" else []), check=True, stdout=subprocess.DEVNULL)
    f = np.load(p); t = np.load(p.replace(".npz", "_truth.npz")); z = t["z"]; d = {k: f[k][z] for k in f.files}; tp = t["tpt"][:, z]
    m0 = D.corrected_mass(d, roch)[0]; fe = [D.muon_features(d, i) for i in (1, 2)]
    V = np.stack([1e4 * np.log(D.apply_tables(doc, x) / D.apply_tables(doc, dict(x, dxybs=0 * x["dxybs"]))) for x in fe])
    pull = np.stack([np.abs(x["dxybs"]) < 5 * np.sqrt(0.5 * x["dxyErr"] ** 2 + 1e-6) for x in fe]); line = []
    for n, lo, hi in WIN:
        s = pull & (m0 > lo) & (m0 < hi) & (tp > 25) & (tp < 70); a = slope(np.log(tp[s]), V[s]); res[n].append(a); line.append(f"{n}: {a[0]:+.2f} +- {a[1]:.2f}")
    print(MODE, seed, "; ".join(line), flush=True)
    for q in (p, p.replace(".npz", "_truth.npz")): os.remove(q)
for n in res:
    a = np.array(res[n]); w = 1 / a[:, 1] ** 2; print(f"{MODE} mass window {n:7s} mean slope against ln(generated pt) {np.sum(w * a[:, 0]) / w.sum():+.2f} +- {w.sum() ** -.5:.2f}   (spread of the samples {a[:, 0].std(ddof=1) if len(a) > 1 else 0:.2f})")
