"""R10: does the argument of Masood-ul-Alam and Yu (2015) apply to Schwarzschild-de Sitter space, and what is the mass there?
Lambda=3: g = dr^2/f + r^2 dOmega^2, f = 1-2M/r-r^2.  With d rho = dr/(r sqrt f) the metric is r^2 (d rho^2 + dOmega^2), so the
double is conformal to S^1(L) x S^2, L = 2 int dr/(r sqrt f).  The conformal Laplacian 8 Delta - R is conformally covariant, so
G_g^4 g = c G_0^4 g_0 with the Green function G_0 of S^1(L) x S^2.
"""
import sympy as sp, numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rho,th=sp.symbols('rho theta',real=True)
u=1/sp.sqrt(2*(sp.cosh(rho)-sp.cos(th)))
lap=sp.diff(u,rho,2)+sp.diff(sp.sin(th)*sp.diff(u,th),th)/sp.sin(th)
print('(8 Lap - R) u on R x S^2, R=2:',sp.simplify(8*lap-2*u))
# expansion at the pole: flat distance d with d^2=rho^2+theta^2+...
eps,a=sp.symbols('epsilon alpha',positive=True)
ser=sp.series(u.subs({rho:eps*sp.cos(a),th:eps*sp.sin(a)}),eps,0,2)
print('expansion of the k=0 term at the pole:',sp.simplify(ser.removeO()),'(no constant term)')
for M in (0.01,0.05,0.1,0.15,0.19):
    f=lambda r:1-2*M/r-r*r
    rm=M**(1/3); rb=brentq(f,1e-9,rm); rc=brentq(f,rm,1)
    # substitution removes the inverse square roots at both ends: r=(rb+rc)/2+(rc-rb)/2 sin t
    h=(rc-rb)/2; c=(rc+rb)/2
    # f = (r-rb)(rc-r)(r+rb+rc)/r
    val=quad(lambda t:1/np.sqrt((c+h*np.sin(t))*(c+h*np.sin(t)+rb+rc)),-np.pi/2,np.pi/2)[0]
    L=2*val; A=sum(1/np.sinh(k*L/2) for k in range(1,400))
    print(f'M={M}: rb={rb:.5f} rc={rc:.5f} L={L:.5f}  constant term of G at the pole A={A:.6f} > 0, mass of G^4 g: 2A={2*A:.6f} (G=1/d+A+...)')
L=2*np.pi; A=sum(1/np.sinh(k*L/2) for k in range(1,400))
print(f'limit M->3^(-3/2): r0=1/sqrt3, f~3(h^2-x^2), so L->2*pi/(sqrt3*r0)=2*pi and A->{A:.6f}; limit M->0: L->infinity, A->0+.')
print('A>0 for every L<infinity, so the mass 2A of the double of Schwarzschild-de Sitter space is never 0.')
