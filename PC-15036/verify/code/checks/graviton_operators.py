"""Do the worldline operators O_R = int dtau R and O_V = int dtau R_{mn} v^m v^n change the on-shell graviton loop at order tide^2?   (solution.md, Sec. 5: Delta C = 0 for the graviton)
The action S_EH + c O is considered to first order in c.  O is proportional to the Ricci tensor, so S_EH + c O = S_EH[g + c Z(g)] + O(c^2) with Z proportional to delta^d(x); its static
background is therefore the tide plus a contact term proportional to c delta^d(x) z_{mn}, z = a eta (O_R, a = -2/(d-1)) or a eta + v v (O_V, a = 1/(d-1)).  The change of Tr log D at order c tide^2 has two parts:
   I  : second variation of O itself,        II : second variation of S_EH on the contact-shifted background.
Both are computed in temporal gauge from explicit components (engine of independent_words.py): vertices, matrices, average over the tide, one-loop integral in dimensional regularisation
(integrand fitted to powers of 1/(k^2+1)).  I and II are separately different from zero; I+II must vanish.
usage: graviton_operators.py d E|B [gauge] [R|V]     d odd; d=3: 15 s (E), 30 s (B); d=5 E: 7 min per operator
The gauge parameter e of the electric tide does not enter the background without mass, so it changes nothing here; for the magnetic tide the parameter bb (the second one) does.
Any d, exact, and a second gauge for the electric tide: operators_all_d.py"""
import sys, time; from independent_words import *
import independent_words as iw
iw.ctx.prec = 900; iw.H = arb(1)/arb(10)**45
class Contact(Geometry):
    """order n = 1 means linear in c; the contact line is written as a plane wave exp(P.x) integrated over P"""
    def __init__(s, d, tide, par):
        super().__init__(d, tide, par); C = s.u.context(); n0 = C.nvars(); names = [str(g) for g in C.gens()]
        C2 = fmpq_mpoly_ctx.get(names+['P%d' % i for i in range(d)], Ordering.lex); g = C2.gens(); ns = d*(d+1)//2
        s.x, s.kl, s.kr, s.a, s.b, s.e, s.PP = g[:d], g[d:2*d], g[2*d:3*d], g[3*d:3*d+ns], g[3*d+ns:3*d+2*ns], g[3*d+2*ns:n0], g[n0:]; s.u = g[0]**0; s.one = {(0,0,0,0): s.u}
    def dx(s, A, i):
        R = {}
        for (sg, n, m, j), p in A.items():
            if i == 0: q = p*{0: 0, 1: 1, 2: -1, 3: 0}[sg]
            else: q = p.derivative(i-1)-(p*s.kl[i-1] if sg & 1 else 0*p)+(p*s.kr[i-1] if sg & 2 else 0*p)+(p*s.PP[i-1] if n else 0*p)
            if not q.is_zero(): R[(sg, n, m, j)] = q
        return R
    def metric(s, z):
        d = s.d; D = d+1; U, om, h = s.fields(); pick = lambda A: {k: p for k, p in A.items() if k[1] == 0}; U = pick(U); om = [pick(w) for w in om]; h = [[pick(q) for q in r] for r in h]
        W = s.expo(U, fmpq(-2, d-2)); N2 = s.expo(U, 2); chi = [[None]*d for _ in range(d)]; g = [[None]*D for _ in range(D)]
        for a, (i, j) in enumerate(s.pairs): chi[i][j] = chi[j][i] = {(1,0,0,0): s.a[a], (2,0,0,0): s.b[a]}
        g[0][0] = scal(N2, -1); No = [mul(N2, w) for w in om]
        for i in range(d):
            g[0][i+1] = g[i+1][0] = scal(No[i], -1)
            for j in range(i, d): g[i+1][j+1] = g[j+1][i+1] = add(mul(W, total([h[i][j], s.one if i == j else {}, chi[i][j]])), mul(No[i], om[j]), -1)
        if z is not None:
            for m in range(D): g[m][m] = add(g[m][m], {(0,1,0,0): s.u*z[m]})
        return g
    def curvature(s, g):
        d = s.d; D = d+1; R = range(D); eta = [-1]+[1]*d; mm = lambda A, B: [[total([mul(A[i][k], B[k][j]) for k in R]) for j in R] for i in R]; one = lambda i, j, c=1: scal(s.one, c) if i == j else {}
        X = [[one(i, j, eta[i]) for j in R] for i in R]
        for _ in range(3): T = mm(g, X); X = mm(X, [[add(one(i, j, 2), T[i][j], -1) for j in R] for i in R])
        P = [[scal(add(g[i][j], one(i, j, eta[i]), -1), eta[i]) for j in R] for i in R]; Q = P; L = {}
        for k in range(1, 7): L = add(L, total([Q[i][i] for i in R]), fmpq((-1)**(k+1), 2*k)); Q = mm(Q, P)
        sg = s.expo(L, 1); dg = [[[s.dx(g[m][n], l) for l in R] for n in R] for m in R]; Gam = [[[None]*D for _ in R] for _ in R]
        for m in R:
            for n in range(m, D):
                low = [scal(add(add(dg[b][n][m], dg[b][m][n]), dg[m][n][b], -1), fmpq(1, 2)) for b in R]
                for a in R: Gam[a][m][n] = Gam[a][n][m] = total([mul(X[a][b], low[b]) for b in R])
        return X, sg, Gam, [total([Gam[b][a][b] for b in R]) for a in R]
    def eh(s, z):                                       # part II: ΓΓ Lagrangian on the shifted background, linear in c ; also the c^0 vertices (tide only)
        X, sg, Gam, tr = s.curvature(s.metric(z)); R = range(s.d+1); tot = {}
        for m in R:
            for n in range(m, s.d+1):
                q = total([mul(Gam[a][m][b], Gam[b][n][a]) for a in R for b in R]+[scal(mul(Gam[a][m][n], tr[a]), -1) for a in R]); tot = add(tot, mul(mul(sg, X[m][n]), q, 3), -2*(1 if m == n else 2))
        return {k[1:]: p for k, p in tot.items() if k[1] <= 1}
    def op(s, which):                                   # part I: second variation of sqrt(-g_00) R or R_00/sqrt(-g_00) at x = 0
        g = s.metric(None); X, sg, Gam, tr = s.curvature(g); R = range(s.d+1); U = {k: p for k, p in s.fields()[0].items() if k[1] == 0}
        def Ric(m, n): return total([s.dx(Gam[a][m][n], a) for a in R]+[scal(s.dx(tr[m], n), -1)]+[mul(tr[b], Gam[b][m][n]) for b in R]+[scal(mul(Gam[a][n][b], Gam[b][m][a]), -1) for a in R for b in R])
        T = mul(s.expo(U, 1), total([mul(X[m][n], Ric(m, n)) for m in R for n in R])) if which == 'R' else mul(s.expo(U, -1), Ric(0, 0)); nx = s.d; out = {}
        for (sgm, n, m, j), p in T.items():
            if sgm == 3: q = p.subs({'x%d' % i: 0 for i in range(nx)}); out[(1, m, 0)] = out.get((1, m, 0), 0*p)+q*(-2)
        return out
    def finish(s, v):                                   # x^a P^b -> (-d/dP)^a P^b at P = kappa_left-kappa_right
        d = s.d; out = {}
        for (n, m, j), p in v.items():
            if n == 0: out[(n, m, j)] = p; continue
            q = 0*p; P0 = [a-b for a, b in zip(s.kl, s.kr)]; nx = p.context().nvars()
            groups = {}
            for mo, c in p.to_dict().items(): groups.setdefault((mo[:d], mo[nx-d:]), {})[(0,)*d+mo[d:nx-d]+(0,)*d] = c
            for (a, b), rest in groups.items():
                if any(ai > bi for ai, bi in zip(a, b)): continue
                f = p.context().from_dict(rest)*math.prod((-1)**ai*math.perm(bi, ai) for ai, bi in zip(a, b))
                for i in range(d): f = f*P0[i]**(b[i]-a[i])
                q = q+f
            out[(n, m, j)] = q
        return out
class Loop(Check):
    def __init__(s, G, v):
        d = s.d = G.d; ns = s.ns = len(G.pairs); s.nE = len(G.T); s.M = [1/(n*s.nE) for n in G.N]; s.T = {}
        class One:
            def val(q, *a): return arb(1)
        s.F = One(); nv = None
        for (n, m, j), p in v.items():
            D = s.T.setdefault((n, m), {}); nv = p.context().nvars()
            for mo, c in p.to_dict().items():
                a = mo[3*d:3*d+ns].index(1); b = mo[3*d+ns:3*d+2*ns].index(1); e = [k for k, z in enumerate(mo[3*d+2*ns:nv-d]) for _ in range(z)]; assert len(e) == m and not any(mo[nv-d:])
                if m == 2:
                    if e[0] != e[1]: continue
                    c = c*s.M[e[0]]
                z = D.setdefault((mo[:d], 0, mo[d:3*d]), {}); k = (e[0] if m == 1 else 0, a, b); z[k] = z.get(k, fmpq(0))+c
    def energy(s, n1=9, n2=5, ws=None):
        """sum over words of int d^dk/pi^(d/2) W(k^2), W fitted as sum_j w_j A^j, j = -n1..n2, A = 1+k^2"""
        ws = [w for w in ws or (((1,2),), ((0,1),(1,1)), ((0,2),(1,0)), ((0,1),(0,1),(1,0))) if all(v in s.T for v in w)]; sign = {1: 1, 2: -1, 3: 1}; N = n1+n2+1; X = arb_mat(N, N); y = arb_mat(N, 1)
        def W(ka): return sum((s.word(w, {1: [arb(ka)]+[arb(0)]*(s.d-1)})*sign[len(w)] for w in ws), arb(0))
        for i in range(N+2):
            ka = fmpq(2*i+1, 12); A = arb(1)-arb(ka*ka); v = W(ka)
            if i < N:
                for j in range(N): X[i, j] = pw(A, j-n1)
                y[i, 0] = v
                if i == N-1: w = X.solve(y)
            else: r = sum((w[j, 0]*pw(A, j-n1) for j in range(N)), arb(0)); assert abs(float((v-r)/(1+abs(v)))) < 1e-15, 'fit'
        h = arb(s.d)/2; return sum((w[j, 0]*(arb(n1-j)-h).gamma()/arb(n1-j).gamma() for j in range(n1)), arb(0))
if __name__ == '__main__':
    d = int(sys.argv[1]); tide = sys.argv[2]; g = sys.argv[3] if len(sys.argv) > 3 else ('0' if tide == 'E' else '0,0,0'); t0 = time.time(); assert d % 2
    f = lambda v: fmpq(int(v.p), int(v.q)); q = [sp.Rational(x) for x in g.split(',')]; par = tv.params(d, q[0], bgcache.load(), 0) if tide == 'E' else mv.params(d, tuple(q)); num = {k: f(sp.Rational(v.strip('()'))) for k, v in par.items()}
    G = Contact(d, tide, num); a_R = fmpq(-2, d-1); a_V = fmpq(1, d-1)
    for name, z in (('R', [-a_R]+[a_R]*d), ('V', [1-a_V]+[a_V]*d)):
        if len(sys.argv) > 4 and sys.argv[4] != name: continue
        v = G.finish(G.eh(z)); o = G.op(name); base = {k: p for k, p in v.items() if k[0] == 0}; II = Loop(G, {**base, **{k: p for k, p in v.items() if k[0] == 1}}).energy(); I = Loop(G, {**base, **o}).energy()
        print('d=%d tide %s gauge %s  O_%s :  I = %.15f   II = %.15f   I+II = %.2e   (%.0fs)' % (d, tide, g, name, float(I), float(II), float(I+II), time.time()-t0), flush=True)
