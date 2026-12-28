#!/usr/bin/env python3
"""Theorem 9: how fast the entropy of a given hole can fall if the waves outside the stretched horizon obey the linear wave equation.

Packets in the order of time.  A packet B comes from the direction of the horizon with the mean number n = 1/(e^{w/T_H}-1) of quanta.  The barrier
lets the fraction Gamma through (F, goes out) and sends the rest back (A, falls onto the hole).  From outside comes the vacuum, or fresh thermal
radiation of the temperature tau*T_H with n_T quanta per packet, which is purified outside.  A belongs to the rest R' that remains when F has gone, so
   S(R) + S(in) - S(R') = S(F|R') <= S(F|A),
and S(F|A) is largest for the Gaussian state with the same mean values:  g(n) + g(n_T) - g(n_A),  n_A = (1-Gamma) n + Gamma n_T.
So the entropy of the hole falls at most by  sum g(n) - g(n_A),  while S_BH falls by  sum (n - n_A) w/T_H.  The difference is
sum D(thermal n_A || thermal n) >= 0;   kappa(tau) = this sum / fall of S_BH.   For tau > 1 the hole grows; then -kappa is what may be missing.
In empty space D <= Gamma n [1 + (1-Gamma) ln(1-Gamma)/Gamma] <= Gamma n: at most one unit for each quantum that comes out, for every barrier.
1. kappa with the greybody factors of photons and gravitons (data/greybody_s1.npz, _s2.npz; units r_h = 1, T_H = 1/4pi), with the quadrature of
   fluxes.py and with a spline on another grid.   The part of the entropy production beta - 1 that is correlation between F and A.
2. The inequality S(B) - S(A) <= g(n) - g((1-Gamma) n) for random states of one and of two modes (Fock space), equality for thermal ones.
3. A hole of qubits with a barrier (fermionic modes, h(p) in the place of g(n)): in every step an arbitrary unitary acts on the hole, one of its
   qubits meets the barrier, the transmitted part leaves.  Checked: S(R') >= S(R) - [h(p) - h((1-Gamma)p)] for random unitaries, for permutations
   and for local unitaries.  Equality for a hole that puts the reflected waves away and never uses them again.
4. A hole that reaches the bound (Supplement, S6): K reflected packets with (1-Gamma) n quanta are turned by a unitary into K2 packets with n quanta and a rest.
   Eigenvectors are assigned in the order of the eigenvalues, with type classes (states with the same number of quanta).  Mutual information of the new
   packets and the rest.
5. Other massless fields: a scalar, a neutrino (n = 1/(e^{w/T_H}+1); h(n) in the place of g(n), relative entropy of fermionic modes), greybody_s0.npz, _s0.5.npz.
   All four also with the second grid of greybody factors (greybody_s*_check.npz).
6. Waves that the barrier amplifies (rotating holes): f = sqrt(1+a) v - sqrt(a) b^+, c = sqrt(1+a) b - sqrt(a) v^+, vacuum in v, n quanta in b.  Exact distribution of the
   quanta in c, entropy of c, and g(n) - S(c) + a (1+n) ln(1+1/n) = relative entropy of c to b.
Output: data/barrier_bound.json
"""
import numpy as np, json, os
from math import comb
from scipy.interpolate import CubicSpline
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data"); ok = True; TH = 1/(4*np.pi)
def g(n): n = np.asarray(n, float); return np.where(n > 1e-300, (n+1)*np.log1p(n) - n*np.log(np.where(n > 1e-300, n, 1)), 0.)
def D(m, n):                                                        # relative entropy of thermal states, stable for m close to n
    m, n = np.broadcast_arrays(np.asarray(m, float), np.asarray(n, float)); d = (m-n)/n; e = (m-n)/(1+n)
    f = lambda x: np.where(abs(x) > 1e-4, (1+x)*np.log(np.maximum(1+x, 1e-300)) - x, x**2/2 - x**3/6)
    return n*f(d) - (1+n)*f(e)                                       # = m ln(m/n) - (1+m) ln((1+m)/(1+n))

def rates(tau, second=False, spins=(1, 2)):
    o = np.zeros(8)                                                  # fall of S_BH, largest fall of the entropy of the hole, sum of D, thermodynamic entropy of F, correlation of F and A, number of quanta, simple bound for D, entropy that falls in, weighted with Gamma
    for s in spins:
        d = np.load(os.path.join(DATA, f"greybody_s{s}.npz")); w, wt, G, ls = d["w"], d["wt"], np.clip(d["G"], 0, 1), d["ls"]
        if second:
            v = np.linspace(w[0], w[-1], 20001); G = np.minimum(np.exp(np.array([CubicSpline(w, np.log(np.maximum(x, 1e-300)))(v) for x in G])), 1.); w = v; wt = np.full(len(v), v[1]-v[0]); wt[[0, -1]] /= 2
        n = 1/np.expm1(w/TH); nT = 1/np.expm1(np.minimum(w/(tau*TH), 700.)) if tau > 0 else 0*w; nA = (1-G)*n + G*nT; W = wt*(2*ls+1)[:, None]*2/(2*np.pi)
        nF = G*n + (1-G)*nT
        o += [(W*(n-nA)*w/TH).sum(), (W*(g(n)-g(nA))).sum(), (W*D(nA, n)).sum(), (W*(g(nF)-g(nT))).sum(), (W*(g(nF)+g(nA)-g(n)-g(nT))).sum(), (W*G*n).sum(), (W*n*(G + (1-G)*np.log(np.maximum(1-G, 1e-300)))).sum(), (W*G*g(nT)).sum()]
    return o

print("1. how much faster the entropy of the hole can fall (or how much slower it can grow) than S_BH\n   T/T_H    kappa      second quadrature   entropy production of the evaporation   largest deviation if the surroundings are there after the Page time")
rows = []; beta = (lambda o: o[3]/o[0])(rates(0.)); page = beta/(1+beta)
for tau in (0., .25, .5, .7, .8, .9, .95, .99, 1.01, 1.05, 1.1):
    a, b = rates(tau), rates(tau, True); k = a[2]/a[0]; k2 = b[2]/b[0]; X = a[3]/a[0]-1; dev = k/(1+k)*page if tau < 1 else None
    ok &= abs(a[1] - a[0] - a[2]) < 1e-10*abs(a[1]) and abs(k-k2) < 1e-4 and 0 <= (k if tau < 1 else -k) <= (X if tau < 1 else -X)
    rows.append(dict(tau=tau, kappa=k, second=k2, production=X, deviation=dev, falls_in=a[7]/a[0])); print(f"   {tau:4.2f}   {k: .5f}     {k2: .5f}            {X: .4f}                                 " + (f"{dev:.5f} S0" if dev else "-"))
o = rates(0.); one = {s: (lambda q: (q[2]/q[0], q[3]/q[0]))(rates(0., spins=(s,))) for s in (1, 2)}; share = o[4]/(o[3]-o[0])
ok &= abs(o[4] + o[2] - (o[3]-o[0])) < 1e-12
print(f"   beta = {beta:.5f}, S_BH(u_P)/S0 = {page:.5f};  photons alone {one[1][0]:.4f} (beta {one[1][1]:.4f}), gravitons alone {one[2][0]:.4f} (beta {one[2][1]:.4f})")
print(f"   correlation of what comes out with what is reflected = {share:.4f} of the entropy production beta - 1")
per = o[2]/o[5]; quantum = o[0]/o[5]; ok &= o[2] <= o[6] <= o[5]
print(f"   per quantum that comes out: S_BH falls by {quantum:.3f}, the deviation grows at most by {per:.4f} (simple bound {o[6]/o[5]:.4f}, for every barrier 1), so kappa <= {o[5]/o[0]:.4f} without the greybody factors")
kap = {r["tau"]: r["kappa"] for r in rows}; hist = {e: kap[1-e]-kap[1+e] for e in (.01, .05, .1)}; print("   reversible history, grown at (1+e)T_H and evaporated at (1-e)T_H: largest deviation " + ", ".join(f"{v:.4f} S0 (e = {e})" for e, v in hist.items()) + f";  grown at 1.05 T_H, evaporated in empty space: {kap[0.]-kap[1.05]:.4f} S0")
print("   entropy of the thermal radiation that falls in and is absorbed, in units of the entropy that the hole loses: " + ", ".join(f"{r['falls_in']:.2f} (T = {r['tau']} T_H)" for r in rows if r["tau"] in (.8, .9, .95, .99)))
eq = o[2]/o[0]; eqdev = eq/(1+eq); print(f"   a hole that is maximally mixed at its formation (S = S0): largest deviation from S_BH {eqdev:.4f} S0")

def loose(eta):                                                      # kappa if the correlation <c*f> is smaller than that of the linear wave equation by the fraction eta
    fall = 0.
    for s in (1, 2):
        d = np.load(os.path.join(DATA, f"greybody_s{s}.npz")); w, G = d["w"], np.clip(d["G"], 0, 1); W = d["wt"]*(2*d["ls"]+1)[:, None]*2/(2*np.pi); n = 1/np.expm1(w/TH); det = G*(1-G)*n*n*(1-(1-eta)**2); e = n/2 + np.sqrt(np.maximum(n*n/4-det, 0)); fall += (W*(g(e)+g(det/e)-g((1-G)*n))).sum()
    return float(fall/o[0]-1)
acc = {e: loose(e) for e in (0., 1e-4, 1e-3, 1e-2)}; ok &= abs(acc[0.]-kap[0.]) < 1e-10; print("   kappa if <c*f> is smaller by the fraction eta: " + ", ".join(f"{v:.4f} (eta = {e:g})" for e, v in acc.items()))
supply = (2*3+2*5)/24/o[0]; print(f"   thermal waves from the direction of the horizon in the lowest partial waves (photons l = 1, gravitons l = 2): {supply:.0f} times the entropy that S_BH loses")      # pi T/6 = 1/24 for each channel

rng = np.random.default_rng(1)
def ent(r): p = np.linalg.eigvalsh(r); p = p[p > 1e-14]; return float(-(p*np.log(p)).sum())
def loss(K, G):                                                      # Kraus operators: every quantum is reflected with the probability 1-G
    out = []
    for l in range(K):
        M = np.zeros((K, K))
        for m in range(l, K): M[m-l, m] = np.sqrt(comb(m, l)*G**l*(1-G)**(m-l))
        out.append(M)
    return out
def rand(d, damp): r = rng.integers(1, d+1); X = (rng.normal(size=(d, r))+1j*rng.normal(size=(d, r)))*damp[:, None]; q = X@X.conj().T; return q/np.trace(q).real
w1 = w2 = -np.inf; K = 8; N = np.arange(K)
for t in range(3000):
    rho = rand(K, np.exp(-rng.uniform(0, 2)*N)) if t % 3 else np.diag((lambda p: p/p.sum())(rng.random(K)**rng.integers(1, 8)*np.exp(-rng.uniform(0, 3)*N))).astype(complex)
    G = rng.random(); A = sum(k@rho@k.T for k in loss(K, G)); n = float((np.diag(rho).real*N).sum()); w1 = max(w1, ent(rho)-ent(A)-float(g(n)-g((1-G)*n)))
K = 4; N = np.arange(K)
for t in range(1000):
    rho = rand(K*K, np.exp(-rng.uniform(0, 2)*np.add.outer(N, N).ravel())); G1, G2 = rng.random(2); A = sum(np.kron(a, b)@rho@np.kron(a, b).T for a in loss(K, G1) for b in loss(K, G2)); p = np.diag(rho).real.reshape(K, K)
    n1, n2 = (p.sum(1)*N).sum(), (p.sum(0)*N).sum(); w2 = max(w2, ent(rho)-ent(A)-float(g(n1)-g((1-G1)*n1)+g(n2)-g((1-G2)*n2)))
K = 60; n, G = .7, .4; p = (n/(n+1))**np.arange(K)/(n+1); eqd = ent(np.diag(p)) - ent(sum(k@np.diag(p)@k.T for k in loss(K, G))) - float(g(n)-g((1-G)*n))
ok &= w1 <= 1e-10 and w2 <= 1e-10 and abs(eqd) < 1e-9
print(f"2. S(B) - S(A) - [g(n) - g((1-Gamma)n)]: largest value {w1:.1e} for 3000 states of one mode, {w2:.1e} for 1000 states of two modes; thermal state {eqd:.1e}")

h = lambda p: 0. if p <= 0 or p >= 1 else float(-p*np.log(p)-(1-p)*np.log(1-p))
def haar(d): q, r = np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))); return q*(np.diag(r)/abs(np.diag(r)))
def step(rho, n, V, G):                                              # rho on n qubits; V acts; qubit 0 meets the barrier, its reflected part stays; returns the new state, p = mean number of the wave B
    rho = V@rho@V.conj().T; d = 2**(n-1); r = rho.reshape(2, d, 2, d); p = float(np.trace(r[1, :, 1, :]).real)
    out = np.zeros_like(r); out[0, :, 0, :] = r[0, :, 0, :] + G*r[1, :, 1, :]; out[1, :, 1, :] = (1-G)*r[1, :, 1, :]; s = np.sqrt(1-G); out[0, :, 1, :] = s*r[0, :, 1, :]; out[1, :, 0, :] = s*r[1, :, 0, :]
    return out.reshape(2*d, 2*d), p
n = 7; w3 = -np.inf; cnt = 0
for t in range(60):
    kind = t % 3; d = 2**n; psi = rng.normal(size=(d, 2**rng.integers(0, n+1)))+0j; rho = psi@psi.conj().T; rho /= np.trace(rho).real
    for j in range(5):
        V = haar(d) if kind == 0 else np.eye(d)[rng.permutation(d)].astype(complex) if kind == 1 else np.kron(haar(4), np.eye(d//4)); G = rng.random(); s0 = ent(rho); rho, p = step(rho, n, V, G)
        w3 = max(w3, s0 - ent(rho) - (h(p) - h((1-G)*p))); cnt += 1
ok &= w3 <= 1e-9; print(f"3. hole of {n} qubits with a barrier, {cnt} steps: largest value of S(R) - S(R') - [h(p) - h((1-Gamma)p)] = {w3:.1e}")
# the reflected waves are put away: product of independent waves, each with p quanta; in step j the qubit j meets the barrier and is never used again
p, G = .2, .35; rho = np.array([[1.]])
for j in range(5): rho = np.kron(rho, np.diag([1-p, p]))
rho = rho.astype(complex); e = []
for j in range(5):
    P = np.arange(32).reshape((2,)*5); P = np.moveaxis(P, j, 0).ravel(); V = np.eye(32)[P].astype(complex); s0 = ent(rho); r, q = step(V@rho@V.T, 5, np.eye(32, dtype=complex), G); rho = V.T@r@V; e.append(s0 - ent(rho) - (h(p)-h((1-G)*p)))
ok &= max(map(abs, e)) < 1e-9; print(f"   reflected waves that are never used again: the same difference is {max(map(abs, e)):.1e} in every step (equality)")
from scipy.special import gammaln
def spec(K, n): N = np.arange(0, int(K*n + 40*np.sqrt(K*n*(n+1)) + 60)); return N*np.log(n/(1+n)) - K*np.log(1+n), gammaln(N+K) - gammaln(N+1) - gammaln(K)
def groups(K, n, G):
    m = (1-G)*n; K2 = int((K*g(m) - 4*np.sqrt(n*(1+n))*np.log(1+1/n)*np.sqrt(K))/g(n)); a, ma = spec(K, m); b, mb = spec(K2, n); ca = np.cumsum(np.exp(a+ma)); cb = np.cumsum(np.exp(b+mb)); ca /= ca[-1]; cb /= cb[-1]
    cut = np.unique(np.concatenate([ca, cb])); w = np.diff(np.concatenate([[0], cut])); mid = cut - w/2; size = b[np.minimum(np.searchsorted(cb, mid), len(b)-1)] - a[np.minimum(np.searchsorted(ca, mid), len(a)-1)]      # ln(number of members)
    bad = w[size < 0].sum(); keep = (size >= 0) & (w > 0); w = w[keep]/w[keep].sum(); size = size[keep]; o = np.argsort(-size); size = size[o]; w = w[o]; lq = np.logaddexp.accumulate(np.log(w) - size)       # rest: mixture of uniform distributions on 1..members
    cnt = size + np.log1p(-np.exp(np.minimum(np.concatenate([size[1:], [-np.inf]]) - size, -1e-12))); return K2, float(bad), float(K2*g(n) - (np.exp(cnt+lq)*lq).sum() - K*g(m))
gr = [(n, G, K) + groups(K, n, G) for n, G in ((.05, .5), (.5, .5), (2., .3)) for K in (10**4, 10**5, 10**6)]; ok &= max(r[4] for r in gr) < 1e-12 and max(r[5] for r in gr) < 6
print("4. reflected packets turned into new ones: mutual information of the new packets and the rest " + "; ".join(f"{r[5]:.2f} (n = {r[0]}, Gamma = {r[1]}, {r[2]} -> {r[3]} packets)" for r in gr))
def field(s, kinds, grid=""):                                               # fall of S_BH, deviation, number of quanta, entropy of the radiation, largest fall of the entropy of the hole
    d = np.load(os.path.join(DATA, f"greybody_s{s}{grid}.npz")); w, G = d["w"], np.clip(d["G"], 0, 1); W = d["wt"]*(2*d["ls"]+1)[:, None]*kinds/(2*np.pi); f = s == .5
    n = 1/(np.exp(w/TH)+1) if f else 1/np.expm1(w/TH); m = np.maximum((1-G)*n, 1e-300); H = (lambda p: -np.where(p > 1e-300, p*np.log(np.maximum(p, 1e-300)), 0) - (1-p)*np.log1p(-p)) if f else g
    dev = m*np.log(m/n) + (1-m)*np.log((1-m)/(1-n)) if f else D((1-G)*n, n); return np.array([(W*G*n*w/TH).sum(), (W*dev).sum(), (W*G*n).sum(), (W*H(G*n)).sum(), (W*(H(n)-H((1-G)*n))).sum()])
fields = {}; w6 = 0.
for s, kinds, name in ((0, 1, "scalar"), (.5, 2, "neutrino"), (1, 2, "photons"), (2, 2, "gravitons")):
    q = field(s, kinds); q2 = field(s, kinds, "_check"); w6 = max(w6, abs(q[1]/q[0]-q2[1]/q2[0])); ok &= abs(q[4]-q[0]-q[1]) < 1e-10*q[4]; fields[name] = dict(kappa=q[1]/q[0], per_quantum=q[1]/q[2], quantum=q[0]/q[2], beta=q[3]/q[0])
ok &= abs(fields["photons"]["kappa"]-one[1][0]) < 1e-12 and w6 < 1e-6; km = max(v["kappa"] for v in fields.values()); bm = max(v["beta"] for v in fields.values()); mix = dict(kappa=km, deviation=km/(1+km)*bm/(1+bm), fraction=km/(1+km))
print("5. other massless fields, kappa (deviation and fall of S_BH per quantum): " + "; ".join(f"{k} {v['kappa']:.4f} ({v['per_quantum']:.4f}, {v['quantum']:.3f})" for k, v in fields.items()) + f";  every mixture: kappa <= {km:.4f}, deviation <= {mix['deviation']:.4f} S0 = {100*mix['fraction']:.1f} % of the maximum;  second grid of greybody factors: kappa equal to {w6:.0e}")
J = np.arange(700); w7 = w8 = 0.
for t in range(200):
    n, a = 10**rng.uniform(-2, .3, 2); lb = J*np.log(n/(1+n)) - np.log1p(n); lc = np.array([(lambda y: y.max() + np.log(np.exp(y-y.max()).sum()))(lb[:j+1] + gammaln(j+1) - gammaln(J[:j+1]+1) - gammaln(j-J[:j+1]+1) + (j-J[:j+1])*np.log(a/(1+a)) - (J[:j+1]+1)*np.log1p(a)) for j in J])
    m = n + a*(1+n); P = np.exp(lc); w7 = max(w7, float(np.max(abs(P - np.exp(J*np.log(m/(1+m)) - np.log1p(m)))))); w8 = max(w8, abs(float(g(n)) + (P*lc).sum() + a*(1+n)*np.log1p(1/n) - (P*(lc-lb)).sum())); ok &= np.isfinite(w7+w8) and (P*(lc-lb)).sum() > 0
ok &= w7 < 1e-12 and w8 < 1e-9; print(f"6. amplified waves: c is thermal with n + a(1+n) quanta to {w7:.0e}; S(b) - S(c) + growth of S_BH = relative entropy of c to b to {w8:.0e} (200 cases)")
json.dump(dict(amplified=w8, second_grid=w6, fields=fields, mixture=mix, groups=[dict(n=r[0], G=r[1], K=r[2], K2=r[3], bad=r[4], mutual=r[5]) for r in gr], supply=supply, accuracy=[dict(eta=e, kappa=v) for e, v in acc.items()], rows=rows, beta=beta, page=page, photons=one[1][0], gravitons=one[2][0], share=share, equilibrium=eqdev, per_quantum=per, quantum=quantum, simple=o[6]/o[5], number=o[5]/o[0], history=[dict(eps=e, deviation=v) for e, v in hist.items()], grown=kap[0.]-kap[1.05], one_mode=w1, two_modes=w2, hole=w3, steps=cnt), open(os.path.join(DATA, "barrier_bound.json"), "w"), indent=1)
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
