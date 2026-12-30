"""Referee R1: count decaying regular kernel elements of the gauge-fixed operator L_S on Schwarzschild (M=1), per harmonic Y.
Unknowns: coefficient functions of (4.3): w=(A,B,I,J,G | P,Q).
 (i)  all power series solutions at r=2 (exact rational linear algebra) = all smooth solutions near the horizon;
 (ii) all solutions sum x^k (log x)^j at r=infinity (x=1/r) with |k|_g -> 0, i.e. A,B,J,G,Q = O(1/r), I,P=O(1);
 (iii) both evaluated (value+derivative) at a common radius, dimension of the intersection by SVD.
Usage: kernel_count.py l parity [operator]     operator in {L, DEin}
"""
import sympy as sp, pickle, sys, time
import mpmath as mp
from sympy.polys.matrices import DomainMatrix
from sympy import QQ
D = pickle.load(open('reviews/scratch_R1/radial_op.pkl', 'rb'))
r = sp.Symbol('r', positive=True)
f = 1-2/r
def jets(F): return [sp.simplify(F.diff(r, q)) if q else F for q in range(4)]
sub = dict(zip(D['syms'], jets(sp.sqrt(f))+jets(1/sp.sqrt(f))+jets(r)))
def system(which, l, idx):
    """[C0,C1,C2]: coefficient of w, w', w'' (rational functions of r), rows cleared of sqrt"""
    M = [m.subs(D['ell'], l*(l+1)).subs(sub) for m in D[which]]
    if l == 1:      # Hess Y = -Y Om : the Y Om component of the output is b4 - b5
        E = sp.eye(7); E[3, 4] = -1
        M = [E*m for m in M]
    q = sp.sqrt(f)/r
    T = sp.diag(2, 1, q, 1, 1, q, 1); Ti = sp.diag(1, 1, 1/q, 1, 1, 1/q, 1)
    T1, T2 = T.diff(r), T.diff(r, 2)
    C = [Ti*(M[0]*T + M[1]*T1 + M[2]*T2), Ti*(M[1]*T + 2*M[2]*T1), Ti*M[2]*T]
    return [c.extract(idx, idx).applyfunc(lambda e: sp.factor(sp.simplify(e))) for c in C]
def polyrows(C):
    n = C[0].shape[0]; rows = []
    for i in range(n):
        den = sp.Integer(1)
        for c in C:
            for j in range(n): den = sp.lcm(den, sp.denom(sp.together(c[i, j])))
        rows.append(den)
    return [sp.Matrix(n, n, lambda i, j: sp.expand(sp.cancel(c[i, j]*rows[i]))) for c in C]
def nullspace(rows, ncol):
    rows = [v for v in rows if any(z != 0 for z in v.values())]
    dm = DomainMatrix([[QQ(sp.Rational(v.get(c, 0)).p, sp.Rational(v.get(c, 0)).q) for c in range(ncol)] for v in rows], (len(rows), ncol), QQ)
    return dm.to_sparse().nullspace().to_Matrix()
def independent(ns, keepcols):
    sub_ = ns[:, keepcols]
    piv = sub_.T.rref()[1]
    return ns.extract(list(piv), list(range(ns.shape[1])))
def horizon_series(P, K):
    n = P[0].shape[0]; y = sp.Symbol('y'); eqs = {}; maxp = [None]*n
    for q in range(3):
        for i in range(n):
            for j in range(n):
                e_ = P[q][i, j]
                if e_ == 0: continue
                for (e,), co in sp.Poly(e_.subs(r, y+2), y).terms():
                    pm = K-q+e; maxp[i] = pm if maxp[i] is None else min(maxp[i], pm)
                    for k in range(q, K):
                        fac = sp.ff(k, q)
                        d = eqs.setdefault((i, k-q+e), {}); d[k*n+j] = d.get(k*n+j, 0) + co*fac
    rows = [v for (i, p), v in sorted(eqs.items(), key=lambda t: t[0][1]) if p < maxp[i]]
    return nullspace(rows, K*n), n
def infinity_series(C, K, J, lead):
    """w_j = x^{lead_j} sum_{k<K} sum_{m<=J} c x^k log(x)^m ;  x=1/r"""
    n = C[0].shape[0]; x = sp.Symbol('x', positive=True)
    # d/dr = -x^2 d/dx ; d2/dr2 = x^4 d2 + 2 x^3 d
    S = [c.subs(r, 1/x) for c in C]
    R = [S[0], (-x**2*S[1] + 2*x**3*S[2]), x**4*S[2]]       # coefficients of w, w_x, w_xx
    # insert leading powers w = x^lead v : theta = x d/dx ;  w_x = x^{lead-1}(theta+lead) v ; w_xx = x^{lead-2}(theta+lead)(theta+lead-1) v
    n_ = n
    ent = []
    for i in range(n):
        for j in range(n):
            for q in range(3):
                if R[q][i, j] == 0: continue
                ent.append((i, j, q, sp.together(R[q][i, j]*x**(lead[j]-q))))
    dens = []
    for i in range(n):
        den = sp.Integer(1)
        for (i2, j, q, e) in ent:
            if i2 == i: den = sp.lcm(den, sp.denom(e))
        dens.append(den)
    eqs = {}; maxp = [None]*n; col = lambda k, m, j: (k*(J+1)+m)*n+j
    for (i, j, q, e) in ent:
        po = sp.Poly(sp.expand(sp.cancel(e*dens[i])), x)
        for (ee,), co in po.terms():
            pm = K+ee; maxp[i] = pm if maxp[i] is None else min(maxp[i], pm)
            for k in range(K):
                a = k+lead[j]
                for m in range(J+1):
                    # (theta+lead)_q acting on x^k log^m
                    if q == 0: act = {m: 1}
                    elif q == 1: act = {m: a, m-1: m}
                    else: act = {m: a*(a-1), m-1: m*(2*a-1), m-2: m*(m-1)}
                    for mm, v in act.items():
                        if mm < 0 or v == 0: continue
                        d = eqs.setdefault((i, k+ee, mm), {}); d[col(k, m, j)] = d.get(col(k, m, j), 0) + co*v
    rows = [v for (i, p, m), v in sorted(eqs.items(), key=lambda t: t[0][1]) if p < maxp[i]]
    return nullspace(rows, K*(J+1)*n), n
def sectors(l, par):
    return {'even': {0: [0, 1, 3], 1: [0, 1, 2, 3]}.get(l, [0, 1, 2, 3, 4]), 'odd': {1: [5]}.get(l, [5, 6])}[par]
def eval_h(ns, n, K, R):
    out = []
    for v in range(ns.shape[0]):
        w = [mp.mpf(0)]*(2*n)
        for k in range(K):
            for j in range(n):
                c = ns[v, k*n+j]
                if c != 0:
                    c = mp.mpf(c.p)/c.q; h = mp.mpf(R)-2
                    w[j] += c*h**k
                    if k: w[n+j] += c*k*h**(k-1)
        out.append(w)
    return out
def eval_inf(ns, n, K, J, lead, R):
    out = []; X = 1/mp.mpf(R); lg = mp.log(X)
    for v in range(ns.shape[0]):
        w = [mp.mpf(0)]*(2*n)
        for k in range(K):
            for m in range(J+1):
                for j in range(n):
                    c = ns[v, (k*(J+1)+m)*n+j]
                    if c != 0:
                        c = mp.mpf(c.p)/c.q; a = k+lead[j]
                        w[j] += c*X**a*lg**m
                        dx = a*X**(a-1)*lg**m + (m*X**(a-1)*lg**(m-1) if m else 0)
                        w[n+j] += c*dx*(-X**2)
        out.append(w)
    return out
def intersect(Hv, Dv):
    """singular values of [H_orth | D_orth]; number of zero singular values = dim of the intersection"""
    H = mp.matrix(Hv).T; Dm = mp.matrix(Dv).T
    QH = mp.qr(H, mode='skinny')[0]; QD = mp.qr(Dm, mode='skinny')[0]
    n = QH.rows; M = mp.matrix(n, QH.cols+QD.cols)
    for i in range(n):
        for j in range(QH.cols): M[i, j] = QH[i, j]
        for j in range(QD.cols): M[i, QH.cols+j] = QD[i, j]
    s = mp.svd_r(M, compute_uv=False)
    return sorted([s[i] for i in range(len(s))])
if __name__ == '__main__':
    mp.mp.dps = 30
    t0 = time.time()
    l = int(sys.argv[1]); par = sys.argv[2]; op = sys.argv[3] if len(sys.argv) > 3 else 'L'
    KH = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    KI = int(sys.argv[5]) if len(sys.argv) > 5 else 40
    J = 2
    idx = sectors(l, par); n = len(idx)
    lead = [{0: 1, 1: 1, 2: 0, 3: 1, 4: 1, 5: 0, 6: 1}[i] for i in idx]
    C = system(op, l, idx); P = polyrows(C)
    ns, _ = horizon_series(P, KH)
    H = independent(ns, list(range((KH-8)*n)))
    nsi, _ = infinity_series(C, KI, J, lead)
    I = independent(nsi, list(range((KI-8)*(J+1)*n)))
    logs = [m for m in range(J+1) if any(I[v, (k*(J+1)+m)*n+j] != 0 for v in range(I.shape[0]) for k in range(KI-8) for j in range(n))]
    # truncation: keep only the reliable coefficients
    for M_, w_, K_ in ((H, n, KH), (I, (J+1)*n, KI)):
        for v in range(M_.shape[0]):
            for c in range((K_-8)*w_, K_*w_): M_[v, c] = 0
    Rm = mp.mpf('3.3')
    s = intersect(eval_h(H, n, KH-8, Rm), eval_inf(I, n, KI-8, J, lead, Rm)) if op == 'L' else []
    Rm2 = mp.mpf('3.1')
    s2 = intersect(eval_h(H, n, KH-8, Rm2), eval_inf(I, n, KI-8, J, lead, Rm2)) if op == 'L' else []
    print(f'l={l} {par:4s} op={op}: unknowns {n}, order {2*n}, smooth at r=2: {H.shape[0]}, decaying at infinity: {I.shape[0]} (log powers present {logs});'
          f'\n    smallest singular values at r=3.3: {[mp.nstr(z, 3) for z in s[:4]]}   at r=3.1: {[mp.nstr(z, 3) for z in s2[:4]]}   time {time.time()-t0:.1f}', flush=True)
