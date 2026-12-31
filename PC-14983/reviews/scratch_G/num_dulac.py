# numerical test of (4.1) in ORIGINAL coordinates for a parameter family, with my own integrator (log coordinates)
import numpy as np
from scipy.integrate import solve_ivp
# field after division: xdot=x, ydot=-y(lam(al)+g(x,y,al)); sections {y=y0}, {x=x0}
def make(lam0):
    lam=lambda a: lam0+0.7*a
    def g(x,y,a): return (0.9+a)*x-(1.1-0.5*a)*y+1.3*(1+a)*x*y+0.6*x*x-0.8*np.sin(1+a)*y*y
    def gy(x,y,a): return -(1.1-0.5*a)+1.3*(1+a)*x-1.6*np.sin(1+a)*y
    return lam,g,gy
x0=0.35;y0=0.35
def D(xi,a,lam,g):
    # integrate w=ln y along s=ln x from ln xi to ln x0 ; dw/ds=-(lam+g)
    f=lambda s,w:[-(lam(a)+g(np.exp(s),np.exp(w[0]),a))]
    r=solve_ivp(f,(np.log(xi),np.log(x0)),[np.log(y0)],rtol=1e-12,atol=1e-13,method='DOP853')
    return r.y[0,-1]   # ln D
for lam0 in (0.4,1.0,2.0,2.7):
    lam,g,gy=make(lam0)
    rows=[]
    for xi in (1e-1,1e-2,1e-4,1e-8,1e-16,1e-32,1e-64):
        l0=D(xi,0,lam,g)
        h=1e-4
        dlnD_dlnx=(D(xi*np.exp(h),0,lam,g)-D(xi*np.exp(-h),0,lam,g))/(2*h)
        dal=(D(xi,h,lam,g)-D(xi,-h,lam,g))/(2*h)
        rows.append((xi, np.exp(l0-lam0*np.log(xi)), dlnD_dlnx/lam0, dal/abs(np.log(xi)), dal/abs(np.log(xi))+0.7))
    print('lambda0=',lam0)
    for r in rows: print('  x=%.0e  D/x^lam=%.6f   x D\'/(lam D)=%.6f   d_al lnD/|ln x|=%.5f'%r[:4])
