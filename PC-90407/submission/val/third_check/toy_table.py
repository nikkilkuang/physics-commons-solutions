"""The submitted table applied to my simulated muons, whose true pt is known (the coefficient put into the simulation is the smooth function behind the table). Mean of ln(pt'/pt) relative to the same table
with dxybs = 0 at a given TRUE pt, and the width: a pull towards the usual momenta would raise low pt and lower high pt."""
import sys, json, numpy as np
sys.path.insert(0, "/task"); import dimuon as D
p = sys.argv[1]; f = np.load(p); d = {k: f[k] for k in f.files}; T = np.load(p.replace(".npz", "_truth.npz")); z = T["z"]; d = {k: v[z] for k, v in d.items()}; tp = T["tpt"][:, z].ravel()
def ap(doc, zero=False, flip=False):
    r = []
    for i in (1, 2):
        x = D.muon_features(d, i)
        if zero: x["dxybs"] = 0 * x["dxybs"]
        if flip: x["dxybs"] = -x["dxybs"]
        r.append(D.apply_tables(doc, x))
    return np.concatenate(r)
q = np.concatenate([d["mu1_charge"], d["mu2_charge"]]); dx = np.concatenate([d["mu1_dxybs"], d["mu2_dxybs"]]).astype(float); de = np.concatenate([d["mu1_dxyErr"], d["mu2_dxyErr"]]).astype(float); eta = np.concatenate([d["mu1_eta"], d["mu2_eta"]]); rel = np.concatenate([d["mu1_ptErr"] / d["mu1_pt"], d["mu2_ptErr"] / d["mu2_pt"]])
E = np.array([10, 20, 25, 30, 35, 38, 41, 44, 47, 50, 54, 58, 63, 70, 85, 300.]); i = np.clip(np.searchsorted(E, tp, side="right") - 1, 0, 14); n = np.bincount(i, minlength=15)
sub = json.load(open("/workspace/submission/corrections.json")); docs = {"submitted table": sub, "refitted pilot": json.load(open("/workspace/runs/pilot_retrained/corrections.json")), "published": json.load(open("/task/reference/geofit_2016_rochester.json"))}
ok = (np.abs(dx) < 5 * np.sqrt(0.5 * de ** 2 + 1e-6)); a = np.clip((np.abs(eta) / 0.1).astype(int), 0, 23); 
print("muons with |dxybs| below 5 widths; classes of the TRUE pt", E[:-1].astype(int).tolist())
for nm, doc in docs.items():
    s = np.log(ap(doc) / ap(doc, zero=True)); b = np.log(ap(doc, zero=True) / tp); t = ok & np.isfinite(s) & (np.abs(b) < 0.4)
    m = np.bincount(i[t], s[t], minlength=15) / np.bincount(i[t], minlength=15); e = np.sqrt(np.bincount(i[t], s[t] ** 2, minlength=15)) / np.bincount(i[t], minlength=15)
    # part from the mean of charge * dxybs: average over the two signs of dxybs with the weights of a symmetric distribution = subtract the charge-odd mean, estimated by the slope of s in d
    sl = np.bincount(a[t], (s * q * dx)[t] / rel[t], minlength=24) / np.bincount(a[t], (dx ** 2)[t], minlength=24); mq = np.bincount(a[t], (q * dx)[t], minlength=24) / np.bincount(a[t], minlength=24); s2 = s - sl[a] * rel * mq[a]
    m2 = np.bincount(i[t], s2[t], minlength=15) / np.bincount(i[t], minlength=15); r = np.sqrt(np.bincount(i[t], (b + s)[t] ** 2, minlength=15) / np.bincount(i[t], b[t] ** 2, minlength=15))
    print(f"{nm:16s} mean shift (1e-4)      " + " ".join(f"{1e4 * x:+5.1f}" for x in m)); print(f"{'':16s}   without the offset   " + " ".join(f"{1e4 * x:+5.1f}" for x in m2)); print(f"{'':16s}   error                " + " ".join(f"{1e4 * x:5.1f}" for x in e)); print(f"{'':16s}   rms after / before   " + " ".join(f"{x:5.3f}" for x in r))
    c = np.log(E[1:-1]); g = (tp > 25) & (tp < 70) & t; L = np.log(tp[g]); L0 = L.mean(); print(f"{'':16s}   slope d ln(pt'/pt) / d ln(true pt), 25-70 GeV: {1e4 * ((L - L0) * s[g]).sum() / ((L - L0) ** 2).sum():+.2f} +- {1e4 * np.sqrt((((L - L0) * s[g]) ** 2).sum()) / ((L - L0) ** 2).sum():.2f} (1e-4); all muons, rms after / before {np.sqrt(((b + s)[t] ** 2).mean() / (b[t] ** 2).mean()):.4f}")
