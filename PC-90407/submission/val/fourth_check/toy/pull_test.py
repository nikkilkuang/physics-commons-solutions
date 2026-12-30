"""Fourth check: would the centring in classes of track quality r hide a real pull? The same decomposition on the data with an artificial pull towards 45 GeV put into the shift of every muon,
v -> v - s * ln(pt_measured / 45 GeV), s = 1e-4 and 2e-4 per unit of ln pt; the rest (b)-(d) must move by about -s. Uses rest_quality.py without its main part."""
import sys
src = open("/workspace/work/check4/toy/rest_quality.py").read(); exec(src[:src.index('if sys.argv[1] == "data":')])
f = np.load("/data/public/skim_trainval.npz"); f = {k: f[k] for k in f.files}; fe, m0, pred, ch, pull = load(f); V = np.zeros((3,) + pred.shape); w = (m0 > 70) & (m0 < 110)
for k in range(5):
    p = f"/workspace/runs/W_c6/fold{k}"; s = ~np.isin(f["run"], L(p + "/training_manifest.json")["train_runs"]); V += fill(L(p + "/corrections.json"), fe, pred, pull & (s & w))
R0 = quality(f, fe, pull, m0); lp = np.log(np.stack([np.asarray(x["pt"], float) for x in fe]) / 45)
for s in (0.0, 1.0, 2.0):
    o, _ = measure(V - s * lp, fe, pull, m0, pred, ch, R0); print(f"pull {s:.0f}e-4: " + "  ".join(f"{k} {o[k]:+.2f}" for k in ("a", "b", "d: |eta|, r", "(b)-(d), |eta|", "(b)-(d), |eta|, r", "(c)-(d), |eta|, r")), flush=True)
