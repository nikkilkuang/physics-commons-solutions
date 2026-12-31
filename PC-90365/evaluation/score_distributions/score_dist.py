# Score distributions of the frozen, submitted seed-1 models on the test background and the four signals (task.md section 11).
# Run inside the check container: task code at /task (ro, with cache/), submissions at /sub (ro), output /out.
# Uses check.py's own load_cache() and run_model(); computes nothing from labels except per-sample histograms and quantiles.
import hashlib, json, sys
import numpy as np
sys.path.insert(0, "/task")
import check  # noqa: E402

test = check.load_cache()
QS = [0.0, 1e-3, 0.01, 0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99, 0.999, 0.9999, 0.99999, 1.0]
for track, path in (("open", "/sub/open/model.onnx"), ("budget10k", "/sub/budget10k/model.onnx")):
    sc = check.run_model(path, test)
    b = np.sort(sc["background"])
    k = int(np.floor(1e-5 * len(b)))
    t = float(b[-(k + 1)])
    allv = np.concatenate(list(sc.values()))
    lo, hi = float(np.min(allv)), float(np.max(allv))
    edges = np.linspace(lo, hi, 201)
    res = {"track": track, "model_sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(),
           "made_by": "coordinator's evaluator, after the model was frozen and submitted (not by the agent)",
           "threshold_fpr_1e-5": {"k": k, "t": t, "rule": "t = (k+1)-th largest test-background score; pass = score > t"},
           "hist_edges": edges.tolist(), "samples": {}}
    for name, v in sc.items():
        cnt, _ = np.histogram(v, bins=edges)
        res["samples"][name] = {"n": int(len(v)), "mean": float(np.mean(v)), "std": float(np.std(v)),
                                "quantiles": {str(q): float(np.quantile(v, q)) for q in QS},
                                "n_above_t": int(np.sum(v > t)), "tpr_percent_at_t": float(100 * np.mean(v > t)),
                                "hist_counts": cnt.tolist()}
    with open(f"/out/score_distributions_{track}.json", "w") as f:
        json.dump(res, f, indent=1)
    print(track, res["model_sha256"][:12], "t=%.6g" % t,
          {n: round(s["tpr_percent_at_t"], 4) for n, s in res["samples"].items() if n != "background"}, flush=True)
