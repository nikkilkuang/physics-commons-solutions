"""Referee's own proof of the junction statement (Proposition 4.6): the zero of H at omega_0 = double(0.885), with 150 modes and 260-bit arithmetic.
Own code; only python-flint's ball arithmetic is used.  Norm (4.3).  Radius polynomial at ONE frequency: Y0 + Z0 r + M r^2 max(1/2, ...) < r with own bounds.
Prints enclosures of tau, s, a_*, theta_0, X(-1)+a_*, and shows that the ball lies in the authors' ball of cell 0 (same zero)."""
import json, sys, numpy as np
from flint import arb, acb, acb_mat, ctx
ctx.prec = 260
n, N = 150, 160; J = N+n; om = arb(0.885); I = acb(0, 1)
d = json.load(open('scratch/review_v1/B/solution/data/centers.json')); c = d['nodes'][0]; assert float.fromhex(c['omega']) == 0.885
f = float.fromhex; tau0, s0, z0 = arb(f(c['tau'])), arb(f(c['s'])), {k: acb(f(a), f(b)) for k, (a, b) in enumerate(c['z'], 1)}
E = {k: (-I*k*om).exp() for k in range(-J-n, J+n+1)}
def sym(z): return {**z, **{-k: v.conjugate() for k, v in z.items()}}
def H(tau, s, z):
    p = {k: E[k]*v for k, v in z.items()}; top = max(z); Zo = {k: v for k, v in z.items() if k % 2}; Ze = {k: v for k, v in z.items() if k % 2 == 0}; h = {}
    for k in range(1, 2*top+1):                                   # h_{-k} = conj h_k for symmetric points
        t = acb(0)
        if k in z: t += (I*k*tau+E[k])*z[k]
        if k % 2 == 0:
            t += sum((p[j]*Zo[k-j] for j in Zo if k-j in Zo), acb(0)); t += s*sum((p[j]*Ze[k-j] for j in Ze if k-j in Ze), acb(0))
        else: t += s*sum((p[j]*z[k-j] for j in z if k-j in z), acb(0))        # one index is odd, the other one even
        h[k] = t
    return h
def column(tau, s, z, c):
    if c == 'tau': return {k: I*k*v for k, v in z.items()}
    if c == 's': return {k: sum((E[j]*z[j]*z[k-j] for j in z if k-j in z and (j*(k-j)) % 2 == 0), acb(0)) for k in range(-2*n, 2*n+1) if k}
    D = {c+l: (1 if (c*l) % 2 else s)*(E[c]+E[l])*v for l, v in z.items() if c+l}; D[c] = I*c*tau+E[c]; return D
rows = ['tau', 's']+[j for j in range(-N, N+1) if abs(j) >= 2]; ks = [k for k in range(-N, N+1) if k]; w = lambda c: 16 if c == 'tau' else 8 if c == 's' else abs(c)
def approx_inverse(tau, s, z):
    M = np.zeros((2*N, 2*N), complex)
    for q, c in enumerate(rows):
        for k, v in column(tau, s, z, c).items():
            if abs(k) <= N: M[ks.index(k) if False else (k+N if k < 0 else k+N-1), q] = complex(float(v.real.mid()), float(v.imag.mid()))
    return np.linalg.inv(M)
z = sym({k: z0.get(k, acb(0)) for k in range(1, n+1)}); tau, s = tau0, s0
A = approx_inverse(tau, s, z); taum = arb(float(tau.mid())); A_ = acb_mat(2*N, 2*N, [acb(v.real, v.imag) for v in A.ravel()])
def times_A(vs):
    low = A_*acb_mat(2*N, len(vs), [v.get(k, acb(0)) for k in ks for v in vs]); out = []
    for q, v in enumerate(vs):
        o = {r: low[i, q] for i, r in enumerate(rows)}; o.update({k: x/(I*k*taum) for k, x in v.items() if abs(k) > N}); out.append(o)
    return out
mid = lambda v: acb(v.real.mid(), v.imag.mid())
for it in range(120):                                            # x <- x - A H(x), midpoints only
    h = H(tau, s, z); h = {**h, **{-k: v.conjugate() for k, v in h.items()}}; st = times_A([h])[0]; size = float(sum((w(c)*abs(v) for c, v in st.items()), arb(0)).mid())
    tau = (tau-st['tau'].real).mid(); s = (s-st['s'].real).mid(); z = sym({k: (mid(z[k]-(st[k]+st[-k].conjugate())/2) if k > 1 else acb(1)) for k in range(1, n+1)})
    if size < 1e-27: break
print('iterations', it, 'last step', '%.1e' % size)
h = H(tau, s, z); h = {**h, **{-k: v.conjugate() for k, v in h.items()}}; Y0 = sum((w(c)*abs(v) for c, v in times_A([h])[0].items()), arb(0)); Y0 = arb(Y0.upper())
taum_ = taum; zeta = sum((abs(v) for v in z.values()), arb(0))
cols = ['tau', 's']+[j for j in range(-J, J+1) if abs(j) >= 2]; Z0 = arb(0)
for a in range(0, len(cols), 80):
    cc = cols[a:a+80]
    for c, u in zip(cc, times_A([column(tau, s, z, c) for c in cc])):
        u[c] = u.get(c, acb(0))-1; Z0 = arb(arb.max(Z0, sum((w(k)*abs(v) for k, v in u.items()), arb(0))/w(c)).upper())
tail = (abs(tau-taum)+(1+2*zeta)/(J+1))/taum; print('Z0 finite columns %.6f, tail columns %.6f' % (float(Z0), float(tail))); Z0 = arb(arb.max(Z0, tail).upper())
M = arb(0)
for q in range(2*N): M = arb(arb.max(M, sum((w(r)*abs(A_[i, q]) for i, r in enumerate(rows)), arb(0))).upper())
M = arb(arb.max(M, 1/taum).upper())
r = arb((Y0/(1-Z0)*arb('1.01')).upper()); L = arb.max(arb(1)/2, (zeta+r)/8)      # |D_xH(x)-D_xH(xbar)| <= L r on the ball (re-derived by the referee, |s| <= 1)
Z = Z0+M*L*r; ok = Y0+Z*r < r and Z < 1 and abs(s)+r/8 < 1 and tau-r/16 > 0 and s-r/8 > 0
print('contraction criterion:', ok, ' Y0 %.2e  Z0 %.4f  M %.3f  r %.2e' % (float(Y0), float(Z0), float(M), float(r))); assert ok is True
z0s = sym({k: z0.get(k, acb(0)) for k in range(1, n+1)}); dist = 16*abs(tau-tau0)+8*abs(s-s0)+sum((abs(k)*abs(z[k]-z0s[k]) for k in z if abs(k) > 1), arb(0))
cert = json.load(open('scratch/review_v1/B/work/cert.json')); print('distance of my centre from node 0 (norm 4.3): %.3e;  + r < E(cell 0) = %.3e: %s;  < 2.3e-10: %s' % (float(dist), cert[0]['E'], dist+r < arb(cert[0]['E']), dist+r < arb('2.3e-10')))
T, Sb = tau+arb(0, r/16), s+arb(0, r/8); a = om/T; root = Sb.sqrt()
def y(th): return (root*sum((v*(I*k*th).exp() for k, v in z.items() if k % 2), acb(0)).real+Sb*sum((v*(I*k*th).exp() for k, v in z.items() if k % 2 == 0), acb(0)).real)+arb(0, r/2)
def dy(th): return float((root*sum((I*k*v*(I*k*th).exp() for k, v in z.items() if k % 2), acb(0)).real+Sb*sum((I*k*v*(I*k*th).exp() for k, v in z.items() if k % 2 == 0), acb(0)).real).mid())
g = [float(y(arb(2*np.pi*i/400)).mid()) for i in range(401)]; ups = [i for i in range(400) if g[i] < 0 <= g[i+1]]; downs = [i for i in range(400) if g[i] >= 0 > g[i+1]]; print('sign changes on a grid of 400 points: up', len(ups), 'down', len(downs), ' min y = %.6f > -1' % min(g))
th = arb(2*np.pi*ups[0]/400)
for _ in range(60): th = (th-y(th).mid()/dy(th)).mid()
dl = arb(2)**-60; lo, hi = th-dl, th+dl; assert y(lo) < 0 and y(hi) > 0
v = 1+y(lo.union(hi)-om); assert v > 0; X1 = v.log()+a
print('tau =', T.str(25)); print('s   =', Sb.str(25)); print('a_* =', a.str(25), ' > 3:', a > 3); print('theta_0 =', lo.union(hi).str(20)); print('X(-1)+a_* =', X1.str(18), ' < 0.0495:', X1 < arb('0.0495'), ' > 0:', X1 > 0, ' < kappa = 0.06:', X1 < arb('0.06'))
