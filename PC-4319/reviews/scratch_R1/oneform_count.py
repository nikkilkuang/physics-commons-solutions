"""Referee R1: Lemma 4.5.  Count static regular 1-forms xi on Schwarzschild with div(L_xi g)=0 and |xi| <= C r^beta, beta in (0,1),
per harmonic.  xi = a Y dr + b dY + p r^2 *dY.  Also counts those with |xi| = O(r) (should add the rotations) as a control."""
import sympy as sp, sys
sys.path.insert(0, 'reviews/scratch_R1')
from lin_ein import *
import kernel_count as kc
import mpmath as mp
mp.mp.dps = 30
f = 1-2/r
geo = Geometry(sp.diag(f, 1/f, r**2, r**2*sp.sin(th)**2))
Lam = sp.Symbol('L')
Y = sp.Function('Y')(th); a, b, p = [sp.Function(n)(r) for n in 'abp']
Yp = Y.diff(th)
w = geo.div2(geo.lie([0, a*Y, b*Yp, p*r**2*sp.sin(th)*Yp]))
Y2 = -sp.cos(th)/sp.sin(th)*Yp - Lam*Y; Y3 = Y2.diff(th).subs(Y.diff(th, 2), Y2)
def red(e):
    e = sp.expand_trig(e)
    y0, y1 = sp.symbols('y0 y1')
    e = e.subs(Y.diff(th, 3), Y3).subs(Y.diff(th, 2), Y2).subs(Yp, y1).subs(Y, y0)
    out = []
    for t in (sp.Rational(1, 2), sp.Rational(3, 7)):
        s0, c0 = 2*t/(1+t*t), (1-t*t)/(1+t*t)
        out.append(e.subs(sp.tan(th), s0/c0).subs(sp.sin(th), s0).subs(sp.cos(th), c0).subs(y0, sp.Rational(5, 3)).subs(y1, sp.Rational(-7, 11)))
    return out, [2*t/(1+t*t) for t in (sp.Rational(1, 2), sp.Rational(3, 7))]
E = []
for i, norm in ((1, lambda s0: sp.Rational(5, 3)), (2, lambda s0: sp.Rational(-7, 11)), (3, lambda s0: s0*sp.Rational(-7, 11))):
    (e1, e2), (s1, s2) = red(w[i])
    q1, q2 = sp.expand(sp.cancel(sp.expand(e1/norm(s1)))), sp.expand(sp.cancel(sp.expand(e2/norm(s2))))
    d_ = sp.simplify(sp.expand(q1-q2))
    if d_ != 0: print('mismatch', i, d_, e1.free_symbols, w[i].atoms(sp.Function)); raise SystemExit
    E.append(q1)
fun = [a, b, p]
def mats(l, idx):
    C = []
    for q in range(3):
        M = sp.zeros(3, 3)
        for i in range(3):
            for j in range(3):
                e = sp.expand(E[i])
                d = [sp.Symbol('d%d%d' % (jj, qq)) for jj in range(3) for qq in range(3)]
                ee = e
                for jj in range(3):
                    for qq in (2, 1): ee = ee.subs(fun[jj].diff(r, qq), d[3*jj+qq])
                    ee = ee.subs(fun[jj], d[3*jj])
                M[i, j] = sp.factor(sp.diff(ee, d[3*j+q]).subs(Lam, l*(l+1)))
        C.append(M.extract(idx, idx).subs(r, kc.r))
    return C
for l in range(0, 5):
    for par, idx in (('even', [0] if l == 0 else [0, 1]), ('odd', [2])):
        if l == 0 and par == 'odd': continue
        C = mats(l, idx); n = len(idx)
        for tag, lead in (('|xi|=O(r^0) [<=> beta<1]', {0: 0, 1: -1, 2: 1}), ('|xi|=O(r^1)', {0: -1, 1: -2, 2: 0})):
            ld = [lead[i] for i in idx]
            P = kc.polyrows(C); KH, KI, J = 90, 46, 2
            H = kc.independent(kc.horizon_series(P, KH)[0], list(range((KH-8)*n)))
            I = kc.independent(kc.infinity_series(C, KI, J, ld)[0], list(range((KI-8)*(J+1)*n)))
            for v in range(H.shape[0]):
                for c in range((KH-8)*n, KH*n): H[v, c] = 0
            for v in range(I.shape[0]):
                for c in range((KI-8)*n*(J+1), KI*n*(J+1)): I[v, c] = 0
            hv = kc.eval_h(H, n, KH-8, mp.mpf('3.1')); iv = kc.eval_inf(I, n, KI-8, J, ld, mp.mpf('3.1'))
            # dimension of the intersection = dim H + dim I - rank
            QH = mp.qr(mp.matrix(hv).T, mode='skinny')[0]; QD = mp.qr(mp.matrix(iv).T, mode='skinny')[0]
            M = mp.matrix(2*n, QH.cols+QD.cols)
            for i in range(2*n):
                for j in range(QH.cols): M[i, j] = QH[i, j]
                for j in range(QD.cols): M[i, QH.cols+j] = QD[i, j]
            s = mp.svd_r(M, compute_uv=False); s = [s[i] for i in range(len(s))]
            rank = sum(1 for z in s if z > 1e-10)
            print(f'l={l} {par:4s} {tag:26s}: smooth at horizon {H.shape[0]}, admissible at infinity {I.shape[0]} of {2*n}; kernel dim = {H.shape[0]+I.shape[0]-rank}; sing. values {[mp.nstr(z,3) for z in sorted(s)]}', flush=True)
