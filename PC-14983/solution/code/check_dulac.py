"""Test of the short proof of (4.1): normal form near a saddle and the three estimates (numerical, mpmath/numpy)."""
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
x,y,a=sp.symbols('x y a'); lam=sp.Rational(7,5)+a/3
g=x*(1+a)-y/2+x*y*(1-a)+x**2/3-y**2*(1+2*a)/4                      # arbitrary, g(0,0)=0
# normal form: numerator of d ln Y/d ln X + lambda vanishes on both axes
Aprime=sp.cancel(g.subs(y,0)/x); Bprime=sp.cancel(-g.subs(x,0)/(y*lam*(lam+g.subs(x,0))))
num=sp.expand(sp.together(-(lam+g)+x*Aprime+lam*(1-y*Bprime*(lam+g))).as_numer_denom()[0])
assert sp.simplify(num.subs(x,0))==0 and sp.simplify(num.subs(y,0))==0; print('numerator vanishes on both axes')
# estimates for X'=X, Y'=-Y(lam+XY k)
def D(x0,al,eta=0.25,full=False):
    L=1.4+al/3
    k=lambda X,Y:eta**2*(1+al-2*eta*X+3*eta*Y*(1-al)); kY=lambda X,Y:eta**2*3*eta*(1-al)
    T=np.log(1/x0)
    def f(t,s):
        X=x0*np.exp(t); Y=np.exp(s[0]-L*t); return [-X*Y*k(X,Y),1-L-2*X*Y*k(X,Y)-X*Y*Y*kY(X,Y)]
    r=solve_ivp(f,(0,T),[0,0],rtol=1e-12,atol=1e-14,method='DOP853'); u,dv=r.y[:,-1]
    return x0**L*np.exp(u),(L+x0*k(x0,1))*np.exp(dv),L
for x0 in (1e-1,1e-3,1e-6,1e-9):
    d,dd,L=D(x0,0.0); h=1e-5
    num_dx=(D(x0*(1+h),0.0)[0]-D(x0*(1-h),0.0)[0])/(2*h*x0); da=(D(x0,h)[0]-D(x0,-h)[0])/(2*h)
    print('x=%.0e D/x^l=%.6f  D_x/x^(l-1)=%.6f (difference quotient %.6f)  D_a/(x^l ln(1/x))=%.6f'%(x0,d/x0**L,dd/x0**(L-1),num_dx/x0**(L-1),da/(x0**L*np.log(1/x0))))
    assert abs(num_dx/dd-1)<1e-5 and 0.5<d/x0**L<2 and 0.5<dd/x0**(L-1)<3 and abs(da)<2*x0**L*np.log(1/x0)
