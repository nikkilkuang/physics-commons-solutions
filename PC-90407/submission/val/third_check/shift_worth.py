"""Third check: what is the small mean shift of ln pt worth in S? A first version divided it out of the data as a function of the partner-predicted pt; that is not a valid test, because the predicted pt contains the pair
mass (4 ln(91.19 / m) in the sum of both muons), so the operation itself pulls every pair to the peak (it lowered S by 0.0004 GeV on held-out train blocks). Valid version, here: my own simulation, where the true pt is known.
S of the simulated pairs with the table as it is, and after the mean shift as a function of the TRUE pt has been divided out of every muon. usage: shift_worth.py TOY.npz"""
import json, sys, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, "/task"); import dimuon as D
toy = sys.argv[1]; f = np.load(toy); T = np.load(toy.replace(".npz", "_truth.npz")); roch = json.load(open("/task/reference/rochester_2016bUL.json"))
fe = [D.muon_features(f, i) for i in (1, 2)]; m0 = D.corrected_mass(f, roch)[0]; tp = T["tpt"]; z = (m0 > 70) & (m0 < 110) & (tp[0] > 0); em = np.maximum(abs(fe[0]["eta"]), abs(fe[1]["eta"])); fe = [{k: v[z] for k, v in x.items()} for x in fe]; tp = np.log(tp[:, z]); em = em[z]
TA = D.Z_TAILS if hasattr(D, "Z_TAILS") else ((1.7391, 1.01), (1.7775, 1.01), (1.6494, 1.431)); TA = [TA[k] for k in TA] if isinstance(TA, dict) else TA
def S(m): c = [(em >= a) & (em < b) for a, b in ((0, .9), (.9, 1.6), (1.6, 2.4))]; w = np.array([x.sum() for x in c], float); w /= w.sum(); return float(w @ [D.fit_z(m[x], tails=t).values["sigma"] for x, t in zip(c, TA)])
mass = lambda p: D.pair_mass(p[0], fe[0]["eta"], fe[0]["phi"], p[1], fe[1]["eta"], fe[1]["phi"]); r = [D.apply_tables(roch, x) for x in fe]
for n, path in (("submitted table", "/workspace/submission/corrections.json"), ("refitted pilot", "/workspace/runs/pilot_retrained/corrections.json"), ("published", "/task/reference/geofit_2016_rochester.json")):
    doc = json.load(open(path)); q = [D.apply_tables(doc, x) for x in fe]; s = np.stack([np.log(a / b) for a, b in zip(q, r)]); ok = np.stack([np.abs(x["dxybs"]) < 5 * np.sqrt(0.5 * x["dxyErr"] ** 2 + 1e-6) for x in fe]) & (tp > np.log(20)) & (tp < np.log(100))
    sl, c = np.polyfit(tp[ok], s[ok], 1); g = lambda v: sl * (np.clip(v, np.log(20), np.log(100)) - np.log(42)); a, b = S(mass(q)), S(mass([x * np.exp(-g(v)) for x, v in zip(q, tp)]))
    print(f"{n:16s} slope of the mean shift against ln(true pt), 20-100 GeV {1e4 * sl:+.2f}e-4   S of the simulated pairs {a:.5f}, mean shift divided out {b:.5f}, difference {b - a:+.6f} GeV")
