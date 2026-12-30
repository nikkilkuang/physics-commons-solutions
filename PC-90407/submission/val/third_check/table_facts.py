"""Third check: facts of the submitted table read from the file itself (features, linear terms, ranges, constants, global factor, b(eta)), and the largest change of the corrected pT between the thread variants. No S is computed."""
import sys, json, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "/task"); import dimuon as D
t = json.load(open("/workspace/submission/corrections.json")); roch = json.load(open("/task/reference/rochester_2016bUL.json"))
print("keys", {k: (v if not isinstance(v, list) else f"list of {len(v)}") for k, v in t.items()})
for i, x in enumerate(t["tables"]):
    n = [len(f["edges"]) - 1 for f in x["features"]]; print(f"table {i}: keys {sorted(x)}")
    for f in x["features"]: print("   feature", {k: v for k, v in f.items() if k != "edges"}, "bins", len(f["edges"]) - 1, "range", f["edges"][0], f["edges"][-1])
    print("   bins", int(np.prod(n)), " a: min", np.min(x["a"]), "max", np.max(x["a"]), " b: |max|", np.abs(x["b"]).max())
    for k, v in (x.get("linear") or {}).items(): print("   linear", k, "size", np.size(v), "max |coef|", np.abs(np.array(v, float)).max())
r0, t0 = roch["tables"][0], t["tables"][0]; print("same edges as Rochester", all(np.array_equal(f["edges"], g["edges"]) for f, g in zip(r0["features"], t0["features"])))
ra = np.array(t0["a"]) / np.array(r0["a"]); print("a / a_Rochester - 1: min, max", ra.min() - 1, ra.max() - 1)
info = json.load(open("/workspace/runs/final_c6_seed1/train_info.json")); print("train_info keys", list(info)); b = np.array(info.get("b", info.get("b_eta", [0]))); print("b(eta) from train_info: max |b|", np.abs(b).max(), "values", np.round(b * 1e5, 2))
print("total bins", sum(int(np.prod([len(f["edges"]) - 1 for f in x["features"]])) for x in t["tables"]))
d = D.load_skim("/data/public/skim_trainval.npz"); m0 = D.corrected_mass(d, roch)[0]; d = D.subset(d, (m0 > 70) & (m0 < 110)); val = np.isin(d["run"], json.load(open("/task/split.json"))["validation"]["runs"])
base = np.stack(D.corrected_mass(d, json.load(open("/workspace/runs/c6_V/corrections.json")))[1:3])
for v in ("c6_thr2", "c6_thr8"):
    o = json.load(open(f"/workspace/runs/{v}/corrections.json")); r = np.stack(D.corrected_mass(d, o)[1:3]); x = np.abs(r / base - 1)
    db = max(np.abs(np.array(p["b"]) - np.array(q["b"])).max() for p, q in zip(o["tables"], json.load(open("/workspace/runs/c6_V/corrections.json"))["tables"]))
    print(f"{v} against c6_V: largest change of the corrected pT, all 46 runs {x.max():.2e}, validation runs {x[:, val].max():.2e}, rms {np.sqrt((x ** 2).mean()):.1e}; largest change of a constant {db:.2e}/GeV")
