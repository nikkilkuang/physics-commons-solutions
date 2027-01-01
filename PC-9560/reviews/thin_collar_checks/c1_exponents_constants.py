"""c1: independent recomputation of part (b),(c) of the proof of Prop. 4.6.
 (i)  symbolic: powers of k, rho, 8^j, 4^j, 2^j in the chain (4.14)->(4.16)->(4.17)->(4.18)->recursion.
 (ii) constants kept explicit, WITHOUT the crude bounds 4^j/8^j of the text: M = 2 Lam ellipticity constant, exact slope 2^(j+3) k/rho, exact measure 2^(j+2) b_j/k,
      at the largest admissible rho (k/rho = Lam rho <= 1/2) and at tiny rho; the induction is run with these exact expressions, the text's recursion must dominate it.
 (iii) step (c): rho^2 = 3 Lam A0/delta1; all side conditions; the contradiction A0 >= 1.5 A0.
"""
import sympy as sp, mpmath as mp, sys
mp.mp.dps = 60
ok = True
def chk(name, cond):
    global ok; ok &= bool(cond); print(('ok   ' if cond else 'FAIL ')+name)
# ---------- (i) symbolic
k, rho, b, Lam, j, C = sp.symbols('k rho b Lam j C', positive=True)
P8, P4, P2 = sp.Integer(8)**j, sp.Integer(4)**j, sp.Integer(2)**j
Uphi = P2*b/k                               # |U^phi| up to constants
TV = P4*Uphi                                # text: C 4^j |U^phi|
E1, E2 = P4*(k/rho)**2*Uphi, b              # two terms of the excess
chk('|T n V|: 4^j * 2^j b/k = 8^j b/k', sp.simplify(TV - P8*b/k) == 0)
chk('first excess term = 8^j k rho^-2 b', sp.simplify(E1 - P8*k*b/rho**2) == 0)
chk('second excess term b = (1/Lam) k rho^-2 b for k = Lam rho^2', sp.simplify((k*b/rho**2/Lam).subs(k, Lam*rho**2) - b) == 0)
Per = sp.sqrt((P8*b/k)*(P8*k*b/rho**2))
chk('int Per: ( |T n V| * Exc )^(1/2) = 8^j b/rho', sp.simplify(Per - P8*b/rho) == 0)
bnext = sp.sqrt(P8*b/k)*P8*b/rho
beta = sp.symbols('beta', positive=True)
rec = sp.simplify((bnext/(k*rho**2)).subs(b, beta*k*rho**2) - P8**sp.Rational(3, 2)*beta**sp.Rational(3, 2))
chk('recursion: beta_{j+1} = 8^(3j/2) beta_j^(3/2), all powers of k and rho cancel', sp.simplify(rec) == 0)
d1 = sp.symbols('d1', positive=True)
lhs = P8**sp.Rational(3, 2)*(P8**(-3)*d1)**sp.Rational(3, 2)
chk('induction: 8^(3j/2) (8^(-3j) d1)^(3/2) = d1^(1/2) 8^(-3j) d1', sp.simplify(sp.powsimp(lhs/(sp.sqrt(d1)*P8**(-3)*d1), force=True)) == 1)
# ---------- (ii) explicit constants
def chain(L, rh, jj, beta_j):
    """exact chain for one step: returns bound for beta_{j+1} and bound for |U_sigma|/rho^2"""
    M = 2*L; kk = L*rh**2; bj = beta_j*kk*rh**2
    Uph = mp.mpf(2)**(jj+2)*bj/kk; sl2 = M*(mp.mpf(2)**(jj+3)*kk/rh)**2          # |dphi|^2_gamma <= M |partial phi|^2
    area = M*mp.sqrt(1+sl2)*Uph                                                   # (4.14)
    exc = M*(mp.sqrt(1+sl2)-1)*Uph + L*M*bj                                       # (4.14)-(4.15): H_d <= Lam, volume element <= M
    per = mp.sqrt(M)*mp.sqrt(2*area*exc)                                          # (4.17); euclidean length <= sqrt(M) * length
    sup = M*area                                                                  # (4.18)
    nxt = mp.sqrt(sup)*mp.sqrt(mp.pi/8)*per                                       # relative isoperimetric inequality with the sharp constant pi/8
    return nxt/(kk*rh**2), sup/rh**2
def C5_text(L):
    M = mp.mpf(2*L); s2 = 64*M; ca = 4*M*(1+s2/2); ce = 2*M*s2+M; return mp.sqrt(M*ca)*mp.sqrt(mp.pi/8)*mp.sqrt(M)*mp.sqrt(2*ca*ce)
for L in (1, 3, 10, 1000):
    L = mp.mpf(L); C5 = C5_text(L); dl = 1/(C5**2*mp.mpf(8)**6); Cs = 12*L**3/dl
    print(f'Lam = {int(L)}: C_5 = {mp.nstr(C5,5)}, delta_1 = {mp.nstr(dl,5)}, C_* = {mp.nstr(Cs,5)};  C_*/Lam^11 = {mp.nstr(Cs/L**11,5)}')
    for rh in (1/(2*L), mp.mpf(10)**-3/L, mp.mpf(10)**-12/L):
        good = True; good2 = True; good3 = True; be = dl
        for jj in range(120):
            n1, sup = chain(L, rh, jj, mp.mpf(8)**(-3*jj)*dl)                     # worst admissible beta_j
            good &= n1 <= C5*mp.mpf(8)**(mp.mpf(3*jj)/2)*(mp.mpf(8)**(-3*jj)*dl)**mp.mpf(1.5)*(1+mp.mpf(10)**-40)
            good2 &= n1 <= mp.mpf(8)**(-3*(jj+1))*dl*(1+mp.mpf(10)**-40)
            good3 &= sup <= mp.pi/8                                              # half of the disc of radius rho/2, divided by rho^2
        chk(f'   rho = {mp.nstr(rh,3)}: exact chain <= C_5 8^(3j/2) beta^(3/2), <= 8^(-3(j+1)) delta_1, |U_sigma| <= half disc (j < 120)', good and good2 and good3)
    # (iii)
    for A0 in (1/Cs, mp.mpf(10)**-5/Cs):
        for h0 in (Cs*A0, 10**6*Cs*A0):
            r2 = 3*L*A0/dl
            chk(f'   A0 C_* = {mp.nstr(A0*Cs,3)}, h0 = {mp.nstr(h0,3)}: rho <= 1/(2 Lam), k = Lam rho^2 < h0, k <= rho, delta_1 rho^2/(2 Lam) = 1.5 A0',
                mp.sqrt(r2) <= 1/(2*L)*(1+mp.mpf(10)**-40) and L*r2 < h0 and L*r2 <= mp.sqrt(r2) and abs(dl*r2/(2*L)/A0-mp.mpf(3)/2) < mp.mpf(10)**-40)
print('ALL OK' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
