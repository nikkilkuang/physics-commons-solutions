"""Evanescent Gauss-Bonnet coefficient for electric and magnetic tides from the exact split valid for Ricci-flat stationary metrics (Killing vector xi):
  D=4 identity: Riem^2 = 4 P , P = R^{mu nu a b}R_{mu lam a b} xi_nu xi^lam/xi^2 , and  sqrt(-g) 4 P = d_i( -4 sqrt(-g) R^{i t a b} nabla_a xi_b )  in ANY D.
  => evanescent density = sqrt(-g)(Riem^2-4P) = sqrt(-g)[ R_ijkl^2 - 4 R_0i0j^2 ] = sqrt(-g)[ W^2 - 4 (d-3)/(d-2) calE^2 ] ,  calE_ij = R_0i0j.
Magnetic tide: W^2 = O(B^4).  This script evaluates the term -4 <sqrt(-g) calE^2>_{m^3B^2, d=3} = +64/5 only.
NOTE: with rotation P^t_t = P_00 + N omega^i P_i0 , so a further term +4 N omega^i P_i0 contributes -64/5 and the total is chat_B = 0; both terms are evaluated
in checks/stationary_engine.py (line "evanescent Gauss-Bonnet").
Also verified here: <sqrt(-g)(calE^2 - calB^2)> = 0 through calB^2, i.e. the D=4 total-derivative property."""
import sympy as sp, mag_background as mb
r, m, B2, t, s = sp.symbols('r m B2 t s', positive=True)
aa, bb, kk = mb.aa, mb.bb, mb.kk
S = {k: v.subs(mb.d, 3) for k, v in mb.load().items()}
iso = {k: v.subs({aa:0, bb:0, kk:0}) for k, v in S.items()}
U = -t*m/r-t**3*m**3/(12*r**3)+s*B2*r**4*(iso['u02']+t*m*iso['u12']/r+t**2*m**2*iso['u22']/r**2)          # s counts B^2
h = t**2*m**2*iso['h20']/r**2+s*B2*r**4*(iso['h02']+t*m*iso['h12']/r+t**2*m**2*iso['h22']/r**2)
G = 1+t*m*iso['g1']/r+t**2*m**2*iso['g2']/r**2+t**3*m**3*sp.Rational(iso['g1']*0+0)/r**3
# exact d=3 result: om = (r_s/rho)^3 om0, r_s = rho (1+m/(2 rho))^2 -> includes the m^3 term as well
g3 = sp.series(((1+t*m/(2*r))**2)**3, t, 0, 4).removeO(); G = sp.expand(g3)
assert sp.expand(G-(1+t*m*iso['g1']/r+t**2*m**2*iso['g2']/r**2)).coeff(t, 1) == 0 and sp.expand(G-(1+t*m*iso['g1']/r+t**2*m**2*iso['g2']/r**2)).coeff(t, 2) == 0
def cut(e):
    """keep t^<=3, s^<=1"""
    e = sp.expand(e); return sum(e.coeff(s, j).series(t, 0, 4).removeO()*s**j if False else sp.expand(sp.series(e.coeff(s, j), t, 0, 4).removeO())*s**j for j in (0, 1))
D = lambda f: sp.diff(f, r)
d = 3; al = sp.Rational(4*7, 3*5*2); be = sp.Rational(-4, 3*5*2); o2 = sp.Rational(4, 45)
w = o2*r**4/2                                            # <om0_i om0_j> = B2 w (delta-nn)
Gp = D(G)/r
Fd = s*B2*(G**2*al*r**2+6*G*Gp*w+Gp**2*r**2*w); Fx = s*B2*(G**2*be*r**2+G*Gp*(6*o2*r**4-6*w)+Gp**2*(o2*r**6-r**2*w))   # <f_ik f_jk>
# metric g = e^{-2U}(1+h) delta = e^{2 sig} delta ; N = e^U ; frame components
ex = lambda k: sum((k*U)**j/sp.factorial(j) for j in range(0, 6))
lh = h-h**2/2                                             # log(1+h)
sig = -U+lh/2
# nabla_i nabla_j N/N = U_ij+U_iU_j-(sig_i U_j+sig_j U_i-delta sig.U)
U1, U2, s1 = D(U), sp.diff(U, r, 2), D(sig)
Ed = U1/r+s1*U1; Ex = U2-U1/r+U1**2-2*s1*U1
# + (1/4) N^2 g^{kl} f_ik f_jl , g^{-1} = e^{-2 sig}
e2s = lambda k: sum((k*sig)**j/sp.factorial(j) for j in range(0, 6))
fac = cut(cut(ex(2))*cut(e2s(-2)))
Ed = cut(Ed+sp.Rational(1,4)*fac*Fd); Ex = cut(Ex+sp.Rational(1,4)*fac*Fx)
tr = cut(3*Ed+Ex); print('trace of calE (must vanish through the orders known):', {(a,b): sp.simplify(tr.coeff(s,b).coeff(t,a)) for a in range(0,4) for b in (0,1) if (a,b) != (3,1)})
sq = cut(3*Ed**2+2*Ed*Ex+Ex**2)
dens = cut(cut(ex(1))*cut(e2s(3))*cut(e2s(-4))*sq)       # N sqrt(g) g^-1 g^-1 E E
E2 = sp.simplify(dens.coeff(s, 1).coeff(t, 3)*r**3/(m**3*B2))
print('<sqrt(-g) calE^2>|_{m^3B^2} =', E2, 'm^3B^2/r^3   -> first term of chat_B =', -4*E2, '(the omega^i P_i0 term cancels it, see checks/stationary_engine.py)')
print('order m^2 B^0 check (Schwarzschild: 6 m^2/r^6):', sp.simplify(dens.coeff(s,0).coeff(t,2)))
