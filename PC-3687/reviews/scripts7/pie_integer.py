"""Integer t=n: exact speeds.  (a) lattice zeros (s,t)=(k,n): f'=-R_k(n)/R_n(k) (S2), exact rationals; maximum over k>=n^.55 and over all k.
(b) the zero s=0 over t=m in N (Case 3, s_j->0, all C_i->0): exact |f'(m)|=(225 P(m)/16+Q(m)/8)/R_m'(0), tends to 90.8 for even m; nearest branch point,
r and |f'| r^(1/2), from N (definition) for small m and from the exact equation (M16) for large m.     usage: pie_integer.py a | b"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, math
from fractions import Fraction as Fr
def P(x): return (x-Fr(3, 2))**2*(x-Fr(5, 2))**2
def Q(x): return (x+Fr(1, 2))**4
def g_all(t, n):            # [x^j]((1+x)/(1-x))^t, j=0..n, integer t>=0: (j+1) g_{j+1} = 2 t g_j + (j-1) g_{j-1}
    g = [1, 2*t]
    for j in range(1, n): g.append((2*t*g[j]+(j-1)*g[j-1])//(j+1) if isinstance(t, int) else Fr(2*t*g[j]+(j-1)*g[j-1])/(j+1))
    return g
def r_(n, x):               # x(x+1)...(x+n-1)/(n-1)!
    v = Fr(1)
    for i in range(n): v = v*(x+i)/(i if i else 1)
    return v
def Rn(n, t): return P(Fr(n))*P(Fr(t))*n*g_all(t, max(n, 1))[n]+Q(Fr(n))*Q(Fr(t))*(r_(n, Fr(t, 2))+(2*r_(n//2, Fr(t)) if n % 2 == 0 else 0))
if sys.argv[1] == 'a':
    for n in (6, 7, 15, 16, 31, 50, 51, 100, 101, 200, 201, 400, 401):
        v = {k: float(Rn(k, n)/Rn(n, k)) for k in list(range(1, 13))+[k for k in range(13, 3*n, max(1, n//25))]}
        k0 = math.ceil(n**.55); far = {k: x for k, x in v.items() if k >= k0}; kmax = max(v, key=v.get); kf = max(far, key=lambda k: abs(far[k]-1))
        print('n=%d: max |f\'| over s=k: %.3f at k=%d; k=1,2,3,4: %.3f %.3f %.3f %.3f; for k>=n^.55=%.1f: |f\'| in [%.5f,%.5f], farthest from 1 at k=%d' % (n, v[kmax], kmax, v[1], v[2], v[3], v[4], n**.55, min(far.values()), max(far.values()), kf))
else:
    import cmath
    def exact(m):
        dg = Fr(2, m) if m % 2 else Fr(0); d = P(Fr(m))*P(Fr(0))*m*dg+Q(Fr(m))*Q(Fr(0))*(Fr(1, 2)+(2 if m % 2 == 0 else 0)); return float((P(Fr(0))*P(Fr(m))+2*Q(Fr(0))*Q(Fr(m)))/d)
    import pie_scan as S; from pie_limit import dbl
    from flint import ctx
    def report(W, m, lab):
        ctx.prec = 260; s, v = 0j, None
        import flint; H = flint.acb(2.**-60); a, b = flint.acb(0), flint.acb(m); v = -complex((W(a, b+H)-W(a, b-H))/(W(a+H, b)-W(a-H, b)))
        best = None
        for ds in (.02, -.02, .005, -.005, .05, -.05):
            z = dbl(W, complex(ds, 0), complex(m, 0), .01)
            if z and abs(z[0]) < .3 and (best is None or abs(z[1]-m) < abs(best[1]-m)): best = z
        if best: rr = abs(best[1]-m); print('%s m=%g: f\'(m)=%.4f (exact %.4f); nearest branch point s*=%.3e%+.1ei, t*-m=%.3e%+.1ei; |f\'| r^(1/2)=%.4f, limit at t*: %.4f' % (lab, m, v.real, -exact(int(m)), best[0].real, best[0].imag, best[1].real-m, best[1].imag, abs(v)*rr**.5, best[2]))
        else: print('%s m=%g: f\'(m)=%.4f (exact %.4f), no branch point near s=0 found' % (lab, m, v.real, -exact(int(m))))
    for m in (6, 7, 8, 16, 17, 50, 51): report(S.N, m, 'N  ')
    sys.argv = ['x', '1e4', '1', '1']
    import pie_step1 as P1
    for m in (50, 1e3, 1e4, 1e4+1, 1e6, 1e8): report(P1.W, m, 'M16')
