# Item 5 of B3: critical point of order k ON the interface C={y=0.3x^2}; sigma and b continuous, only piecewise smooth across C.
# Identity to test on the disc |w|<r0 (everything divided by 2 pi), derived from the form of gbar = e^{2 sigma}|dw|^2 + b^2 dphi^2 alone:
#  int_D [ -2 rho(Lap sigma + Lap b/b) + 2 rho|grad U|^2 ] = Flux_{dD}(rho X) - 4 pi k rho(0) - 2 int_C rho[(d_n sigma+d_n log b)_in-(..)_out] dl
import sympy as sp, numpy as np
from scipy.optimize import brentq
x,y=sp.symbols('x y',real=True); w=x+sp.I*y
def run(k,r0=0.6):
    h=2+w**(k+1)*(1+sp.Rational(3,10)*w); rho=sp.re(sp.expand(h)); hp=sp.expand(sp.diff(2+sp.Symbol('W')**(k+1)*(1+sp.Rational(3,10)*sp.Symbol('W')),sp.Symbol('W'))).subs(sp.Symbol('W'),w)
    c=y-sp.Rational(3,10)*x**2
    s0=sp.Rational(1,5)*x*y+sp.Rational(1,4)*sp.sin(x+2*y); b0=sp.Rational(3,2)+sp.Rational(1,3)*sp.cos(2*x-y)
    S={'in':s0,'out':s0+c*(sp.Rational(7,10)+x+y**2)}; Bf={'in':b0,'out':b0+c*(sp.Rational(-1,2)+sp.Rational(2,5)*x)}
    loghp=sp.log(sp.expand(sp.re(sp.expand(hp))**2+sp.im(sp.expand(hp))**2))/2
    F={}
    for side in S:
        s,b=S[side],Bf[side]; U=sp.log(rho)-sp.log(b); al=U+s-loghp
        g=lambda f:(sp.diff(f,x),sp.diff(f,y)); lap=lambda f:sp.diff(f,x,2)+sp.diff(f,y,2)
        gU,ga,gr=g(U),g(al),g(sp.log(rho))
        bulk=-2*rho*(lap(s)+lap(b)/b)+2*rho*(gU[0]**2+gU[1]**2)
        X=[rho*(4*gU[i]-2*ga[i]+2*al*gr[i]) for i in (0,1)]
        J=[sp.diff(s+sp.log(b),v) for v in (x,y)]
        F[side]=[sp.lambdify((x,y),e,'numpy') for e in (bulk,X[0],X[1],J[0],J[1])]
    rf=sp.lambdify((x,y),rho,'numpy')
    gx,gw=np.polynomial.legendre.leggauss(60)
    def arcs(r):   # angles where the circle meets C
        f=lambda p:np.sin(p)-0.3*r*np.cos(p)**2
        return brentq(f,-0.5,1.2),brentq(f,np.pi-1.2,np.pi+0.5)
    def ang(fun_out,fun_in,r):
        p1,p2=arcs(r); tot=0
        for (a,b_),fn in (((p1,p2),fun_out),((p2,p1+2*np.pi),fun_in)):
            p=(a+b_)/2+(b_-a)/2*gx; tot+=np.sum(gw*fn(r*np.cos(p),r*np.sin(p),p))*(b_-a)/2
        return tot
    # bulk: r = r0*t^2 substitution
    t=0.5*(gx+1); tot=0
    for ti,wi in zip(t,0.5*gw):
        r=r0*ti; tot+=wi*r0*r*ang(lambda X,Y,p:F['out'][0](X,Y),lambda X,Y,p:F['in'][0](X,Y),r)
    flux=lambda r:r*ang(lambda X,Y,p:F['out'][1](X,Y)*np.cos(p)+F['out'][2](X,Y)*np.sin(p),lambda X,Y,p:F['in'][1](X,Y)*np.cos(p)+F['in'][2](X,Y)*np.sin(p),r)
    # interface integral over C in the disc, n=(-0.6x,1)/|.|, dl=|.|dx  => n dl=(-0.6x,1)dx
    p1,p2=arcs(r0); a,b_=r0*np.cos(p2),r0*np.cos(p1); xx=(a+b_)/2+(b_-a)/2*gx; yy=0.3*xx**2
    jump=[(F['in'][i](xx,yy)-F['out'][i](xx,yy)) for i in (3,4)]
    I=np.sum(gw*rf(xx,yy)*(-0.6*xx*jump[0]+jump[1]))*(b_-a)/2
    rhs=flux(r0)-4*np.pi*k*rf(0.,0.)-2*I
    print('k=%d: bulk %.9f   flux - 4 pi k rho(0) - 2 I = %.9f   (terms: flux %.6f, 4 pi k rho %.6f, 2 I %.6f)'%(k,tot,rhs,flux(r0),4*np.pi*k*rf(0.,0.),2*I))
    print('     flux out of |w|<eps over 4 pi k rho(0):',['%.6f'%(flux(e)/(4*np.pi*k*rf(0.,0.))) for e in (1e-2,1e-3,1e-4,1e-5)])
for k in (1,2,3): run(k)
