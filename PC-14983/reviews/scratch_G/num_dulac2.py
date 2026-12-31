# (4.1) for small lambda with sections inside the neighbourhood where lam+g>0 ; plus inverse map and full (X,Y) normal-form check
import numpy as np
from scipy.integrate import solve_ivp, quad
def make(lam0):
    lam=lambda a: lam0+0.7*a
    def g(x,y,a): return (0.9+a)*x-(1.1-0.5*a)*y+1.3*(1+a)*x*y+0.6*x*x-0.8*np.sin(1+a)*y*y
    return lam,g
def D(xi,a,lam,g,x0,y0):
    f=lambda s,w:[-(lam(a)+g(np.exp(s),np.exp(w[0]),a))]
    r=solve_ivp(f,(np.log(xi),np.log(x0)),[np.log(y0)],rtol=1e-12,atol=1e-13,method='DOP853'); return r.y[0,-1]
def Dinv(lny,a,lam,g,x0,y0):
    # reversed: start on x=x0 at y, follow backward to y=y0 ; use w=ln y as independent variable: ds/dw=-1/(lam+g)
    f=lambda w,s:[-1/(lam(a)+g(np.exp(s[0]),np.exp(w),a))]
    r=solve_ivp(f,(lny,np.log(y0)),[np.log(x0)],rtol=1e-12,atol=1e-13,method='DOP853'); return r.y[0,-1]
for lam0,x0,y0 in ((0.4,0.15,0.15),(0.4,0.05,0.05),(1.0,0.35,0.35),(2.7,0.35,0.35)):
    lam,g=make(lam0)
    print('lambda0=',lam0,'sections',x0,y0)
    for xi in (1e-2,1e-4,1e-8,1e-16,1e-32,1e-64):
        l0=D(xi,0,lam,g,x0,y0); h=1e-4
        d1=(D(xi*np.exp(h),0,lam,g,x0,y0)-D(xi*np.exp(-h),0,lam,g,x0,y0))/(2*h)
        dal=(D(xi,h,lam,g,x0,y0)-D(xi,-h,lam,g,x0,y0))/(2*h)
        lny=np.log(xi)
        i0=Dinv(lny,0,lam,g,x0,y0)
        i1=(Dinv(lny+h,0,lam,g,x0,y0)-Dinv(lny-h,0,lam,g,x0,y0))/(2*h)
        ia=(Dinv(lny,h,lam,g,x0,y0)-Dinv(lny,-h,lam,g,x0,y0))/(2*h)
        rt=Dinv(l0,0,lam,g,x0,y0)-np.log(xi)
        print("  x=%.0e D/x^lam=%.5f xD'/(lam D)=%.5f d_al lnD/|ln x|=%.4f | inverse: D^-1/y^(1/lam)=%.5f  y(D^-1)'lam/D^-1=%.5f d_al lnD^-1/|ln y|=%.4f (roundtrip %.1e)"%(xi,np.exp(l0-lam0*np.log(xi)),d1/lam0,dal/abs(np.log(xi)),np.exp(i0-lny/lam0),i1*lam0,ia/abs(lny),rt))
