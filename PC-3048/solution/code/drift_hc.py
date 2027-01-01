"""Critical field from the drift (Sec. 12): D(l,h) = -d<g>/dln l at fixed r near the shifted singularity (output of relax.py, L = 256).
At h_c the drift tends to theta A l^(-theta), almost constant; above h_c it dies out, below h_c it grows.  For pairs of times (l1, l2) the field where
D(l2,h) = D(l1,h) is found by interpolation in h of the ratio; errors from resampling the noise samples.   usage: drift_hc.py file.npz [hmin hmax]"""
import sys, numpy as np
z = np.load(sys.argv[1]); t = z['grid']; hs = z['hs']; D = z['D'][0][:, :, 0]; lo, hi = (float(v) for v in sys.argv[2:4]) if len(sys.argv) > 3 else (-0.0205, -0.0135)
J = [j for j in np.argsort(hs) if lo <= hs[j] <= hi and np.any(D[j])]; H = hs[J]; rng = np.random.default_rng(1); ns = D.shape[1]
def drift(M, l, w=1.4): i, k = np.argmin(abs(t-l/w)), np.argmin(abs(t-l*w)); return (M[..., i]-M[..., k])/np.log(t[k]/t[i])
print('fields', H, ' samples', ns); P = (6, 9, 13, 18, 26, 36, 50, 70, 100, 140, 200, 280)
for j, h in zip(J, H): m = drift(D[j], 1.0*np.array(P)[0]); print(f'h={h:+.4f}  D(l) =', ' '.join(f'{drift(D[j], l).mean():.4f}({1e4*drift(D[j], l).std()/ns**.5:.0f})' for l in P))
print('         l      =', ' '.join(f'{l:10d}' for l in P))
for l1, l2 in ((13, 50), (18, 70), (26, 100), (36, 140), (50, 200), (70, 280)):
    res = []
    for b in range(400):
        k = rng.integers(0, ns, ns) if b else np.arange(ns); q = np.array([np.log(np.maximum(drift(D[j][k].mean(0), l2), 1e-5)/drift(D[j][k].mean(0), l1)) for j in J]); s = np.where(q[:-1]*q[1:] <= 0)[0]
        if len(s): i = s[-1]; f = q[i]/(q[i]-q[i+1]); hc = H[i]+(H[i+1]-H[i])*f; d1 = np.interp(hc, H, [drift(D[j][k].mean(0), l1) for j in J]); res.append((hc, d1))
    res = np.array(res); print(f'D({l2})=D({l1}): h_c = {res[0,0]:+.5f}({1e5*res[:,0].std():.0f}), drift there {res[0,1]:.4f}({1e4*res[:,1].std():.0f})')
