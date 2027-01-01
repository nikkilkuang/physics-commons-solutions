"""Persistent parallel workers for the fold analysis in the full function space.
Each worker owns one population (seed s, overlap target Q) and keeps it between calls, so only a short re-equilibration is needed when f changes a little."""
import multiprocessing as mp, numpy as np, time, json
from pdlib import *

def _worker(conn, U, seed, W, gs):
    P = None; ab = None; s = None
    while True:
        m = conn.recv()
        if m is None: break
        f, Q, burn, meas, a0, reset = m
        if P is None: P = Pop(f, U=U, seed=seed, W=W); reset = True
        else: P.set_f(f)
        if reset: P.reset(); ab = a0; s = P.step(ab)
        q = s['q']; n = 0
        while q > Q+0.02 and n < 200: s = P.step(ab*(1-min(0.02*n, 0.30))); q = s['q']; n += 1
        rec = []; Gm = np.zeros(P.p)
        for it in range(burn+meas):
            e = np.clip((Q-q)/max(s['dqda'], 1e-4), -3, 3); ab += 0.3*e; al = ab+0.7*e
            s = P.step(al, gs=gs if it >= burn else 0); q = s['q']
            if it >= burn: rec.append((al, q, al*P.eG-s['lz'], P.eG, s['m'], s['fail'])); Gm += P.G
        conn.send((np.mean(rec, 0), Gm/meas))

class Farm:
    def __init__(self, nw=15, U=1 << 15, W=512, gs=2, seed0=100):
        self.nw = nw; self.c = []; self.pr = []; self.seed0 = seed0
        for i in range(nw):
            a, b = mp.Pipe(); pr = mp.Process(target=_worker, args=(b, U, seed0+i, W, gs), daemon=True); pr.start(); self.c.append(a); self.pr.append(pr)
    def fold(self, f, Qs, burn=20, meas=30, a0=38., reset=False, deg=2):
        """Qs: list of overlaps; workers are dealt over them (several seeds per Q). Returns fold data, gradients and seed-based errors."""
        nq = len(Qs); order = np.argsort(Qs)[::-1]
        for i in range(self.nw): self.c[i].send((f, float(Qs[i % nq]), burn, meas, a0, reset))
        R = [c.recv() for c in self.c]; rows = np.array([r[0] for r in R]); Gs = np.array([r[1] for r in R])
        return analyse(f, rows, Gs, nq, deg)
    def close(self):
        for c in self.c: c.send(None)

def _fit(rows, Gs, deg, wd):
    x = rows[:, 1]; x0 = x.mean(); y = x-x0
    ca = np.polyfit(y, rows[:, 0], deg); xx = np.linspace(y.min(), y.max(), 2001); i = np.argmin(np.polyval(ca, xx)); xd = xx[i]
    out = dict(alpha_d=np.polyval(ca, xd), Q_d=xd+x0, interior=0 < i < 2000)
    for k, name in ((2, 'Sigma_d'), (3, 'e')): c = np.polyfit(y, rows[:, k], deg); out[name] = np.polyval(c, xd); out['d'+name] = np.polyval(np.polyder(c), xd)
    V = np.vander(y, deg+1); C = np.linalg.lstsq(V, Gs, rcond=None)[0]; v = np.array([xd**(deg-j) for j in range(deg+1)]); dv = np.array([(deg-j)*xd**(deg-j-1) if j < deg else 0. for j in range(deg+1)])
    out['G'] = v@C; out['dG'] = dv@C
    return out

def analyse(f, rows, Gs, nq, deg=2):
    r = _fit(rows, Gs, deg, None); n = len(rows); ns = n//nq; keys = ('alpha_d', 'Q_d', 'Sigma_d', 'e', 'de')
    if ns >= 2:   # jackknife over seed groups (each group = one seed per Q)
        js = [_fit(np.delete(rows, np.arange(g*nq, (g+1)*nq), 0), np.delete(Gs, np.arange(g*nq, (g+1)*nq), 0), deg, None) for g in range(ns)]
        for k in keys: v = np.array([j[k] for j in js]); r[k+'_err'] = float(np.sqrt((ns-1)/ns*np.sum((v-v.mean())**2)))
        for k in ('G', 'dG'): v = np.array([j[k] for j in js]); r[k+'_err'] = np.sqrt((ns-1)/ns*np.sum((v-v.mean(0))**2, 0))
    r['ga'] = -r['alpha_d']*(r['dG']/r['de']-1)              # p * dalpha_d/df_a, gauge: sum n f ga = 0
    r['gS'] = -r['alpha_d']*(r['G']-r['e'])-r['e']*r['ga']   # p * dSigma_d/df_a
    r['rows'] = rows; r['alphaKS'] = ks(f)[0]
    return r
