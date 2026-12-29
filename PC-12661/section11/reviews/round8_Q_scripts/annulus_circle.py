# item 1c: behaviour at the circle of the axis for the data of check_mass_formula_annulus.py (own derivation)
import sympy as sp, mpmath as mp
x,y=sp.symbols('x y',real=True); r2=x**2+y**2; m=sp.Rational(3,10); p0=sp.Rational(41,40); a=sp.Rational(9,40)
v=m/sp.sqrt(1+r2)+sp.Rational(2,5)*y/(1+r2)**2
D=(x-p0)**2+y**2-a**2
b0=x*D/(D+4*a*p0*x**2/(r2+1)); b=sp.exp(v)*b0
lapb=sp.diff(b,x,2)+sp.diff(b,y,2); lapv=sp.diff(v,x,2)+sp.diff(v,y,2)
gradb=sp.sqrt(sp.diff(b,x)**2+sp.diff(b,y)**2)*sp.exp(-v)
R=(-2*lapv-2*lapb/b)*sp.exp(-2*v)          # scalar curvature of q+b^2 dphi^2, q=e^{2v}|dZ|^2
kg=sp.exp(-v)*(1/a+(sp.diff(v,x)*(x-p0)+sp.diff(v,y)*y)/a)
f1=sp.lambdify((x,y),[gradb,lapb*sp.exp(-2*v),kg],'mpmath'); fR=sp.lambdify((x,y),R,'mpmath'); fv=sp.lambdify((x,y),v,'mpmath')
mp.mp.dps=40
for th in (0.3,1.2,2.2,3.0,4.4,5.7):
    X=lambda s:(mp.mpf(41)/40+(mp.mpf(9)/40+s)*mp.cos(th),(mp.mpf(9)/40+s)*mp.sin(th))
    g=f1(*X(mp.mpf(0)))
    row=[mp.nstr(fR(*X(mp.mpf(10)**-k))*mp.mpf(10)**-k*mp.exp(fv(*X(mp.mpf(0)))),8) for k in (2,4,6)]
    print('theta %.1f |db|_q=%s  Lap_q b on the circle=%s  geod.curv=%s   t*R at 1e-2,1e-4,1e-6:'%(th,mp.nstr(g[0],12),mp.nstr(g[1],8),mp.nstr(g[2],8)),row)
