#!/usr/bin/env python3
"""Theorem 9 for a finite time: how long the reflected waves must stay outside the stretched horizon.

Units r_h = 1, T_H = 1/4pi.  The Regge-Wheeler equation is integrated for a wave that comes from the direction of the horizon (transmission t, reflection r, with phases).
b is thermal, f = t b goes out, c = r b falls back.  Packets with all frequencies of the band (w1, w2), one in every time 2pi/(w2-w1) (about 4 r_h).
X = the later packets f_1..f_K and the reflected packets c_{-K}..c_K.  For the Gaussian state with the mean values <f*f>, <c*c>, <c*f> of these packets
    S(f_0 X) - S(X)   is the largest fall of the entropy of the hole (strong subadditivity),
and kappa(period) = this, summed over the partial waves, divided by the fall of S_BH, minus 1.   Period = (2K+1) packets.
For a long period it is the integral of g(n) - g((1-Gamma) n).      usage: barrier_period.py        Output: data/barrier_period.json
"""
import numpy as np, json, os
from scipy.special import lambertw
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"); TH = 1/(4*np.pi)
g = lambda n: np.where(n > 1e-300, (n+1)*np.log1p(np.maximum(n, 0)) - n*np.log(np.maximum(n, 1e-300)), 0.)
def scatter(s, l, w, R=400., x0=-36., h=.02):                         # t and r for all frequencies at once (Runge-Kutta from R inwards; outgoing series at R)
    X = R + np.log(R-1); N = int(round((X-x0)/h)); h = (X-x0)/N; x = X - h/2*np.arange(2*N+1); y = lambertw(np.exp(np.minimum(x-1, 700))).real; y = np.where(x < 700, y, 0)
    rr = 1+y; V = y/rr*(l*(l+1)/rr**2 + (1-s*s)/rr**3); a = [np.ones_like(w)+0j]; am = 0*w
    for n in range(1, 16): a.append(((n*(n-1)-l*(l+1))*a[-1] - (n*(n-2)+1-s*s)*(a[-2] if n > 1 else am))/(2j*w*n))
    u = sum(c*R**-n for n, c in enumerate(a)); du = sum(-n*c*R**-(n+1.) for n, c in enumerate(a)); e = np.exp(1j*w*X); p = u*e; q = e*(1j*w*u + (1-1/R)*du); W = w*w
    for i in range(N):                                                # p' = q, q' = (V - w^2) p, backwards
        v0, v1, v2 = V[2*i]-W, V[2*i+1]-W, V[2*i+2]-W; k1, m1 = q, v0*p; k2, m2 = q-h/2*m1, v1*(p-h/2*k1); k3, m3 = q-h/2*m2, v1*(p-h/2*k2); k4, m4 = q-h*m3, v2*(p-h*k3)
        p = p - h/6*(k1+2*k2+2*k3+k4); q = q - h/6*(m1+2*m2+2*m3+m4)
    A = (p+q/(1j*w))/2*np.exp(-1j*w*x0); B = (p-q/(1j*w))/2*np.exp(1j*w*x0); return 1/A, B/A
w1, w2 = .02, 1.6; M = 1600; w = w1 + (np.arange(M)+.5)*(w2-w1)/M; n = 1/np.expm1(w/TH); dt = 2*np.pi/(w2-w1); KS = (1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 15, 22, 40)
def entropy(N): return float(g(np.maximum(np.linalg.eigvalsh(N), 0)).sum())
def channel(s, l):
    t, r = scatter(s, l, w); G = abs(t)**2; F = lambda z, j: (z*np.exp(1j*w*dt*j)).sum()/M; Km = max(KS); js = np.arange(-2*Km-1, 2*Km+2); ff, cc, cf = ({j: F(z, j) for j in js} for z in (G*n, abs(r)**2*n, r.conj()*t*n)); out = []
    for K in KS:
        fs = np.arange(0, K+1); cs = np.arange(-K, K+1)                 # <a_i^* a_j> with a = (f_0..f_K, c_-K..c_K)
        N = np.block([[np.array([[ff[i-j] for j in fs] for i in fs]), np.array([[cf[j-i].conj() for j in cs] for i in fs])], [np.array([[cf[i-j] for j in fs] for i in cs]), np.array([[cc[i-j] for j in cs] for i in cs])]])
        out.append(entropy(N) - entropy(N[1:, 1:]))
    single = entropy(np.array([[ff[0], cf[0].conj()], [cf[0], cc[0]]])) - entropy(np.array([[cc[0]]]))
    return out, single, float((G*n*w/TH).sum()/M), float((g(n)-g((1-G)*n)).sum()/M), float(abs(G+abs(r)**2-1).max()), G
if __name__ == "__main__":
    ok = True; tot = np.zeros(len(KS)); one = lost = lim = 0.; res = {}
    for s, ls in ((1, (1, 2, 3, 4)), (2, (2, 3, 4))):
        d = np.load(os.path.join(DATA, f"greybody_s{s}.npz"))
        for l in ls:
            o, sg, E, L, uni, G = channel(s, l); tot += (2*l+1)*np.array(o); one += (2*l+1)*sg; lost += (2*l+1)*E; lim += (2*l+1)*L; ref = np.interp(d["w"], w, G); sel = (d["w"] > .05) & (d["w"] < 1.5); dev = float(abs(ref-d["G"][list(d["ls"]).index(l)])[sel].max()); ok &= uni < 1e-5 and dev < 2e-3
            print(f"   s = {s}, l = {l}: |t|^2 + |r|^2 = 1 to {uni:.0e}; Gamma against greybody.py {dev:.0e}; fall of S_BH per packet {E:.2e}", flush=True)
    kap = tot/lost-1; k0 = lim/lost-1; ok &= abs(k0-.042545) < 3e-5 and all(np.diff(kap) < 1e-9) and abs(kap[-1]-k0) < 3e-5
    print(f"one packet lasts {dt:.2f} r_h; kappa for a long time {k0:.5f}; with a single reflected packet {one/lost-1:.3f}")
    print("period (r_h): kappa   " + "; ".join(f"{(2*K+1)*dt:.0f}: {k:.5f}" for K, k in zip(KS, kap)))
    json.dump(dict(dt=dt, limit=k0, single=one/lost-1, rows=[dict(K=K, period=(2*K+1)*dt, kappa=float(k)) for K, k in zip(KS, kap)]), open(os.path.join(DATA, "barrier_period.json"), "w"), indent=1); print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
