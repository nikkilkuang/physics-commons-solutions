"""toy skim: S before the correction and with the true coefficient (task fit); spectrum of data and toy; q d means"""
import sys, json, numpy as np
sys.path.insert(0, "/task"); import dimuon as D
p = sys.argv[1]; f = np.load(p); d = {k: f[k] for k in f.files}; t = np.load(p.replace(".npz", "_truth.npz")); roch = json.load(open("/task/reference/rochester_2016bUL.json")); g = np.load("/data/public/skim_trainval.npz"); o = {k: g[k] for k in g.files}
def score(m, z, em):
    c = [z & (em >= a) & (em < b) for a, b in ((0, .9), (.9, 1.6), (1.6, 2.4))]; w = np.array([x.sum() for x in c]) / z.sum(); fs = [D.fit_z(m[x], tails=u) for x, u in zip(c, D.Z_TAILS)]
    return float(w @ [x.values["sigma"] for x in fs]), [round(x.values["sigma"], 3) for x in fs], [round(x.values["M"], 3) for x in fs], [round(x.chi2) for x in fs]
em = np.maximum(abs(d["mu1_eta"]), abs(d["mu2_eta"])); m0, a, b = D.corrected_mass(d, roch); z = (m0 > 70) & (m0 < 110); mo, ao, bo = D.corrected_mass(o, roch); zo = (mo > 70) & (mo < 110)
def corr(pt, i, k): return d[f"mu{i}_charge"] / (d[f"mu{i}_charge"] / pt + t[k][i - 1] * d[f"mu{i}_dxybs"])
print("Rochester: data", score(mo, zo, em)); print("Rochester: toy ", score(m0, z, em)); isz = np.zeros(len(z), bool); isz[t["z"]] = True; zz = z & isz
for k in ("ctrue", "csingle"): x, y = corr(a, 1, k), corr(b, 2, k); m = D.pair_mass(x, d["mu1_eta"], d["mu1_phi"], y, d["mu2_eta"], d["mu2_phi"]); print("toy corrected with", k, score(m, zz, em))
h = lambda x: np.round(np.histogram(np.log(x), np.log([10, 20, 25, 30, 35, 38, 41, 44, 47, 50, 55, 60, 70, 85, 120]))[0] / len(x), 4)
print("measured pt, data", h(np.r_[ao[zo], bo[zo]])); print("measured pt, toy ", h(np.r_[a[zz], b[zz]])); print("true pt, toy     ", h(t["tpt"][:, zz].ravel()))
