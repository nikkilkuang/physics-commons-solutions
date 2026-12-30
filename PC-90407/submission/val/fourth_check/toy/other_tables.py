"""Fourth check, control of finding 1: the same decomposition of the slope of the mean shift for the held-out tables of the candidates c4 (its fit placed the muons at their measured pt; it followed the momentum spectrum), c5 and c6.
Question: which part of the decomposition shows a c that follows the spectrum? (a)-(b) = part from the measured pt inside c; d = c times the mean of charge * dxybs in classes of |eta|, r and predicted pt; (b)-(d) = rest.
If (b)-(d) is near zero for c4 as well, a small rest says only that the decomposition is complete, not that there is no pull. Existing tables, no S, no fit. Uses rest_quality.py without its main part."""
import sys
src = open("/workspace/work/check4/toy/rest_quality.py").read(); src = src[:src.index('if sys.argv[1] == "data":')]; old = 'o = {k: slope(v[j]) for j, k in enumerate("abc")}'; assert src.count(old) == 1; exec(src.replace(old, old + '; o["(a)-(b)"] = o["a"] - o["b"]'))   # the error of (a)-(b) from the same resamples
f = np.load("/data/public/skim_trainval.npz"); f = {k: f[k] for k in f.files}; fe, m0, pred, ch, pull = load(f); w = (m0 > 70) & (m0 < 110); R0 = quality(f, fe, pull, m0)
for name in ("W_c6", "W_c5", "W_c4"):
    V = np.zeros((3,) + pred.shape); n = 0
    for k in range(5):
        p = f"/workspace/runs/{name}/fold{k}"; s = ~np.isin(f["run"], L(p + "/training_manifest.json")["train_runs"]); n += int(s.sum()); V += fill(L(p + "/corrections.json"), fe, pred, pull & (s & w))
    o, e = measure(V, fe, pull, m0, pred, ch, R0, 25); print(f"{name} ({n} pairs): " + "  ".join(f"{k} {o[k]:+.2f}({e[k]:.2f})" for k in ("a", "b", "c", "d: |eta|", "d: |eta|, r", "(b)-(d), |eta|", "(b)-(d), |eta|, r", "(a)-(b)")), flush=True)
