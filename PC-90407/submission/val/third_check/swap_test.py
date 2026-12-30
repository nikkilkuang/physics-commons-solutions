"""Own test on data (third check): same detector, different momentum spectrum. Held-out tables of W (every block with the table that was trained without it). The Z peak may choose a factor f on the
dxybs correction of the table, in classes of a pt; f = 1 means the coefficient is right there. The pairs are split by |eta1 - eta2|: for small |d eta| the muon spectrum peaks at 45 GeV,
for large |d eta| near 35 GeV, so at the same pt the two halves have a very different local shape of the spectrum. A coefficient that has learnt the spectrum must fail in opposite
directions in the two halves. Classes: own corrected pt | own measured pt (here the spectrum is known to enter) | pt predicted by the partner.
usage: swap_test.py CAND [CAND ...]   (c6 c5 c4)"""
import json, sys, numpy as np
sys.path.insert(0, "/task"); import dimuon as D
from scipy.signal import fftconvolve
f = np.load("/data/public/skim_trainval.npz"); d = {k: f[k] for k in f.files}; roch = json.load(open("/task/reference/rochester_2016bUL.json")); split = json.load(open("/task/split.json")); ALL = split["train"]["runs"] + split["validation"]["runs"]
m0, r1, r2 = D.corrected_mass(d, roch); em = np.maximum(abs(d["mu1_eta"]), abs(d["mu2_eta"]))
fe = [D.muon_features(d, i) for i in (1, 2)]; eta, phi, q, dxb, dxe, rel = (np.stack([x[k] for x in fe]) for k in ("eta", "phi", "charge", "dxybs", "dxyErr", "relPtErr")); rpt = np.stack([r1, r2]); w_ = np.sqrt(0.5 * dxe ** 2 + 1e-6)
Z = (m0 > 70) & (m0 < 110) & np.all(np.abs(dxb) < 5 * w_, 0)
# line shape: BW x Crystal Ball + 3 % exponential, ln p(ln m) and its derivative on a grid of (m, sigma)
g = np.arange(40, 145, 0.05); ls = np.linspace(np.log(0.3), np.log(8), 60); T, u = [], np.arange(-40, 40.001, 0.05); A, B = (1.2 / 1.7) ** 1.2 * np.exp(-1.7 ** 2 / 2), 1.2 / 1.7 - 1.7; bw = 1 / ((g - 91.09) ** 2 + D.GAMMA_Z ** 2 / 4); bk = np.exp(-0.03 * (g - 75)); ins = (g > 70) & (g < 110); bk /= bk[ins].sum()
for l in ls: t = u / np.exp(l); c = np.where(t > -1.7, np.exp(-t * t / 2), A * np.maximum(B - np.minimum(t, -1.7), 1e-3) ** -1.2); s = fftconvolve(bw, c / c.sum(), mode="same"); T.append(np.log(0.97 * s / s[ins].sum() + 0.03 * bk))
T = np.array(T); dT = np.gradient(T, 0.05, axis=1); P = np.exp(T) * ins; P /= P.sum(1, keepdims=True); INF = (P * dT ** 2).sum(1)
def ev(m, sg): x, y = np.clip((m - g[0]) / .05, 0, len(g) - 1.001), np.clip((np.log(sg) - ls[0]) / (ls[1] - ls[0]), 0, len(ls) - 1.001); i, j = x.astype(int), y.astype(int); a, b = x - i, y - j; return (1 - b) * ((1 - a) * dT[j, i] + a * dT[j, i + 1]) + b * ((1 - a) * dT[j + 1, i] + a * dT[j + 1, i + 1])
KE = [0, 0.2, 0.4, 0.6, 0.8, 0.9, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.1, 2.2, 2.3, 2.4]; KV = np.array([1.102, 1.071, 1.094, 1.105, 1.059, 1.035, 1.085, 1.121, 1.124, 1.006, 0.958, 1.013, 0.964, 0.964, 0.835]); kap = KV[np.clip(np.searchsorted(KE, np.abs(eta), side="right") - 1, 0, 14)]     # resolution scale of the author's fit: only a weight here
su = 0.5 * np.sqrt(((kap * rel) ** 2).sum(0)); deta = np.abs(eta[0] - eta[1])
def setup(cand):
    full, first, a0 = np.zeros_like(rpt), np.zeros_like(rpt), np.zeros(len(m0))
    for k in range(5):
        p = f"/workspace/runs/W_{cand}/fold{k}/"; s = np.isin(d["run"], sorted(set(ALL) - set(json.load(open(p + "training_manifest.json"))["train_runs"]))); doc = json.load(open(p + "corrections.json")); a0[s] = doc["tables"][-1]["a"][0]
        for i in (0, 1): x = {n: v[s] for n, v in fe[i].items()}; full[i, s] = D.apply_tables(doc, x); first[i, s] = D.apply_tables(dict(doc, tables=doc["tables"][:1]), x)
    dk = q / full - a0 * q / first; return full, first / a0, dk
PE = np.array([10, 30, 35, 38, 41, 44, 47, 50, 55, 62, 75, 200.]); AE = [0, .4, .8, 1.0, 1.2, 1.35, 1.5, 1.7, 1.9, 2.1, 2.25, 2.4]; ia = np.clip(np.searchsorted(AE, np.abs(eta), side="right") - 1, 0, 10)
def run(cand):
    full, first, dk = setup(cand); m = D.pair_mass(full[0], eta[0], phi[0], full[1], eta[1], phi[1]); z = Z & (m > 60) & (m < 130); x = -0.5 * dk * q * full                               # d ln m / d f of each muon
    c = ia * 2 + (q > 0); s = np.stack([z, z]); mean = np.bincount(c[s], (x / rel)[s], minlength=22) / np.bincount(c[s], minlength=22); x = x - mean[c] * rel                         # relative to the mean for the charge and |eta| bin
    gm = m * ev(m, su * m) + 1; I = m ** 2 * np.interp(np.log(su * m), ls, INF); pred = rpt * (91.19 / m0) ** 2
    print(f"\n{cand}: {z.sum()} held-out pairs with both muons within 5 widths; f - 1 in % (error); classes {PE.tolist()} GeV")
    halves = (("|d eta| < 0.55", deta < 0.55), ("0.55 - 1.1", (deta >= 0.55) & (deta < 1.1)), ("|d eta| > 1.1", deta >= 1.1), ("all pairs", deta > -1))
    for name, pt in (("own corrected pt", full), ("own measured pt", rpt), ("pt predicted by the partner", pred)):
        j = np.clip(np.searchsorted(PE, pt, side="right") - 1, 0, len(PE) - 2); R = {}
        for lab, h in halves:
            t = np.flatnonzero(z & h); n = len(PE) - 1; G = np.zeros(n); H = np.zeros((n, n)); V = np.zeros((n, n))
            for a in (0, 1):
                G += np.bincount(j[a][t], gm[t] * x[a][t], minlength=n)
                for b in (0, 1): np.add.at(H, (j[a][t], j[b][t]), I[t] * x[a][t] * x[b][t]); np.add.at(V, (j[a][t], j[b][t]), gm[t] ** 2 * x[a][t] * x[b][t])
            Hi = np.linalg.pinv(H); C = Hi @ V @ Hi; R[lab] = (Hi @ G, C); e = np.sqrt(np.diag(C)); v = R[lab][0]; ok = e < 0.12; Ci = np.linalg.inv(C[np.ix_(ok, ok)]); ch = v[ok] @ Ci @ v[ok]; av = (Ci @ v[ok]).sum() / Ci.sum()
            print(f"  {name:28s} {lab:15s} " + " ".join(f"{100 * a:+5.1f}({100 * b:3.1f})" if k else "     -    " for a, b, k in zip(v, e, ok)) + f" | mean {100 * av:+.1f}({100 / np.sqrt(Ci.sum()):.1f})  chi2 against 1: {ch:.1f} / {ok.sum()}")
        a, b = R["|d eta| < 0.55"], R["|d eta| > 1.1"]; dv, C = a[0] - b[0], a[1] + b[1]; e = np.sqrt(np.diag(C)); ok = e < 0.15; print(f"  {name:28s} small - large   " + " ".join(f"{100 * p:+5.1f}({100 * s:3.1f})" if k else "     -    " for p, s, k in zip(dv, e, ok)) + f" | chi2 of the difference {dv[ok] @ np.linalg.inv(C[np.ix_(ok, ok)]) @ dv[ok]:.1f} / {ok.sum()}")
h = lambda s: np.round(np.histogram(np.log(rpt[:, s & Z].ravel()), np.log(PE), density=True)[0], 2)
print("density of ln pt in the classes: small |d eta|", h(deta < 0.55), " large |d eta|", h(deta >= 1.1))
for c in sys.argv[1:]: run(c)
