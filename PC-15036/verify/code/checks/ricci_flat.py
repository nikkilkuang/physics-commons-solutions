"""Explicit-component check (d=3) that the backgrounds used are Ricci flat through the orders used, electric (gauge e) and magnetic (gauge aa,bb,kk).
4D metric: -e^{2U}(dt+om)^2+e^{-2U}gam ; equations: E1_ij = R_ij(gam)-2U_iU_j+(1/2)e^{4U}(f_ia f_ja-gam_ij f^2/2) ; E2 = Lap U+(1/4)e^{4U}f^2 ; E3_j = D_i(e^{4U}f_ij).
Monopole parts only are kept at O(tide^2) (that is all that enters the traces), so the O(tide^2) equations are averaged over the sphere."""
import sys, os, sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from a2_explicit import S, X, r, D, sexp, avg, rng, s6
R = sp.Rational
def run(kind, g):
    d_ = lambda i,j: 1 if i==j else 0
    B = sp.diag(-1,-1,2)/s6; y = [sum(B[i,j]*X[j] for j in rng) for i in rng]; Exx = sum(X[i]*y[i] for i in rng)
    nn = lambda i,j: X[i]*X[j]/r**2
    if kind == 'E':
        e = g; p = dict(e=e, b=(e+4)/2, h20=-R(1,2), h02=-R(1,60), u21=(2*e+3)/4, u12=(20*e+27)/120, h22=-(5*e**2+80*e+72)/120)
        U = {(1,0): -1/r, (0,1): Exx/2, (2,1): p['u21']*Exx/r**2, (1,2): p['u12']*r**3, (3,0): -R(1,12)/r**3}
        G = {(0,0): sp.eye(3), (2,0): sp.Matrix(3,3,lambda i,j: p['h20']*d_(i,j)/r**2), (0,2): sp.Matrix(3,3,lambda i,j: p['h02']*r**4*d_(i,j)),
             (1,1): sp.Matrix(3,3,lambda i,j: (p['b']*(X[i]*y[j]+X[j]*y[i])+p['e']*r**2*B[i,j])/r), (2,2): sp.Matrix(3,3,lambda i,j: p['h22']*r**2*d_(i,j))}
        om = [S({}) for _ in rng]
    else:
        import mag_background as mb
        p = {k: v.subs({mb.d: 3, mb.aa: g[0], mb.bb: g[1], mb.kk: g[2]}) for k, v in mb.load().items()}
        U = {(1,0): -1/r, (0,2): p['u02']*r**4, (1,2): p['u12']*r**3, (2,2): p['u22']*r**2}
        G = {(0,0): sp.eye(3)}
        for k, q in (((2,0), -2), ((0,2), 4), ((1,2), 3), ((2,2), 2)):
            G[k] = sp.Matrix(3,3,lambda i,j: r**q*(p['h%d%d' % k]*d_(i,j)+p['k%d%d' % k]*nn(i,j)))
        # f0_ij = 2 eps_ijl B_lk x_k ; om0_i = x_j f_ji/3
        om0 = [sum(X[j]*2*sp.LeviCivita(j,i,l)*y[l] for j in rng for l in rng)/3 for i in rng]
        om = [S({(0,1): om0[i], (1,1): p['g1']*om0[i]/r, (2,1): p['g2']*om0[i]/r**2}) for i in rng]
    U = S(U); g_ = [[S({k: M[i,j] for k, M in G.items()}) for j in rng] for i in rng]
    h = [[g_[i][j]-d_(i,j) for j in rng] for i in rng]; mm = lambda A,B_: [[sum((A[i][k]*B_[k][j] for k in rng), S({})) for j in rng] for i in rng]
    h2 = mm(h,h); gi = [[h2[i][j]-h[i][j]+d_(i,j) for j in rng] for i in rng]
    Gam = [[[sum((gi[k][l]*(g_[l][i].d(j)+g_[l][j].d(i)-g_[i][j].d(l)) for l in rng), S({}))*R(1,2) for j in rng] for i in rng] for k in rng]
    dU = [U.d(i) for i in rng]; f = [[om[j].d(i)-om[i].d(j) for j in rng] for i in rng]; w = sexp(U,4)
    fu = [[sum((f[i][a]*gi[a][b] for a in rng), S({})) for b in rng] for i in rng]         # f_i^b
    ff = [[sum((fu[i][b]*f[j][b] for b in rng), S({})) for j in rng] for i in rng]
    f2 = sum((gi[i][j]*ff[i][j] for i in rng for j in rng), S({})); orders = [(1,0),(2,0),(0,1),(1,1),(2,1),(0,2),(1,2),(2,2)]; bad = []
    def chk(name, e, x=None):
        for k in orders:
            v = e.c.get(k, 0)
            if k[1] == 2: v = avg(v if x is None else v*x)
            if sp.simplify(sp.expand(v).subs(r**2, sum(q*q for q in X)) if k[1] < 2 else v) != 0:
                q = sp.simplify(sp.expand(v).subs(r, sp.sqrt(sum(q*q for q in X)))) if k[1] < 2 else v
                if q != 0: bad.append((name, k, q))
    # O(tide^0), O(tide^1): every component must vanish.  O(tide^2): only orientation averages are solved for, i.e. the rotational
    # scalars delta_ij R_ij and n_i n_j R_ij (position average at fixed tide = orientation average only for scalars).
    T = S({}); NN = S({})
    for i in rng:
        for j in range(i, 3):
            e = S({})
            for k in rng:
                e = e+Gam[k][i][j].d(k)-Gam[k][i][k].d(j)
                for l in rng: e = e+Gam[k][k][l]*Gam[l][i][j]-Gam[k][j][l]*Gam[l][i][k]
            e = e-dU[i]*dU[j]*2+w*(ff[i][j]-g_[i][j]*f2*R(1,2))*R(1,2)
            chk('R%d%d' % (i,j), S({k: v for k, v in e.c.items() if k[1] < 2}))
            if i == j: T = T+e
            NN = NN+e*S({(0,0): X[i]*X[j]/r**2})*(1 if i == j else 2)
    chk('trace', S({k: v for k, v in T.c.items() if k[1] == 2})); chk('nn', S({k: v for k, v in NN.c.items() if k[1] == 2}))
    for j in rng:
        e = S({})
        for i in rng:
            for a in rng:
                Fia = w*sum((gi[a][b]*f[i][b] for b in rng), S({}))           # e^{4U} f_i^a ; D_a(e^{4U} f_j^a)
        div = S({})
        for a in rng:
            Fja = w*fu[j][a]; div = div+Fja.d(a)
            for l in rng: div = div+Gam[a][a][l]*(w*fu[j][l])-Gam[l][a][j]*(w*fu[l][a])
        chk('Maxwell-like %d' % j, S({k: v for k, v in div.c.items() if k[1] < 2}))
    LU = sum((gi[i][j]*(dU[j].d(i)-sum((Gam[k][i][j]*dU[k] for k in rng), S({}))) for i in rng for j in rng), S({}))
    chk('LapU', LU+w*f2*R(1,4))
    print(kind, g, 'violations:', bad if bad else 'none', flush=True)
if __name__ == '__main__':
    run('E', R(sys.argv[2])) if sys.argv[1] == 'E' else run('B', [R(q) for q in sys.argv[2].split(',')])
