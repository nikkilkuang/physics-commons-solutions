#!/usr/bin/env python3
"""Section 10: does the label x show where the hole is?  Monte Carlo of a hole that recoils (classical mechanics of energy and momentum, isotropic emission in its rest frame).
Units: L = 1 (length of the slot, from t = -1 to the cut u = 0), M = 1 at the beginning, c = 1.  The hole is at the distance D from the origin, where the cut is centred.
 one step:  x = position and momentum of what is left after the cut u = 0 (hole and quanta under way).  Its centre of energy is compared with the hole at the time of the cut (one goes back to it with the velocity) and when the last
 quanta before the cut have gone out.   two steps:  rough position X_0 of what is left, at the time of the cut (noted with an error up to c), then position and momentum
 of what is left after the cut u + n.y_0 < |y_0|.   In both cases the label gives a straight line, and the distance of the hole from it at the beginning of the slot is compared with the formulas of the text.
 Last case: a hole that moves with the velocity V.  The line of the label has the velocity p/M with the mass M at the beginning of the slot, as in the text."""
import barrier as br, numpy as np, sys
from concurrent.futures import ProcessPoolExecutor
def history(rng, D, nq, w, c, burst, V=0.):
    T1 = 1.3*D+4*c+.1; N = rng.poisson(nq*(1+T1)); t = np.sort(rng.uniform(-1, T1, N))
    if burst: k = rng.random(N) < .5*(1+np.sign(np.sin(2*np.pi*t/burst))); t = t[k]; N = len(t)                                       # emission that is switched on and off with the period `burst`
    z = rng.uniform(-1, 1, N); f = rng.uniform(0, 2*np.pi, N); n = np.stack([np.sqrt(1-z*z)*np.cos(f), np.sqrt(1-z*z)*np.sin(f), z], 1); e = w*rng.gamma(4., .25, N)
    d = rng.normal(size=3); V = V*d/np.linalg.norm(d); g = (1-V@V)**-.5; k = e[:, None]*(n+(g-1)*(n@V)[:, None]*V/max(V@V, 1e-99)+g*V); e = g*e*(1+n@V); n = k/e[:, None]      # quanta of the moving hole: isotropic in its rest frame
    M = g-np.cumsum(e); v = np.vstack([V, (g*V-np.cumsum(k, 0))/M[:, None]]);                                                           # energy and velocity of the hole after every quantum (rest mass 1 at the beginning)
    tt = np.concatenate([[-1.], t, [T1]]); d = rng.normal(size=3); X0 = D*d/np.linalg.norm(d)
    X = X0+np.vstack([np.zeros(3), np.cumsum(v*np.diff(tt)[:, None], 0)]); Xe = X[1:-1]; u = t-(n*Xe).sum(1)                             # place of the hole at every emission; time at which the quantum arrives
    def left(gone, tr):                                                 # centre of energy and velocity of what is left at the time tr; quanta that are emitted after tr are still in the hole
        b = np.searchsorted(t, tr); P = v[b]*(M[b-1] if b else g); Xh = X[b]+v[b]*(tr-tt[b]); Mh = M[b-1] if b else g; q = np.flatnonzero(~gone[:b]); E = Mh+e[q].sum()
        return (Mh*Xh+(e[q, None]*(Xe[q]+n[q]*(tr-t[q])[:, None])).sum(0))/E, (P+(e[q, None]*n[q]).sum(0))/(g if V@V else E)
    tr = D*1.05; y1, v1 = left(u < 0, tr); a = X[0]-(y1+v1*(-1-tr)); b0 = np.searchsorted(t, tr); sh = ((y1-X[b0]-v[b0]*(tr-tt[b0]))@d)/np.linalg.norm(d); c0 = y1-v1*tr; b0 = np.searchsorted(t, 0.); s0 = ((c0-X[b0]+v[b0]*tt[b0])@d)/np.linalg.norm(d); dv = ((v1-v[b0])@d)/np.linalg.norm(d)      # at the time of the cut
    z = rng.normal(size=3); y0 = c0+c*rng.random()**(1/3)*z/np.linalg.norm(z); tn = np.linalg.norm(y0)
    gone = u+n@y0 < tn; assert np.all(gone[u < 0]); y2, v2 = left(gone, tn+2*c+.02*D); b_ = X[0]-(y2+v2*(-1-tn-2*c-.02*D)); return (a@d)/np.linalg.norm(d), sh, b_, tn, (b_@V)/max(V@V, 1e-99)**.5, s0, dv     # (every quantum that is gone at the first cut is gone at the second one)
def run(job):
    seed, D, nq, w, c, burst, V, reps = job; rng = np.random.default_rng(seed); r = [history(rng, D, nq, w, c, burst, V) for _ in range(reps)]; return [x[0] for x in r], [x[2] for x in r], [x[3] for x in r], [x[1] for x in r], [x[4] for x in r], [x[5] for x in r], [x[6] for x in r]
if __name__ == "__main__":
    ok = True; nq, w = 6000, 1e-7; F = nq*w; print(f"{nq} quanta in a slot, F = energy per time = {F:.0e} M/L")
    cases = [(.05, .005, 0., 0.), (.1, .005, 0., 0.), (.1, .01, 0., 0.), (.1, .005, .04, 0.), (.1, .005, 0., .01)]
    with ProcessPoolExecutor(4) as ex: res = list(ex.map(run, [(100*i+j, D, nq, w, c, bu, V, 150) for i, (D, c, bu, V) in enumerate(cases) for j in range(8)]))
    for i, (D, c, bu, V) in enumerate(cases):
        R = res[8*i:8*i+8]; a = np.concatenate([r[0] for r in R]); b = np.concatenate([np.array(r[1]) for r in R]); tn = np.mean(np.concatenate([r[2] for r in R])); sh = np.concatenate([r[3] for r in R]); ss = sh.std()/len(sh)**.5; s0, dv = (np.concatenate([r[j] for r in R]) for j in (5, 6)); e0, ev = s0.std()/len(s0)**.5, dv.std()/len(dv)**.5; k = .5 if bu else 1.; se = a.std()/len(a)**.5
        if V:
            q = np.concatenate([r[4] for r in R]); sq = q.std()/len(q)**.5; L1 = 1+tn; print(f"D = {D}, cells {c}, hole with the velocity V = {V}: two steps: distance of the hole from the line at the beginning of the slot along V {q.mean():.2e} +- {sq:.0e} (-F V L^2/M = {-F*V*L1**2:.2e}, the mass that the hole loses in the slot), rms around this mean {q.std():.2e}"); ok &= abs(q.mean()+F*V*L1**2) < 5*sq+.05*F*V*L1**2; continue
        sys_ = -k*F*D/3; walk = np.sqrt(k*nq*w**2*1.25/3*(1+tn)**3/3); rest = 2*k*F*(2*c)*(1+tn); rms = np.sqrt((b**2).mean())                  # energy distribution with <e^2> = 1.25 w^2
        print(f"D = {D}, cells {c}, {'emission in bursts' if bu else 'steady emission'}: one step: centre of energy minus hole along X at the time of the cut {s0.mean():.1e} +- {e0:.0e} (0), when the last quanta before the cut have gone out {sh.mean():.2e} +- {ss:.0e} (-F D^2/(3M) = {-k*F*D**2/3:.2e}), difference of the velocities {dv.mean():.2e} +- {ev:.0e} (-F D/(3M) = {-k*F*D/3:.2e}), distance of the hole from the line at the beginning of the slot {a.mean():.2e} +- {se:.0e} (-F D L/(3M) = {sys_:.2e}); two steps: rms along one axis {rms:.2e} (random walk alone {walk:.2e}; bound for the quanta under way {rest:.1e})")
        ok &= abs(rms/walk-1) < .12 and rms < walk+rest and abs(a.mean()-sys_) < 5*se+.1*abs(sys_) and (abs(sh.mean()+k*F*D**2/3) < 5*ss+.1*k*F*D**2/3 or bu > 0) and abs(sh.mean()) < 4*k*F*D**2 and (abs(s0.mean()) < 5*e0+.02*k*F*D**2/3 or bu > 0) and np.abs(s0).max() < 4*k*F*D**2 and abs(dv.mean()+k*F*D/3) < 5*ev+.1*k*F*D/3 and rms < .5*abs(sys_)*(1 if D > .07 else 2)
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
