"""Test 3: formula (5.6) with my matrices against -Box h - 2 Riem h (brute force covariant derivatives)
for random complex polynomial tensor fields and covector fields; |v|_+^2 mu against J_s.
The brute force side uses complex balls and only the 5x5 metric (geom.py)."""
import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from flint import arb, acb, ctx, arb_mat
ctx.dps = 50
import geom, slots
from ops_d import *
from test_ops import bigmetric
random.seed(5)
I = acb(0, 1)

def cj(f):
    return Jet(f.R, [acb(v) for v in f.c])

def poly(R, z1, z2):
    """random polynomial of degree 3 with real coefficients, as jet"""
    Z1 = R.var(0, z1); Z2 = R.var(1, z2)
    s = None
    for i in range(4):
        for j in range(4-i):
            m = R.const(arb(random.uniform(-1, 1)))
            for _ in range(i): m = m*Z1
            for _ in range(j): m = m*Z2
            s = m if s is None else s+m
    return s

def nabla_op(U, ell, g, gi, Gam, Rm, k, rank):
    """W_s h for h = e^{i ell theta} U.  U: nested list of complex jets degree 2"""
    n = 5
    def D(f, c):
        if c < 3:
            return f.trunc(f.R.d-1)*(I*ell*k[c])
        return f.diff(c-3)
    G1 = [[[cj(Gam[p][c][a]) for a in range(n)] for c in range(n)] for p in range(n)]
    if rank == 1:
        T = [[None]*n for _ in range(n)]
        for c in range(n):
            for a in range(n):
                s = D(U[a], c)
                for p in range(n):
                    s = s-G1[p][c][a]*U[p].trunc(1)
                T[c][a] = s
        out = []
        for a in range(n):
            tot = acb(0)
            for c in range(n):
                for d in range(n):
                    gg = gi[d][c].c[0]
                    if gg.is_zero(): continue
                    s = D(T[c][a], d).c[0]
                    for p in range(n):
                        s = s-G1[p][d][c].c[0]*T[p][a].c[0]-G1[p][d][a].c[0]*T[c][p].c[0]
                    tot = tot-s*gg
            out.append(tot)
        return out
    T = [[[None]*n for _ in range(n)] for _ in range(n)]
    for c in range(n):
        for a in range(n):
            for b in range(n):
                s = D(U[a][b], c)
                for p in range(n):
                    s = s-G1[p][c][a]*U[p][b].trunc(1)-G1[p][c][b]*U[a][p].trunc(1)
                T[c][a][b] = s
    hup = [[sum((gi[p][r].c[0]*gi[q][s].c[0]*U[r][s].c[0] for r in range(n) for s in range(n)
                 if not gi[p][r].c[0].is_zero() and not gi[q][s].c[0].is_zero()), acb(0)) for q in range(n)] for p in range(n)]
    out = [[None]*n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            tot = acb(0)
            for c in range(n):
                for d in range(n):
                    gg = gi[d][c].c[0]
                    if gg.is_zero(): continue
                    s = D(T[c][a][b], d).c[0]
                    for p in range(n):
                        s = s-G1[p][d][c].c[0]*T[p][a][b].c[0]-G1[p][d][a].c[0]*T[c][p][b].c[0]-G1[p][d][b].c[0]*T[c][a][p].c[0]
                    tot = tot-s*gg
            for p in range(n):
                for q in range(n):
                    tot = tot-2*Rm[a][p][b][q].c[0]*hup[p][q]
            out[a][b] = tot
    return out

def main():
    Lm, Li = slots.Larb()
    for trial, ell in enumerate((4096, 8192, 3)):
        z1, z2 = arb(random.uniform(-.18, .18)), arb(random.uniform(-.3, .3))
        p = params(t_of_sigma(fmpq(55, 100)), asqrt)
        g = bigmetric(z1, z2, p, 2)
        gi, det = geom.mat_inv_block(g)
        Gam = geom.christoffel(g, gi)
        Rm = geom.lower_first(g, geom.riemann_up(Gam))
        q = Geo(z1, z2, p, 2); q.riemann()
        k = q.k+[arb(0), arb(0)]
        R = Ring(2, 2)
        x, j = xj_jets(z1, z2, 2)
        P = P_raw(x, j, p).c[0]
        # ---- rank 2
        f = [poly(R, z1, z2) for _ in range(15)]
        gf = [sum((f[s]*Lm[r, s] for s in range(15)), f[0]*0) for r in range(15)]
        U = [[None]*5 for _ in range(5)]
        for r, (a, b) in enumerate(SLOTS):
            v = cj(gf[r])*(I if phase(a, b) else acb(1))
            U[a][b] = v; U[b][a] = v
        ref = nabla_op(U, ell, g, gi, Gam, Rm, k, 2)
        # formula
        fv = arb_mat(15, 1, [q_.c[0] for q_ in f])
        def col(fun): return arb_mat(15, 1, [fun(q_) for q_ in f])
        d1 = [col(lambda q_, i=i: q_.diff(i).c[0]) for i in range(2)]
        d2 = [col(lambda q_, i=i: q_.diff(i).diff(i).c[0]) for i in range(2)]
        H = [h.c[0] for h in q.H]
        M = slots.M_on_f(q.X, 0)
        SY = [slots.SY_on_f(q.Y[i], 0) for i in range(2)]
        B = [SY[i]*(2*H[i])+arb_mat(15, 15, [q.V[i].c[0] if r == s else arb(0) for r in range(15) for s in range(15)]) for i in range(2)]
        Z0 = Li*Z0_slots(q)*Lm
        ell_ = arb(ell)
        res = fv*(ell_*P)+M*fv+(Z0*fv)*(1/ell_)
        for i in range(2):
            res = res+d2[i]*(-H[i]/ell_)+(B[i]*d1[i])*(1/ell_)
        res = Lm*(res*ell_)            # W_s
        dv = 0; sz = 0
        for r, (a, b) in enumerate(SLOTS):
            v = acb(res[r, 0])*(I if phase(a, b) else acb(1))
            dv = max(dv, float(abs(v-ref[a][b]).abs_upper())); sz = max(sz, float(abs(ref[a][b]).abs_upper()))
        asym = max(float(abs(ref[a][b]-ref[b][a]).abs_upper()) for a in range(5) for b in range(5))
        # ---- |v|_+^2 mu = f^T J2 f
        Qm, mu = Q_frame(q)
        J2 = Lm.transpose()*slots.Gram(lambda a, b: Qm[a][b])*Lm*mu
        # brute force: n = unit normal from the lapse: n_flat ~ d X^0
        F3 = [[arb(F[b][a]) for a in range(3)] for b in range(3)]
        n0 = [gi[a][0].c[0]/(-(gi[0][0].c[0])).sqrt() for a in range(3)]
        nn = sum((g[a][b].c[0]*n0[a]*n0[b] for a in range(3) for b in range(3)), arb(0))
        nt = [sum((g[a][b].c[0]*n0[b] for b in range(3)), arb(0)) for a in range(3)]    # n_flat
        qq = [[gi[a][b].c[0]+(2*n0[a]*n0[b] if a < 3 and b < 3 else 0) for b in range(5)] for a in range(5)]
        s = acb(0)
        for a in range(5):
            for b in range(5):
                for c in range(5):
                    for d in range(5):
                        if qq[a][c].is_zero() or qq[b][d].is_zero(): continue
                        s = s+qq[a][c]*qq[b][d]*U[a][b].c[0]*U[c][d].c[0].conjugate()
        mu2 = (-det.c[0]*g[3][3].c[0]*g[4][4].c[0]).sqrt()      # sqrt(-det g) of the full 5x5 matrix in the frame
        J = (fv.transpose()*J2*fv)[0, 0]
        # ---- rank 1
        f1 = [poly(R, z1, z2) for _ in range(5)]
        U1 = [cj(f1[a])*(I if a >= 3 else acb(1)) for a in range(5)]
        ref1 = nabla_op(U1, ell, g, gi, Gam, Rm, k, 1)
        fv1 = arb_mat(5, 1, [q_.c[0] for q_ in f1])
        M1 = slots.M_vec(q.X, 0)
        res1 = fv1*(ell_*P)+M1*fv1+Z0_vec(q)*fv1*(1/ell_)
        for i in range(2):
            B1 = slots.SY_vec(q.Y[i], 0)*(2*H[i])+arb_mat(5, 5, [q.V[i].c[0] if r == s else arb(0) for r in range(5) for s in range(5)])
            a1 = arb_mat(5, 1, [q_.diff(i).c[0] for q_ in f1]); a2 = arb_mat(5, 1, [q_.diff(i).diff(i).c[0] for q_ in f1])
            res1 = res1+a2*(-H[i]/ell_)+(B1*a1)*(1/ell_)
        res1 = res1*ell_
        dv1 = max(float(abs(acb(res1[a, 0])*(I if a >= 3 else acb(1))-ref1[a]).abs_upper()) for a in range(5))
        sz1 = max(float(abs(ref1[a]).abs_upper()) for a in range(5))
        print('ell=%d z=(%.3f,%.3f): W_2: |dev|<=%.1e (size %.1e, asym %.1e);  W_1: |dev|<=%.1e (size %.1e);  |v|_+^2 mu: dev %s of %s;  n.n=%s, n_flat(e1),(e2)=%s %s' % (
            ell, float(z1), float(z2), dv, sz, asym, dv1, sz1, abs(s*mu2-J).str(2), J.str(5), nn.str(5), nt[1].str(2), nt[2].str(2)))
        assert dv < 1e-14*max(sz, 1e3) and dv1 < 1e-14*max(sz1, 1e3) and float(abs(s*mu2-J).abs_upper()) < 1e-12*float(J)
def gauge_test():
    """in vacuum W_2(L_xi g) = L_{W_1 xi} g.  This fixes the sign of the curvature term."""
    n = 5
    z1, z2 = arb(0.07), arb(-0.11)
    ell = 7
    p = params(t_of_sigma(fmpq(55, 100)), asqrt)
    g = bigmetric(z1, z2, p, 4)
    gi, det = geom.mat_inv_block(g)
    Gam = geom.christoffel(g, gi)
    Rm = geom.lower_first(g, geom.riemann_up(Gam))
    k = kframe()+[arb(0), arb(0)]
    R = Ring(2, 4)
    xi = [cj(poly(R, z1, z2))*(I if a % 2 else acb(1)) for a in range(n)]
    def D(f, c):
        return f.trunc(f.R.d-1)*(I*ell*k[c]) if c < 3 else f.diff(c-3)
    G = [[[cj(Gam[p_][c][a]) for a in range(n)] for c in range(n)] for p_ in range(n)]
    def lie(v):
        d1 = v[0].R.d-1
        nb = [[D(v[a], c)-sum((G[q][c][a].trunc(d1)*v[q].trunc(d1) for q in range(n)), v[0].trunc(d1)*0) for a in range(n)] for c in range(n)]
        return [[nb[a][b]+nb[b][a] for b in range(n)] for a in range(n)]
    # W_1 xi as jets of degree 2
    d = 3
    T = [[D(xi[a], c)-sum((G[q][c][a].trunc(d)*xi[q].trunc(d) for q in range(n)), xi[0].trunc(d)*0) for a in range(n)] for c in range(n)]
    d = 2
    W1 = []
    for a in range(n):
        tot = xi[0].trunc(d)*0
        for c in range(n):
            for e in range(n):
                if (c < 3) != (e < 3) or (c >= 3 and c != e): continue
                s = D(T[c][a], e)
                for q in range(n):
                    s = s-G[q][e][c].trunc(d)*T[q][a].trunc(d)-G[q][e][a].trunc(d)*T[c][q].trunc(d)
                tot = tot-s*cj(gi[e][c].trunc(d))
        W1.append(tot)
    rhs = lie(W1)                       # degree 1
    h = lie(xi)                         # degree 3
    h2 = [[h[a][b].trunc(2) for b in range(n)] for a in range(n)]
    g2 = [[g[a][b].trunc(2) for b in range(n)] for a in range(n)]
    lhs = nabla_op(h2, ell, g, gi, [[[Gam[p_][c][a].trunc(1) for a in range(n)] for c in range(n)] for p_ in range(n)], Rm, k, 2)
    dv = max(float(abs(lhs[a][b]-rhs[a][b].c[0]).abs_upper()) for a in range(n) for b in range(n))
    sz = max(float(abs(lhs[a][b]).abs_upper()) for a in range(n) for b in range(n))
    print('gauge identity W_2 L_xi g = L_{W_1 xi} g: |dev| <= %.1e, size %.1e' % (dv, sz))
    assert dv < 1e-14*sz

if __name__ == '__main__':
    main()
    gauge_test()
