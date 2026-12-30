"""The factor test of swap_test.py on my own simulation, where the true momentum and the true coefficient are known: which pattern does each kind of class give when nothing is wrong?
usage: toy_swap.py TOY FIT(corrected|true|measured)"""
import sys, numpy as np
sys.argv, args = [sys.argv[0]], sys.argv[1:]
src = open("/workspace/work/audit3/swap_test.py").read().split("KE = [0, 0.2")[0].split("fe = [D.muon_features")[0]; exec(src)             # imports only
from scipy.signal import fftconvolve
z = dict(np.load(f"/tmp/audit3/fit_{args[0]}_{args[1]}.npz")); eta, phi, q, d, dxe, rel, rpt, tpt = (z[k] for k in ("eta", "phi", "charge", "dxybs", "dxyErr", "relPtErr", "rpt", "tpt"))
g = np.arange(40, 145, 0.05); ls = np.linspace(np.log(0.3), np.log(8), 60); T, u = [], np.arange(-40, 40.001, 0.05); A, B = (1.2 / 1.7) ** 1.2 * np.exp(-1.7 ** 2 / 2), 1.2 / 1.7 - 1.7; bw = 1 / ((g - 91.09) ** 2 + D.GAMMA_Z ** 2 / 4); bk = np.exp(-0.03 * (g - 75)); ins = (g > 70) & (g < 110); bk /= bk[ins].sum()
for l in ls: t = u / np.exp(l); c = np.where(t > -1.7, np.exp(-t * t / 2), A * np.maximum(B - np.minimum(t, -1.7), 1e-3) ** -1.2); s = fftconvolve(bw, c / c.sum(), mode="same"); T.append(np.log(0.97 * s / s[ins].sum() + 0.03 * bk))
T = np.array(T); dT = np.gradient(T, 0.05, axis=1); P = np.exp(T) * ins; P /= P.sum(1, keepdims=True); INF = (P * dT ** 2).sum(1)
def ev(m, sg): x, y = np.clip((m - g[0]) / .05, 0, len(g) - 1.001), np.clip((np.log(sg) - ls[0]) / (ls[1] - ls[0]), 0, len(ls) - 1.001); i, j = x.astype(int), y.astype(int); a, b = x - i, y - j; return (1 - b) * ((1 - a) * dT[j, i] + a * dT[j, i + 1]) + b * ((1 - a) * dT[j + 1, i] + a * dT[j + 1, i + 1])
su = 0.5 * np.sqrt(((1.15 * rel) ** 2).sum(0)); deta = np.abs(eta[0] - eta[1]); w_ = np.sqrt(0.5 * dxe ** 2 + 1e-6)
PE = np.array([10, 30, 35, 38, 41, 44, 47, 50, 55, 62, 75, 200.]); AE = [0, .4, .8, 1.0, 1.2, 1.35, 1.5, 1.7, 1.9, 2.1, 2.25, 2.4]; ia = np.clip(np.searchsorted(AE, np.abs(eta), side="right") - 1, 0, 10); m0 = D.pair_mass(rpt[0], eta[0], phi[0], rpt[1], eta[1], phi[1])
print(f"toy {args[0]}, coefficient of the fit '{args[1]}' and the coefficients put in; f - 1 in % (error); classes {PE.tolist()} GeV")
for cname, c0 in (("fitted c", z["c"]), ("true c (pairs)", z["ctrue"]), ("best c (single muon)", z["csingle"])):
    dk = c0 * d; full = q / (q / rpt + dk); ok_ = np.all((full > 5) & (np.abs(d) < 5 * w_), 0); full = np.where(full > 5, full, 5); m = D.pair_mass(full[0], eta[0], phi[0], full[1], eta[1], phi[1]); zz = ok_ & (m > 60) & (m < 130); x = -0.5 * dk * q * full
    k = ia * 2 + (q > 0); s = np.stack([zz, zz]); mean = np.bincount(k[s], (x / rel)[s], minlength=22) / np.bincount(k[s], minlength=22); x = x - mean[k] * rel; gm = m * ev(m, su * m) + 1; I = m ** 2 * np.interp(np.log(su * m), ls, INF)
    for name, pt in (("true pt", tpt), ("own corrected pt", full), ("own measured pt", rpt), ("predicted by the partner", rpt * (91.19 / m0) ** 2)):
        j = np.clip(np.searchsorted(PE, pt, side="right") - 1, 0, len(PE) - 2); t = np.flatnonzero(zz); n = len(PE) - 1; G = np.zeros(n); H = np.zeros((n, n)); V = np.zeros((n, n))
        for a in (0, 1):
            G += np.bincount(j[a][t], gm[t] * x[a][t], minlength=n)
            for b in (0, 1): np.add.at(H, (j[a][t], j[b][t]), I[t] * x[a][t] * x[b][t]); np.add.at(V, (j[a][t], j[b][t]), gm[t] ** 2 * x[a][t] * x[b][t])
        Hi = np.linalg.pinv(H); C = Hi @ V @ Hi; v = Hi @ G; e = np.sqrt(np.diag(C)); print(f"  {cname:20s} {name:25s} " + " ".join(f"{100 * a:+5.1f}({100 * b:3.1f})" for a, b in zip(v, e)))
