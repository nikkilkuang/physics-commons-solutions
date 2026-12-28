"""Exact positivity certificates for the seeds on the whole closed orbit rectangle, for all 0 < u, w < 1 (t = w^2, u and w independent):
   H > 0,  p1 = A1 > 0,  p2 = A2 > 0,  p3 = E5 > 0,   where (arb/ringadm.py; k_PS = k)
   G_phiphi = k^2 j A1/(u^2 H R^2 n^2 d^2),  G_psipsi = k^2 (1-x^2) A2/(H R^2 n^2),
   G_phiphi G_psipsi - G_phipsi^2 = 4 k^4 j (1-x^2) (1-ut)(1-u)^2 E5/(u^2 n^2 d^2 H R^4),   R = 1+x+(1-u)j/u.
Method: x = (1-a)/(1+a), j = 1/(1+b), u = 1/(1+c), w = 1/(1+d) with a, b in [0, oo], c, d in (0, oo). After multiplication by positive powers of
1+a, 1+b, 1+c, 1+d all coefficients are nonnegative; on each of the faces a = 0, a = oo, b = 0 (horizon), b = oo and at the corners a positive coefficient
remains, so the functions are strictly positive on the closed rectangle [-1,1] x [0,1]."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'arb'))
import flint, ringadm
T0 = time.time(); POLY = ringadm.load(); ctx = flint.fmpz_mpoly_ctx.get(['a', 'b', 'c', 'd'], 'degrevlex'); a, b, c, d = ctx.gens(); one = ctx.constant(1)
def subst(tab):
    D = {(i, l, k, m): cf for (i, l), L in tab.items() for k, m, cf in L}; dx, dj, du, dw = (max(q[r] for q in D) for r in range(4))
    pw = lambda base, n: [base**i for i in range(n+1)]
    xa, xb, jb, ub, wb = pw(1-a, dx), pw(1+a, dx), pw(1+b, dj), pw(1+c, du), pw(1+d, dw); out = ctx.constant(0); inner = {}
    by = {}
    for (i, l, k, m), cf in D.items(): by.setdefault((i, l), []).append((k, m, cf))
    for (i, l), L in by.items():
        s = ctx.constant(0)
        for k, m, cf in L: s += cf*(ub[du-k]*wb[dw-m])
        out += s*(xa[i]*xb[dx-i])*jb[dj-l]
    return out, dx, dj
for nm in ('H', 'A1', 'A2', 'E5'):
    p, dx, dj = subst(POLY[nm][0]); cf = p.to_dict(); neg = sum(v < 0 for v in cf.values())
    corners = [any(q[0] == i and q[1] == l and v > 0 for q, v in cf.items()) for i in (0, dx) for l in (0, dj)]
    print("%3s: %5d coefficients, minimum %d, negative %d, all four corners positive: %s" % (nm, len(cf), min(cf.values()), neg, all(corners))); assert neg == 0 and all(corners)
print("positivity certificates verified in %.1f s" % (time.time()-T0))
