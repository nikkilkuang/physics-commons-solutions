"""Own simulation (third check), step 1: a toy skim in the format of skim_trainval.npz with known momenta. Written before reading the author's own simulation.
Every real Z pair gives its angles, charges, track quality and pT ratio; the pair mass is drawn anew (Breit-Wigner, 20 % of the pairs lose photon energy, 8 % exponential background), so the true pT
spectrum has the shape of the data. Measured curvature and dxybs get jointly Gaussian errors with a known coefficient c_true(|eta|, true pt, r, dxyErr), a common vertex, the relPtErr of the
measured pt, and the charge-dependent mean of dxybs. Pairs outside the Z set are copied. usage: toy_make.py OUT.npz SEED [flat|bump]"""
import json, sys, numpy as np
sys.path.insert(0, "/task"); sys.path.insert(0, "/workspace/submission/code")
sys.dont_write_bytecode = True
import dimuon as D
from bsc import model, data
OUT, SEED = sys.argv[1], int(sys.argv[2]); MODE = sys.argv[3] if len(sys.argv) > 3 else "fit"
rng = np.random.default_rng(SEED)
f = np.load("/data/public/skim_trainval.npz"); d = {k: f[k].copy() for k in f.files}
roch = json.load(open("/task/reference/rochester_2016bUL.json")); final = json.load(open("/workspace/submission/corrections.json")); cfg = json.load(open("/workspace/submission/code/settings.json"))
info = json.load(open("/workspace/runs/final_c6_seed1/train_info.json"))
m0, r1, r2 = D.corrected_mass(d, roch); m1, p1, p2 = D.corrected_mass(d, final); z = np.flatnonzero((m0 > 70) & (m0 < 110)); n = len(z)
mu = [{k: d[f"mu{i}_{k}"][z].astype(float) for k in ("eta", "phi", "charge", "dxyErr")} for i in (1, 2)]
eta, phi, q, dxe = (np.stack([m[k] for m in mu]) for k in ("eta", "phi", "charge", "dxyErr"))
rel = np.stack([(d[f"mu{i}_ptErr"][z] / d[f"mu{i}_pt"][z]).astype(float) for i in (1, 2)]); rpt = np.stack([r1[z], r2[z]]); cpt = np.stack([p1[z], p2[z]])
zz = dict(eta=eta, rpt=rpt, relPtErr=rel); ref = model.Reference(zz, cfg["model"]); coef = model.Coefficient(ref, cfg["model"]); coef.theta, coef.h = np.array(info["nodes"]), np.array(info["eta_factor"])
r = ref.r(np.abs(eta), rpt, rel)                                              # quality of the track, kept
# true mass: BW(91.19 -> the shape's peak 91.09), photon losses, background
bw = 91.09 + 0.5 * D.GAMMA_Z * np.tan(np.pi * (rng.random(3 * n) - 0.5)); bw = bw[(bw > 50) & (bw < 140)][:n]
loss = np.where(rng.random(n) < 0.20, np.exp(rng.uniform(np.log(3.3e-3), np.log(0.33), n)), 0.0); bkg = rng.random(n) < 0.078          # tuned to the mass spectrum of the data (three categories, chi2 229, 241, 313 for 120 bins)
mt = np.where(bkg, 60 - 25 * np.log(1 - rng.random(n) * (1 - np.exp(-60 / 25))), bw * np.sqrt(1 - loss))
tpt = cpt * (mt / m1[z]); med = lambda pt: np.exp(ref.f(np.stack([np.clip(np.abs(eta), ref.ec[0], ref.ec[-1]), np.clip(np.log(pt), ref.lp[0] - 0.3, ref.lp[-1] + 0.5)], -1)))
rel_t = np.exp(r) * med(tpt)                                                   # expected relative error at the true pt
if MODE == "flat": coef.theta = np.repeat(np.repeat(coef.theta.reshape(coef.shape).mean((1, 2))[:, None, None], coef.shape[1], 1), coef.shape[2], 2).ravel()      # g depends on |eta| only
c = coef.value(eta, tpt, rel_t, dxe)
if MODE == "bump": c = c * (1 + 0.10 * np.exp(-0.5 * (np.log(tpt / 45.0) / 0.12) ** 2))
SBX, SBY, K, KS = 8.4e-4, 7.8e-4, 0.75, 1.19
vx, vy = rng.normal(0, SBX, n), rng.normal(0, SBY, n); vert = -vx * np.sin(phi) + vy * np.cos(phi)
sd2 = K * dxe ** 2; ed = np.sqrt(sd2) * rng.standard_normal((2, n)); sk = KS * rel_t / tpt
cov = c * (sd2 + 2 * (8.1e-4) ** 2)                                           # -Cov(k, d) such that c is the best coefficient for a back-to-back pair
rho2 = np.minimum(cov ** 2 / sd2 / sk ** 2, 0.98); cov = np.sqrt(rho2 * sd2) * sk * np.sign(cov)
ek = -cov / np.sqrt(sd2) * (ed / np.sqrt(sd2)) + np.sqrt(sk ** 2 * (1 - rho2)) * rng.standard_normal((2, n))
c_true = cov / (sd2 + 2 * (8.1e-4) ** 2); c_single = cov / (sd2 + (8.1e-4) ** 2)
odd = np.interp(np.abs(eta), [0.3, 0.9, 1.2, 1.4, 1.7, 2.0, 2.3], [-0.006, -0.012, -0.030, -0.042, -0.024, -0.026, -0.038]); s_d = coef.d_error(dxe)
dm = vert + ed + q * s_d * odd; km = q / tpt + ek; bad = np.any(km * q <= 1e-3, 0)
pm = np.where(bad, tpt, q / np.where(bad, 1, km)); rel_m = np.exp(r) * med(pm)
# undo the Rochester table: k_raw = (k_meas - b) / a in the (eta, phi) cell
t = roch["tables"][0]; e, p = (np.array(x["edges"]) for x in t["features"]); j = np.clip(np.searchsorted(e, eta, side="right") - 1, 0, len(e) - 2) * (len(p) - 1) + np.clip(np.searchsorted(p, phi, side="right") - 1, 0, len(p) - 2)
raw = q / ((q / pm - np.array(t["b"])[j]) / np.array(t["a"])[j])
for i in (1, 2):
    d[f"mu{i}_pt"][z], d[f"mu{i}_ptErr"][z], d[f"mu{i}_dxybs"][z] = raw[i - 1], raw[i - 1] * rel_m[i - 1], dm[i - 1]
T = {k: np.zeros((2, len(m0))) for k in ("tpt", "ctrue", "csingle")}
for k, v in (("tpt", tpt), ("ctrue", c_true), ("csingle", c_single)): T[k][:, z] = v
np.savez(OUT, **{k: v for k, v in d.items()}); np.savez(OUT.replace(".npz", "_truth.npz"), z=z, **T)
print("pairs", n, "bad", bad.sum(), "clipped correlation", (rho2 >= 0.98).mean(), "mean rho", np.sqrt(rho2).mean(), "sd(k)/k", np.median(sk * tpt), " mass sd core", np.subtract(*np.percentile(D.pair_mass(pm[0], eta[0], phi[0], pm[1], eta[1], phi[1]) / mt, [84, 16])) / 2)
