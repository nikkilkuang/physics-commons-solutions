"""(c) elementwise: do the balls of the program for h''(t), D'(t) on [0,1] contain the values at sample points (explicit formulas, 200 bits)?   (e) semantics of python-flint"""
import sys, random
sys.path.insert(0, 'scratch/review_v1/B/work/mut'); import instrumented as P
from flint import arb, acb, acb_series, ctx
nodes, Ns = P.load('scratch/review_v1/B/solution/data/centers.json'); I = acb(0, 1); Z_ = acb(0); random.seed(5)
for i in (0, 86, 200, 346, 347):
    ctx.prec = 80; na, nb = nodes[i], nodes[i+1]; P.cell(na, nb, Ns[i], last=(i == 347), seed=i); L = P.LOCALS; n = L['n']; J = L['J']
    h2 = P.derivative(L['h'](L['unit']), 2); D1 = {c: P.derivative(L['D_all'][c], 1) for c in L['cols']}; hs = L['h'](L['unit']); precs = {v.prec for v in hs.values()}|{v.prec for D in L['D_all'].values() for v in D.values() if isinstance(v, acb_series)}
    ctx.prec = 200; oa, ob = na[0], (arb.pi()/2 if i == 347 else nb[0]); d = ob-oa; g = lambda z, k: z.get(k, Z_); odd = lambda k: k % 2 != 0; miss = tot = 0; K = [k for k in range(-n, n+1) if k]
    dz = {k: g(nb[3], k)-g(na[3], k) for k in K}; dt, ds = nb[1]-na[1], nb[2]-na[2]
    for t in [arb(0), arb(1), arb(1)/2, arb(random.random()), arb(random.random())]:
        s, z, om = na[2]+t*ds, {k: g(na[3], k)+t*dz[k] for k in K}, oa+t*d; e = {j: (-I*j*om).exp() for j in range(-J-n, J+n+1)}
        p0 = {j: e[j]*z[j] for j in K}; p1 = {j: e[j]*(dz[j]-I*j*d*z[j]) for j in K}; p2 = {j: e[j]*(-2*I*j*d*dz[j]-j*j*d*d*z[j]) for j in K}
        cv = lambda a, b, k, oo: sum((a[j]*b[k-j] for j in K if k-j in dz and (odd(j) and odd(k-j)) == oo), Z_)
        for k in range(-2*n, 2*n+1):
            if k == 0: continue
            v = 2*I*k*dt*g(dz, k)+g(p2, k)+cv(p2, z, k, True)+2*cv(p1, dz, k, True)+2*ds*(cv(p1, z, k, False)+cv(p0, dz, k, False))+s*(cv(p2, z, k, False)+2*cv(p1, dz, k, False)); tot += 1; miss += not h2[k].overlaps(v)
        for c in (2, 3, n, n+1, Ns[i], Ns[i]+1, J):
            for l in K:
                if c+l == 0: continue
                f, f1 = e[c]+e[l], -I*d*(c*e[c]+l*e[l]); oo = odd(c) and odd(l); v = (Z_ if oo else ds*f*z[l])+(acb(1) if oo else acb(s))*(f1*z[l]+f*dz[l]); tot += 1; miss += not D1[c][c+l].overlaps(v)
            tot += 1; miss += not D1[c][c].overlaps(I*c*dt-I*c*d*e[c])
    print('(c) cell', i, 'entries tested', tot, 'not contained', miss, ' orders kept in the series:', precs)
ctx.prec = 80
u = arb(arb(1)/2, arb(1)/2); b = arb(0, arb('1e-3').upper()); print('(e) arb(1/2,1/2) contains 0 and 1:', u.contains(0), u.contains(1), '| arb(0,r) contains +-r:', b.contains(arb('1e-3').lower()), b.contains(-arb('1e-3').lower()))
x, y = arb(1, arb(1)/8), arb(1); print('    comparisons are certain ones: [7/8,9/8] < 1:', x < y, ' > 1:', x > y, ' <= 9/8:', x <= arb(9)/8, '; 1 < 1:', y < y, '; nan < 1:', arb('nan') < 1, '; x == x (inexact):', x == x, '; exact ==:', y == arb(1))
print('    max/union/upper:', arb.max(arb(1), x).upper() >= arb(9)/8, arb(1).union(arb(2)).contains(arb(3)/2), x.upper() >= arb(9)/8, '; type of a comparison:', type(x < y).__name__)
s = acb_series([u, 1]); q = (-I*3*s).exp(); print('    series: exp(-3it), t in [0,1]: 2*coefficient[2] contains -9 e^{-3it} at t = 0, .3, 1:', [(2*q[2]).overlaps(-9*(-I*3*arb(t)).exp()) for t in (0, .3, 1)], ' prec', q.prec)
r = P.cell(nodes[0], nodes[0], Ns[0]); print('(f) junction ball: E =', float(r[1]), '< 2.3e-10; result', {k: v for k, v in r[0].items()})
