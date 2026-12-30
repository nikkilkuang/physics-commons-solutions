"""Third check: behaviour of the submitted table outside the ranges seen in training (features above the last edge are put into the last bin, linear terms are not clipped). Smallest k'/k for random and extreme muons. No S."""
import json, sys, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "/task"); import dimuon as D
doc = json.load(open("/workspace/submission/corrections.json")); roch = json.load(open("/task/reference/rochester_2016bUL.json")); rng = np.random.default_rng(3)
def ratio(x): p = D.apply_tables(doc, x); return x["pt"] / p, p                                          # k'/k
f = np.load("/data/public/skim_trainval.npz"); mu = [D.muon_features(f, i) for i in (1, 2)]; al = {k: np.concatenate([m[k] for m in mu]).astype(float) for k in mu[0]}
print("skim: largest |dxybs| %.3f cm, dxyErr %.4f cm, relPtErr %.3f, pt %.0f GeV" % (np.abs(al["dxybs"]).max(), al["dxyErr"].max(), al["relPtErr"].max(), al["pt"].max()))
try: r, p = ratio(al); print("all muons of the skim: k'/k min %.3f max %.3f" % (r.min(), r.max()))
except Exception as e: print("exception", e)
n = 4000000; pick = rng.integers(0, len(al["pt"]), n); x = {k: v[pick].copy() for k, v in al.items()}
for name, ch in (("own random mix: dxybs, dxyErr, relPtErr of three different muons, pt as measured", None), ("the same, dxybs uniform in +-1 cm", "d"), ("the same, dxybs uniform in +-5 cm (outside the range)", "dd"), ("the same, dxyErr up to 3 cm (outside the range)", "e"), ("the same, relPtErr up to 3 (outside the range)", "r"), ("pt 200 to 1200 GeV, uniform in ln pt", "p")):
    y = {k: v.copy() for k, v in x.items()}
    for k in ("dxybs", "dxyErr", "relPtErr"): y[k] = al[k][rng.integers(0, len(al["pt"]), n)]
    if ch == "d": y["dxybs"] = rng.uniform(-1, 1, n)
    if ch == "dd": y["dxybs"] = rng.uniform(-5, 5, n)
    if ch == "e": y["dxyErr"] = np.exp(rng.uniform(np.log(1e-3), np.log(3), n))
    if ch == "r": y["relPtErr"] = np.exp(rng.uniform(np.log(5e-3), np.log(3), n))
    if ch == "p": y["pt"] = np.exp(rng.uniform(np.log(200), np.log(1200), n))
    try: r, p = ratio(y); print(f"{name}: k'/k min {r.min():.3f} max {r.max():.3f}")
    except Exception as e: print(f"{name}: exception {type(e).__name__} {str(e)[:120]}")
