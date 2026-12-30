"""Referee R1: numerical test of Lemma 5.1(c) (the input for Steps 1 and 3 of Prop 6.1) for true multi-centre configurations.
Directional Taylor jets along random lines; ratio  w^j |d^j(gt - flat)| / (m/w+(|x|+w)^2), j=0..3, sampled at all scales; s in {1/2,1,2}."""
import numpy as np, itertools
from uniform_test import Jet, chi
rng = np.random.default_rng(3)
def poly(n): return np.array([[np.cos(2*np.pi*j/n), np.sin(2*np.pi*j/n), 0] for j in range(n)])
cube = np.array(list(itertools.product([1, -1], repeat=3)))/np.sqrt(3)
tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])/np.sqrt(3)
def setup(P, m, s):
    d = np.linalg.norm(P[0]-P[1:], axis=1); sig = (1/(2*d)).sum()
    D = (sig*m)**(1/3); R = s*D; c = sig/R; r1 = np.sqrt(m)
    mu = m
    for _ in range(200): mu = m*(1-R*R/4)*(1-mu*c)**3/(1+mu*c)
    return dict(P=P, q=R*P, m=m, s=s, sig=sig, D=D, R=R, c=c, r1=r1, mu=mu)
def metric(b, X, e):
    """X (npts,3), directions e (npts,3): jets of (g_tautau, conformal factor of |dx|^2) along x+eps e"""
    z0 = np.zeros(len(X)); xs = [Jet([X[:, i], e[:, i], z0, z0]) for i in range(3)]
    r2 = xs[0]*xs[0]+xs[1]*xs[1]+xs[2]*xs[2]
    Phi = 1+r2/4; N0 = (1-r2/4)/Phi
    m, mu, c, R, r1 = b['m'], b['mu'], b['c'], b['R'], b['r1']
    rho = []
    for q in b['q']:
        y = [xs[i]-q[i] for i in range(3)]; rho.append((y[0]*y[0]+y[1]*y[1]+y[2]*y[2]).sqrt())
    Ha = [0.5/p for p in rho]; H = Ha[0]
    for h in Ha[1:]: H = H+h
    absx = (r2+1e-300).sqrt()
    c0 = chi(2*absx)
    mup, mum = mu/(1-mu*c), mu/(1+mu*c)
    psi = 1+mup*c0*H; phi = 1-mum*c0*H
    gtt = N0*N0*(phi/psi)*(phi/psi); gs = psi*psi*psi*psi/(Phi*Phi)
    PhiR = 1+R*R/4; Aa = 1/((1-mu*c)**2*PhiR); Bb = (1-R*R/4)/PhiR*(1-mu*c)/(1+mu*c)
    for p, h in zip(rho, Ha):
        ca = chi(p/r1); nin = (1-mu*h)/(1+mu*h); u = (1+mu*h)*(1+mu*h)
        gtt = ca*(Bb**2*nin*nin)+(1-ca)*gtt; gs = ca*(Aa**2*u*u)+(1-ca)*gs
    return gtt, gs, np.min([p.c[0] for p in rho], 0)
for name, P in (('triangle', poly(3)), ('7-gon', poly(7)), ('tetrahedron', tet), ('cube', cube)):
    for s in (0.5, 1., 2.):
        rows = []
        for m in (1e-4, 1e-6, 1e-8, 1e-10):
            b = setup(P, m, s)
            pts = []
            for _ in range(60000):
                a = rng.integers(len(P)); u = rng.normal(size=3); u /= np.linalg.norm(u)
                pts.append((b['q'][a] if rng.random() < .7 else 0)+np.exp(rng.uniform(np.log(4*b['mu']), np.log(0.6)))*u)
            X = np.array(pts); e = rng.normal(size=X.shape); e /= np.linalg.norm(e, axis=1)[:, None]
            gtt, gs, rmin = metric(b, X, e)
            keep = (rmin >= 4*b['mu']) & (np.linalg.norm(X, axis=1) <= .5)
            w = np.minimum(1, m+rmin); bound = m/w+(np.linalg.norm(X, axis=1)+w)**2
            rat = []
            for j in range(4):
                v = np.maximum(np.abs(gtt.d(j)-(j == 0)), np.abs(gs.d(j)-(j == 0)))*w**j/bound
                rat.append(v[keep].max())
            pos = (gtt.c[0][keep].min(), gs.c[0][keep].min())
            rows.append((m, rat, pos))
        print(f'{name:12s} s={s}: ' + ' | '.join('m=%.0e: ' % m+' '.join('%.3g' % z for z in rat) for m, rat, pos in rows), ' min(g_tt,g_xx)=', tuple(round(float(z), 3) for z in rows[-1][2]), flush=True)
