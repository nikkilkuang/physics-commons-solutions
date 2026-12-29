"""Computer-algebra check of the equations and identities used for Theorem 9 (section 5''').
Static, axisymmetric, scale-invariant polar configurations with a massive W:
   ds^2=-al^2 dt^2/r^2+be^2 dr^2/r^2+ds^2+ep^2 dphi^2,   A^3=(psi1/r)dt, A^2=(psi2/r)dt, A^1=(u/r)dr+n ds   (functions of s)
   L = R+6-F^2-2 m^2 (A1^2+A2^2),   F^a=dA^a+(q/2) eps^{abc} A^b A^c;      the same with a charged perfect fluid at zero temperature, L = R+6-F^2+2 P(chi), chi^2=-A^2,
   and with a charged scalar, L = R+6-F^2-2 |D Phi|^2-2 m^2 |Phi|^2.
Part 1: Einstein and vector equations (derived from the metric) <=> the first-order system (S).   Part 2: identities (A1)-(A8).   Part 3: fluid.   Part 4: scalar field.
Everything printed must be 0."""
from sympy import *
t, r, s, ph = X = symbols('t r s phi', positive=True); q, m = symbols('q m', positive=True)
al, be, ep = [Function(z)(s) for z in ('al', 'be', 'ep')]; P1, P2, U, NN = [Function(z)(s) for z in ('psi1', 'psi2', 'u', 'n')]
g = diag(-al**2/r**2, be**2/r**2, 1, ep**2); gi = g.inv(); sg = al*be*ep/r**2
Gam = [[[sum(gi[a, d]*(diff(g[d, b], X[c])+diff(g[d, c], X[b])-diff(g[b, c], X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
riem = lambda a, b, c, d: diff(Gam[a][b][d], X[c])-diff(Gam[a][b][c], X[d])+sum(Gam[a][c][e]*Gam[e][b][d]-Gam[a][d][e]*Gam[e][b][c] for e in range(4))
Ric = Matrix(4, 4, lambda b, d: simplify(sum(riem(a, b, a, d) for a in range(4))))
# first-order variables: y=1/beta, p=psi1/alpha, v=psi2/alpha, h=u/beta, Hh=u'/beta, e1=(psi1'+q n psi2)/alpha, e2=(psi2'-q n psi1)/alpha
k1, k2, k3, p, v, e1, e2, h, Hh, n = symbols('k1 k2 k3 p v e1 e2 h H n'); AL, BE, EP = symbols('AL BE EP', positive=True); y = 1/BE; Y = y**2; K = k1+k2+k3; N = p*p+v*v; ee = e1*e1+e2*e2
nG = (y*Hh-q*(p*e2-v*e1))/m**2                                  # constraint (G)
E1 = N*Y+q*q*h*h*N                                              # (1+q^2 u^2) N Y
def rules(massive=True):
    M2 = m**2
    return {k1: -K*k1+3-Y+E1+ee+Hh**2+2*M2*v**2, k2: -K*k2+3-Y+E1-ee-Hh**2-2*M2*h**2, k3: -K*k3+3-E1-ee+Hh**2,
            p: e1-k1*p-q*n*v, v: e2-k1*v+q*n*p, e1: -(k2+k3)*e1+q*q*h*h*p+q*y*h*v-q*n*e2, e2: -(k2+k3)*e2+q*q*h*h*v-q*y*h*p+M2*v+q*n*e1,
            h: Hh-k2*h, Hh: -(k1+k3)*Hh+(M2-q*q*N)*h, n: -K*n+y*h-q*p*v, AL: k1*AL, BE: k2*BE, EP: k3*EP}       # u Y=y h
R1 = rules(); D = lambda x: sum(diff(x, w)*R1[w] for w in R1)
C1 = k1*k2+k1*k3+k2*k3-(3-Y+E1-ee+Hh**2+m**2*(n**2+v**2-h**2))                # constraint (H)
C2 = k1-k2-2*(p*e1+v*e2)-2*h*Hh                                               # constraint (M), = identity (A3)
C3 = m**2*n-(y*Hh-q*(p*e2-v*e1))                                              # constraint (G)
val = {al: AL, be: BE, ep: EP, P1: p*AL, P2: v*AL, U: h*BE, NN: n}; d1 = {al: k1*AL, be: k2*BE, ep: k3*EP, P1: AL*(e1-q*n*v), P2: AL*(e2+q*n*p), U: BE*Hh, NN: R1[n]}
def conv(x):
    x = expand(x)
    for f in val: x = x.subs(diff(f, s, 2), D(d1[f]))
    for f in val: x = x.subs(diff(f, s), d1[f])
    for f in val: x = x.subs(f, val[f])
    return simplify(x)
def main():
    A = [[0, U/r, NN, 0], [P2/r, 0, 0, 0], [P1/r, 0, 0, 0]]; eps = LeviCivita
    F = [Matrix(4, 4, lambda i, j: diff(A[a][j], X[i])-diff(A[a][i], X[j])+q*sum(eps(a, b, c)*A[b][i]*A[c][j] for b in range(3) for c in range(3))) for a in range(3)]; Fu = [gi*F[a]*gi.T for a in range(3)]
    F2 = sum(F[a][i, j]*Fu[a][i, j] for a in range(3) for i in range(4) for j in range(4)); S = zeros(4, 4)
    for a in range(3): S += F[a]*gi*F[a].T
    Mm = Matrix(4, 4, lambda i, j: sum(A[a][i]*A[a][j] for a in range(2)))
    Ein = Ric+3*g-2*(S-g*F2/4)-2*m**2*Mm
    fr = [r/AL, r/BE, 1, 1/EP]                                                # frame components
    EF = Matrix(4, 4, lambda i, j: simplify(conv(Ein[i, j])*fr[i]*fr[j]))
    print("Part 1. Einstein equations (frame components) minus combinations of the constraints:")
    print("  tt, rr, phiphi:", simplify(EF[0, 0]), simplify(EF[1, 1]), simplify(EF[3, 3]), "  ss - 2 C1:", simplify(EF[2, 2]-2*C1), "  rs - y C2 + 2 h C3:", simplify(EF[1, 2]-y*C2+2*h*C3), "  others:", [simplify(EF[i, j]) for i, j in ((0, 1), (0, 2), (0, 3), (1, 3), (2, 3))])
    YM = [[sum(diff(sg*Fu[a][i, j], X[i])/sg for i in range(4))+q*sum(eps(a, b, c)*A[b][i]*Fu[c][i, j] for b in range(3) for c in range(3) for i in range(4))-(m**2*A[a][j]*gi[j, j] if a < 2 else 0) for j in range(4)] for a in range(3)]
    res = [[conv(YM[a][j]) for j in range(4)] for a in range(3)]; print("  vector equations; [a=1: s-component]+C3:", simplify(res[0][2]+C3), "  others:", [res[a][j] for a in range(3) for j in range(4) if (a, j) != (0, 2)])
    # propagation of the constraints: they vanish on a regular axis and stay zero
    q1 = [expand(D(c)) for c in (C1, C2, C3)]
    print("  constraint propagation: C3'+K C3 =", simplify(q1[2]+K*C3), "  C2'+K C2 =", simplify(q1[1]+K*C2), "  C1'+2K C1-Y C2 (with C3=0) =", simplify((q1[0]+2*K*C1-Y*C2).subs(n, nG)))
    print("Part 2. identities (derivatives with the first-order system; S=al be ep, S'/S=K):")
    DS = lambda x: D(x)+K*x                                                   # (S x)'/S
    lam = 2*(p*e1+v*e2)-k1+k3; fe = p*e1+v*e2
    print("  A1:", expand(DS(k1-k2)-2*(ee+Hh**2+m**2*v**2+m**2*h**2)), "  A2a (S f.e)':", expand(DS(fe)-(ee+q*q*h*h*N+m**2*v**2)), "  A2b (S h H)':", expand(DS(h*Hh)-(Hh**2+(m**2-q**2*N)*h**2)), "  A3 (difference of A1, A2):", expand(DS(k1-k2-2*fe-2*h*Hh)))
    print("  A4 (S lam)'=S Y(1-2N):", expand(DS(lam)-Y*(1-2*N)), "  k3-k2-lam-2hH-C2:", expand((k3-k2-lam-2*h*Hh)-C2))
    print("  A5 N':", expand(D(N)-(2*fe-2*k1*N)), "  A5' N'-[k1(1-2N)-(k3-lam)]:", expand(D(N)-(k1*(1-2*N)-(k3-lam))), "  A5'' N'-[k1(1-2N)-k2-2hH]-(-C2):", expand(D(N)-(k1*(1-2*N)-k2-2*h*Hh)+C2))
    T = k2+k3; print("  A6 (k2+k3)'-k1(k2+k3) - rhs + 2 C1:", simplify(expand(D(T)-k1*T-(-k2**2-k3**2+Y*(1-2*N)-2*q*q*h*h*N-2*Hh**2-2*m**2*(n**2+v**2)))+2*C1))
    Q = Hh**2+(m**2-q**2*p**2)*h**2+(1-q**2*p**2/m**2)*e2**2+v**2*(m**2+q**2*e1**2/m**2)+q*y/m**2*Hh*(p*e2+v*e1)-q*y*p*h*v
    print("  A7 (S(hH+v e2))'/S - Q:", simplify(expand(DS(h*Hh+v*e2)-Q).subs(n, nG)), "  A8 (be p)'/be - [e1(1-2p^2)-q n v-2 p v e2-2 p h H] + p C2:", expand(D(BE*p)/BE-(e1*(1-2*p*p)-q*n*v-2*p*v*e2-2*p*h*Hh)+p*C2), "  (be ep e1)':", expand(D(BE*EP*e1)/(BE*EP)-(q*q*h*h*p+q*y*h*v-q*n*e2)))
    th = (k2+k3)/2; print("  limit system: G(1+h^2)-[(h^2)'/2+th h^2] with k2=th-G, G=hH:", expand((h*Hh*(1+h*h)-(D(h*h)/2+th*h*h)).subs(k3, k2+2*h*Hh)))
    Rie = lambda a, b, c, d: conv(sum(g[a, e]*riem(e, b, c, d) for e in range(4)))*fr[a]*fr[b]*fr[c]*fr[d]
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    comp = {(i, j): simplify(Rie(*pairs[i], *pairs[j])) for i in range(6) for j in range(i, 6)}; d = lambda k: D(k)+k*k
    print("  Riemann tensor, frame: tr,tr:", simplify(comp[0, 0]-(Y+k1*k2)), " ts,ts:", simplify(comp[1, 1]-d(k1)), " tphi,tphi:", simplify(comp[2, 2]-k1*k3), " rs,rs:", simplify(comp[3, 3]+d(k2)), " rphi,rphi:", simplify(comp[4, 4]+k2*k3), " sphi,sphi:", simplify(comp[5, 5]+d(k3)), " tr,ts:", simplify(comp[0, 1]**2-Y*(k1-k2)**2), " others:", {k: x for k, x in comp.items() if x != 0 and k[0] != k[1] and k != (0, 1)})
def fluid():
    """charged perfect fluid: pressure P(chi), energy density rho=chi P'(chi)-P, chi=psi/alpha=p>0; T_ab=(rho+P)u_a u_b+P g_ab, Maxwell source P'/2"""
    nn = symbols('nn'); Pf = Function('P'); Pn = Function('psi')(s); chi = Pn/al; A = [Pn/r, 0, 0, 0]; F = Matrix(4, 4, lambda i, j: diff(A[j], X[i])-diff(A[i], X[j])); Fu = gi*F*gi.T; F2 = sum(F[i, j]*Fu[i, j] for i in range(4) for j in range(4))
    P_, n_ = symbols('P_ n_'); rho_ = p*n_-P_; ua = [-al/r, 0, 0, 0]; T = Matrix(4, 4, lambda i, j: (rho_+P_)*ua[i]*ua[j]+P_*g[i, j]); tr = -rho_+3*P_; Ein = Ric+3*g-2*(F*gi*F.T-g*F2/4)-(T-g*tr/2)
    N = p*p; R = {k1: -K*k1+3-Y+N*Y+e1**2+(rho_+3*P_)/2, k2: -K*k2+3-Y+N*Y-e1**2-(rho_-P_)/2, k3: -K*k3+3-N*Y-e1**2-(rho_-P_)/2, p: e1-k1*p, e1: -(k2+k3)*e1+n_/2, AL: k1*AL, BE: k2*BE, EP: k3*EP, P_: n_*(e1-k1*p)}      # P'=dP/dchi chi'
    D = lambda x: sum(diff(x, z)*R[z] for z in R); va = {al: AL, be: BE, ep: EP, Pn: p*AL}; dd = {al: k1*AL, be: k2*BE, ep: k3*EP, Pn: AL*e1}
    def cv(x):
        x = expand(x)
        for z in va: x = x.subs(diff(z, s, 2), D(dd[z]))
        for z in va: x = x.subs(diff(z, s), dd[z])
        for z in va: x = x.subs(z, va[z])
        return simplify(x)
    fr = [r/AL, r/BE, 1, 1/EP]; EF = Matrix(4, 4, lambda i, j: simplify(cv(Ein[i, j])*fr[i]*fr[j])); C1 = k1*k2+k1*k3+k2*k3-(3-Y+N*Y-e1**2+P_); C2 = k1-k2-2*p*e1
    print("Part 3. fluid: Einstein tt, rr, phiphi:", EF[0, 0], EF[1, 1], EF[3, 3], " ss-2C1:", simplify(EF[2, 2]-2*C1), " rs-y C2:", simplify(EF[1, 2]-y*C2), " others:", [EF[i, j] for i, j in ((0, 1), (0, 2), (0, 3), (1, 3), (2, 3))])
    mx = [cv(sum(diff(sg*Fu[i, j], X[i])/sg for i in range(4))-n_/2/p*A[j]*gi[j, j]) for j in range(4)]; print("  Maxwell:", mx, " C2'+K C2:", simplify(expand(D(C2)+K*C2)), " C1'+2K C1-Y C2:", simplify(expand(D(C1)+2*K*C1-Y*C2)))
    DS = lambda x: D(x)+K*x; lam = 2*p*e1-k1+k3
    print("  A1:", expand(DS(k1-k2)-(2*e1**2+rho_+P_)), " A3:", expand(DS(k1-k2-2*p*e1)), " A4:", expand(DS(lam)-Y*(1-2*N)), " A5 N'-[k1(1-2N)-(k3-lam)]:", expand(D(N)-(k1*(1-2*N)-(k3-lam))), " A6:", simplify(expand(D(k2+k3)-k1*(k2+k3)-(-k2**2-k3**2+Y*(1-2*N)-rho_-P_))+2*C1), " A8 (be p)'/be:", expand(D(BE*p)/BE-e1*(1-2*p*p)+p*C2), " (be ep e)':", expand(D(BE*EP*e1)/(BE*EP)-n_/2))
def scalar():
    """charged scalar Phi=f(s) (real), A=(psi/r)dt"""
    f, w = symbols('f w'); Fn, Pn = Function('F')(s), Function('psi')(s); A = [Pn/r, 0, 0, 0]; F = Matrix(4, 4, lambda i, j: diff(A[j], X[i])-diff(A[i], X[j])); Fu = gi*F*gi.T; F2 = sum(F[i, j]*Fu[i, j] for i in range(4) for j in range(4))
    T = Matrix(4, 4, lambda i, j: 2*diff(Fn, X[i])*diff(Fn, X[j])+2*q*q*A[i]*A[j]*Fn**2+g[i, j]*m**2*Fn**2); Ein = Ric+3*g-2*(F*gi*F.T-g*F2/4)-T
    N = p*p; R = {k1: -K*k1+3-Y+N*Y+e1**2+2*q*q*N*f*f-m**2*f*f, k2: -K*k2+3-Y+N*Y-e1**2-m**2*f*f, k3: -K*k3+3-N*Y-e1**2-m**2*f*f, p: e1-k1*p, e1: -(k2+k3)*e1+q*q*f*f*p, f: w, w: -K*w+(m**2-q*q*N)*f, AL: k1*AL, BE: k2*BE, EP: k3*EP}
    D = lambda x: sum(diff(x, z)*R[z] for z in R); va = {al: AL, be: BE, ep: EP, Pn: p*AL, Fn: f}; dd = {al: k1*AL, be: k2*BE, ep: k3*EP, Pn: AL*e1, Fn: w}
    def cv(x):
        x = expand(x)
        for z in va: x = x.subs(diff(z, s, 2), D(dd[z]))
        for z in va: x = x.subs(diff(z, s), dd[z])
        for z in va: x = x.subs(z, va[z])
        return simplify(x)
    fr = [r/AL, r/BE, 1, 1/EP]; EF = Matrix(4, 4, lambda i, j: simplify(cv(Ein[i, j])*fr[i]*fr[j])); C1 = k1*k2+k1*k3+k2*k3-(3-Y+N*Y-e1**2+w*w+q*q*N*f*f-m**2*f*f); C2 = k1-k2-2*p*e1
    print("Part 4. scalar field: Einstein tt, rr, phiphi:", EF[0, 0], EF[1, 1], EF[3, 3], " ss-2C1:", simplify(EF[2, 2]-2*C1), " rs-y C2:", simplify(EF[1, 2]-y*C2))
    mx = [cv(sum(diff(sg*Fu[i, j], X[i])/sg for i in range(4))-q*q*Fn**2*A[j]*gi[j, j]) for j in range(4)]; kg = cv(sum(diff(sg*gi[i, i]*diff(Fn, X[i]), X[i])/sg for i in range(4))-q*q*sum(A[i]**2*gi[i, i] for i in range(4))*Fn-m**2*Fn); print("  Maxwell:", mx, " scalar:", kg)
    DS = lambda x: D(x)+K*x; lam = 2*p*e1-k1+k3
    print("  A1:", expand(DS(k1-k2)-2*(e1**2+q*q*N*f*f)), " A3:", expand(DS(k1-k2-2*p*e1)), " A4:", expand(DS(lam)-Y*(1-2*N)), " A5 N'-[k1(1-2N)-(k3-lam)]:", expand(D(N)-(k1*(1-2*N)-(k3-lam))), " A6:", simplify(expand(D(k2+k3)-k1*(k2+k3)-(-k2**2-k3**2+Y*(1-2*N)-2*w*w-2*q*q*N*f*f))+2*C1), " A7 (S f w)'/S:", expand(DS(f*w)-(w*w+(m**2-q*q*N)*f*f)), " A8 (be p)'/be:", expand(D(BE*p)/BE-e1*(1-2*p*p)+p*C2))
    print("  A9 (S(k1+f f'))'/S-[3-Y+N Y+e^2+q^2 N f^2+f'^2]:", expand(DS(k1+f*w)-(3-Y+N*Y+e1**2+q*q*N*f*f+w*w)), " A10 (N exp(-f^2))' exp(f^2)-[k1-k2-2(k1+f f')N]:", expand(D(N)-2*f*w*N-(k1-k2-2*(k1+f*w)*N)+C2), " A11 (al^2(N-1/2))'/al^2+k2:", expand(D(N)+2*k1*(N-Rational(1, 2))+k2+C2), " (be ep e)':", expand(D(BE*EP*e1)/(BE*EP)-q*q*f*f*p),
          " k3-equation, difference of the k1- and k2-equation:", expand(D(k3)+K*k3-(3-N*Y-e1**2-m**2*f*f)), expand(D(k1)+K*k1-D(k2)-K*k2-2*(e1**2+q*q*N*f*f)))
if __name__ == "__main__": main(); fluid(); scalar()
