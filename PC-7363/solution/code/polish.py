"""Low-noise first-order ascent of Sigma_d in the full space (all allowed bins free, p=200) with the exact gradient (G2).
usage: polish.py start.npy out.jsonl U iters a0 Q0 [scale]  ; log f_a += eta_a * p dSigma_d/df_a (natural gradient), momentum .5, gradient smoothed with [1,2,1]/4 outside the first five bins"""
import sys
from optlib import *
start, out, U, iters, a0, Q0 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]); sc = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
f = np.load(start); p = len(f); d = p//20; al = np.zeros(p, bool); al[d:p-d+1] = True; f = np.where(al, np.maximum(f, .02), 0); f = (f+np.r_[f[0], f[1:][::-1]])/2; f *= p/f.sum(); a = np.minimum(np.arange(p), p-np.arange(p))
eta = np.where(a == d, .012, np.where(a < d+5, .03, .06))*sc; F = Farm(nw=15, U=U, W=256, seed0=900); off = np.array([.032, .016, 0, -.016, -.032]); Qd = Q0; mom = np.zeros(p); reset = True; t0 = time.time()
for it in range(iters):
    r = F.fold(f, Qd+off, burn=20 if reset else 7, meas=18, a0=a0, reset=reset); reset = False; Qd = float(np.clip(.6*Qd+.4*r['Q_d'], .8, .95))
    g = np.array(r['gS']); g -= np.sum(f*g)/p; h = g[:p//2+1].copy(); s = h.copy(); s[d+5:p//2] = (h[d+4:p//2-1]+2*h[d+5:p//2]+h[d+6:p//2+1])/4; g = np.r_[s, s[1:p//2][::-1]]
    mom = .5*mom+.5*g if it else g; res = float(np.sqrt(np.sum(f*mom**2)/p)); kkt = float(np.max(np.where(al, mom, -99)))
    open(out, "a").write(json.dumps(dict(it=it, alpha_d=float(r['alpha_d']), alpha_err=float(r.get('alpha_d_err', 0)), Sigma_d=float(r['Sigma_d']), Sigma_err=float(r.get('Sigma_d_err', 0)), Q_d=float(r['Q_d']), e=float(r['e']), KS=float(r['alphaKS']), res=res, kkt=kkt, U=U, t=round(time.time()-t0), f=[round(float(x), 5) for x in f[:p//2+1]]))+"\n")
    print("%d t%.0f alpha_d %.3f(%.3f) Sigma_d %.4f(%.4f) Q_d %.3f KS %.0f res %.3f kkt %.2f | %s" % (it, time.time()-t0, r['alpha_d'], r.get('alpha_d_err', 0), r['Sigma_d'], r.get('Sigma_d_err', 0), r['Q_d'], r['alphaKS'], res, kkt, " ".join("%.2f" % x for x in f[d:d+24])), flush=True)
    f = np.where(al, f*np.exp(np.clip(eta*mom, -.12, .12)), 0); f = (f+np.r_[f[0], f[1:][::-1]])/2; f *= p/f.sum()
F.close(); np.save(out.replace(".jsonl", "_last.npy"), f)
