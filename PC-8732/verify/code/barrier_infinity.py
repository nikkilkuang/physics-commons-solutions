#!/usr/bin/env python3
"""Theorem 9 with data at null infinity only (assumption R7): no field near the horizon is used.

Units r_h = 1, T_H = 1/4pi.  f_j: packets that reach future null infinity, a_k: packets that come in from past null infinity (vacuum).
Input: the reflection matrix R_jk = [f_j, a_k^*] of the linear wave equation (amplitude r' = -(t/t^*) r^*, own integration in barrier_period.py) and <f_i^* f_j> (Gamma n quanta).
The operators c = (1 - R^+ R)^{-1/2} (a - R^+ f) are oscillators that commute with all f_j.  A combination of them belongs to the later hole if it also commutes with the radiation that went out before the period.
1. exact algebra for random reflection matrices (commutators, and c = r b + t' a if f = t b + r' a).
2. kappa for periods of finite length: a_k come in during the period, f_j are ALL packets that go out before its end, also earlier ones (waves of low frequency are reflected far outside and go out before the period).
   S(f_0 X) - S(X), X = later packets f of the period and all c, Gaussian state with the mean values that follow from the input.  The current packet f_0 is in the middle of the period.
   Modes with 1 - R^+R < cut are left out (then errors of the reflection law are amplified at most by cut^{-1/2}); 'before' = number of earlier packets in B; 'out' = largest commutator of a c with still earlier radiation.
3. the emission after the Page time need not have Hawking's spectrum: largest value of the sum over all waves of g(nu) - g((1-Gamma) nu) - Gamma nu w/T_H over all mean numbers Gamma nu(w,l),
   (i) if only the luminosity is Hawking's, (ii) per unit of time without any condition (concave in nu; Lagrange multiplier; tested with random spectra; two grids of greybody factors).
4. errors of the reflection law: absorption probabilities Gamma + eps instead of Gamma in all waves with l <= L.  With Hawking's mean numbers of outgoing quanta kappa hardly changes; if only the luminosity is fixed, the hole can emit through waves that classically do not pass the barrier.
usage: barrier_infinity.py        Output: data/barrier_infinity.json
"""
import numpy as np, json, os
import barrier_period as bp
from barrier_period import g, TH, scatter, entropy
w, M, dt, n = bp.w, bp.M, bp.dt, bp.n
ph = lambda idx: np.exp(-1j*np.outer(np.asarray(idx)*dt, w))/np.sqrt(M)  # field at the times idx*dt, all frequencies of the band
def algebra(rng, m=7, k=5):
    X = rng.normal(size=(m, k))+1j*rng.normal(size=(m, k)); R = X/np.linalg.norm(X, 2)*rng.uniform(.3, .999)
    e, U = np.linalg.eigh(np.eye(k)-R.conj().T@R); Y = (U/np.sqrt(e))@U.conj().T   # c = Y (a - R^+ f);  vectors (coefficients of f, of a), commutator = C G C'^+ with G = [[1, R],[R^+, 1]]
    G = np.block([[np.eye(m), R], [R.conj().T, np.eye(k)]]); C = np.hstack([-Y@R.conj().T, Y]); Fv = np.hstack([np.eye(m), np.zeros((m, k))])
    return max(abs(C@G@C.conj().T-np.eye(k)).max(), abs(C@G@Fv.conj().T).max())
def channel(t, r, K, before, cut):
    G = abs(t)**2; rp = -(t/t.conj())*r.conj(); fs = np.arange(-K-before, K+1); ks = np.arange(-K, K+1); Pf = ph(fs); Pa = ph(ks); R = (Pf*rp)@Pa.conj().T     # [f_j, a_k^*]
    e, U = np.linalg.eigh(R.conj().T@R); k = 1-e > cut; V = U[:, k]/np.sqrt(1-e[k]); out = float(np.linalg.norm((ph(np.arange(-K-before-100, -K-before))*rp)@Pa.conj().T@V, 2))
    A = np.vstack([np.eye(len(fs))[K+before:], -V.conj().T@R.conj().T]); N = (Pf.conj()*(G*n))@Pf.T; N = A.conj()@N@A.T                                       # mean values of f_0..f_K and of all c (a gives zero on the state)
    return entropy(N)-entropy(N[1:, 1:]), out
def modes(suffix):                                                       # all waves of photons and gravitons: frequency, Gamma, weight (2l+1) * 2 polarisations * dw/2pi
    W, G, Q = [], [], []
    for s in (1, 2):
        d = np.load(os.path.join(bp.DATA, f"greybody_s{s}{suffix}.npz")); x, wt = np.polynomial.legendre.leggauss(d["w"].size); c = 2*d["w"][0]/(1+x[0]); assert np.allclose(c*(1+x)/2, d["w"]); q = c*wt/2/np.pi
        for l, row in zip(d["ls"], d["G"]): W.append(d["w"]); G.append(np.clip(row, 0, 1-1e-13)); Q.append((2*l+1)*q)
    W, G, Q = map(np.concatenate, (W, G, Q)); k = G > 1e-14; return W[k], G[k], Q[k]
def best(W, G, b):                                                       # nu that maximises g(nu) - g((1-G) nu) - b G nu w for every wave (bisection for ln nu)
    lo, hi = np.full(W.size, -90.), np.full(W.size, 30.)
    for _ in range(120): x = (lo+hi)/2; up = np.logaddexp(0, -x) - (1-G)*np.logaddexp(0, -x-np.log1p(-G)) - b*G*W > 0; lo = np.where(up, x, lo); hi = np.where(up, hi, x)
    return np.exp((lo+hi)/2)
def spectra(suffix="", rng=None):
    W, G, Q = modes(suffix); n = 1/np.expm1(W/TH); ex = lambda nu: float((Q*(g(nu)-g((1-G)*nu)-G*nu*W/TH)).sum()); lum = lambda nu: float((Q*G*nu*W/TH).sum()); L = lum(n)
    lo, hi = .5/TH, 2/TH
    for _ in range(60): b = (lo+hi)/2; lo, hi = (b, hi) if lum(best(W, G, b)) > L else (lo, b)
    nu = best(W, G, b); free = best(W, G, 1/TH); worst = -1e9
    if rng is not None:                                                  # other spectra with the same luminosity give less
        for _ in range(300): v = nu*np.exp(rng.uniform(0, 1)*np.interp(W, np.linspace(0, 3.2, 12), rng.normal(size=12))); v = v*L/lum(v); worst = max(worst, ex(v)/L)
    return dict(hawking=ex(n)/L, luminosity=ex(nu)/L, multiplier=b*TH, quanta=float((Q*G*nu).sum()/(Q*G*n).sum()), free=ex(free)/L, free_luminosity=lum(free)/L, random=worst, rate=L)
def errors(eps, L=8):
    W, G0, G, Q = [], [], [], []
    for s in (1, 2):
        d = np.load(os.path.join(bp.DATA, f"greybody_s{s}.npz")); x, wt = np.polynomial.legendre.leggauss(d["w"].size); q = 2*d["w"][0]/(1+x[0])*wt/2/np.pi; have = {int(l): np.clip(row, 0, 1-1e-13) for l, row in zip(d["ls"], d["G"])}
        for l in range(s, max(L, *have)+1): r = have.get(l, np.zeros_like(q)); W.append(d["w"]); G0.append(r); G.append(np.minimum(r+eps*(l <= L), 1-1e-13)); Q.append((2*l+1)*q)
    W, G0, G, Q = map(np.concatenate, (W, G0, G, Q)); k = G > 1e-14; W, G0, G, Q = W[k], G0[k], G[k], Q[k]; n = 1/np.expm1(W/TH); LH = float((Q*G0*n*W/TH).sum())
    ex = lambda nu: float((Q*(g(nu)-g((1-G)*nu)-G*nu*W/TH)).sum())/LH; lo, hi = 1e-3/TH, 100/TH
    for _ in range(80): b = (lo+hi)/2; lo, hi = (b, hi) if float((Q*G*best(W, G, b)*W/TH).sum()) > LH else (lo, b)
    return dict(eps=eps, L=L, hawking=ex(G0*n/G), luminosity=ex(best(W, G, b)))
if __name__ == "__main__":
    rng = np.random.default_rng(3); alg = max(algebra(rng) for _ in range(200)); print(f"1. 200 random reflection matrices: [c, c^*] = 1 and [c, f^*] = 0 to {alg:.0e}")
    D = []
    for s, ls in ((1, (1, 2, 3, 4)), (2, (2, 3, 4))):
        for l in ls: t, r = scatter(s, l, w); D.append((2*l+1, t, r))
    one = max(float(abs(abs(t)**2+abs(r)**2-1).max()) for _, t, r in D); print(f"   |t|^2 + |r|^2 = 1 to {one:.0e}")
    lost = sum(q*float((abs(t)**2*n*w/TH).sum()/M) for q, t, r in D); lim = sum(q*float((g(n)-g((1-abs(t)**2)*n)).sum()/M) for q, t, r in D)/lost-1; print(f"2. long periods: kappa = {lim:.5f}"); rows = []; ok = alg < 1e-9 and one < 1e-5
    for before, cut in ((300, 1e-6), (100, 1e-6), (300, 1e-4), (0, 1e-6)):
        ks = []
        for K in (7, 11, 15, 20, 40): v = [(q, *channel(t, r, K, before, cut)) for q, t, r in D]; ks.append(dict(period=(2*K+1)*dt, kappa=sum(q*x for q, x, _ in v)/lost-1, out=max(o for *_, o in v)))
        rows.append(dict(before=before, cut=cut, rows=ks)); print(f"   {before} earlier packets in B, cut = {cut:.0e}; period (r_h): kappa (commutator with still earlier radiation)   " + "; ".join(f"{x['period']:.0f}: {x['kappa']:.4f} ({x['out']:.0e})" for x in ks), flush=True)
        if before: ok &= all(x["kappa"] > lim-1e-4 for x in ks)
    nc = {q: sum(m*float(np.where(abs(t)**2 > q, g(n)-g((1-abs(t)**2)*n), g(abs(t)**2*n)).sum()/M) for m, t, r in D)/lost-1 for q in (1e-6, 1e-5, 1e-4, 1e-3)}; print("   long periods without c where Gamma < q: " + "; ".join(f"q = {q:.0e}: {k:.4f}" for q, k in nc.items()))
    ok &= rows[0]["rows"][-1]["kappa"]-lim < 6e-4 and max(abs(x["kappa"]-y["kappa"]) for x, y in zip(rows[0]["rows"], rows[1]["rows"])) < 2e-4
    A, A2 = spectra("", rng), spectra("_check"); page = json.load(open(os.path.join(bp.DATA, "barrier_bound.json")))["page"]; k = A["luminosity"]; A["deviation"] = k*page/(1+k); A["fraction"] = 100*k/(1+k); A["second"] = max(abs(A[q]-A2[q]) for q in ("hawking", "luminosity", "free"))
    print(f"3. kappa with Hawking's spectrum {A['hawking']:.5f}; only the luminosity known: {k:.5f} (multiplier {A['multiplier']:.4f}/T_H, {A['quanta']:.3f} times Hawking's number of quanta), 300 other spectra at most {A['random']:.5f}; largest deviation {A['deviation']:.4f} S0 = {A['fraction']:.2f} % of the maximum")
    print(f"   no condition on the emission: per unit of time at most {A['free']:.5f} times Hawking's loss of S_BH (reached with {A['free_luminosity']:.3f} times his luminosity); second grid agrees to {A['second']:.0e}")
    ok &= A["random"] < k and A["second"] < 1e-4 and abs(A["hawking"]-lim) < 3e-5
    E = [errors(e, L) for e in (0., 1e-4, 1e-3) for L in (3, 8, 30)]; print("4. absorption probabilities Gamma + eps for l <= L: kappa with Hawking's mean numbers / if only the luminosity is Hawking's:  " + "; ".join(f"eps = {e['eps']:.0e}, L = {e['L']}: {e['hawking']:.4f} / {e['luminosity']:.4f}" for e in E))
    ok &= max(abs(e["hawking"]-A["hawking"])+abs(e["luminosity"]-A["luminosity"]) for e in E[:3]) < 1e-6
    json.dump(dict(limit=lim, algebra=alg, runs=rows, without_c={f"{q:.0e}": k for q, k in nc.items()}, spectra=A, errors=E), open(os.path.join(bp.DATA, "barrier_infinity.json"), "w"), indent=1); print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
