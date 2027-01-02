"""Numerical contour and angular-majorant selection for the local D comparison."""
import argparse
from functools import lru_cache
import json
from math import comb
import numpy as np
from scipy.special import erfc, expn
from scipy.optimize import linprog

from flat_support import DATA

TABLE=json.loads((DATA/'radial_mass.json').read_text())
XS=np.exp(np.linspace(np.log(.026),np.log(2.5),730))
TWO=float(np.pi**-2*np.pi**2/90)
from certify import X4,X5
SCALE=float(1/(X4*X5))

@lru_cache(None)
def values(ob,p):
    result=np.zeros(len(XS))
    for side,name in enumerate(('D5','D5dual')):
        du=bool(side)!=(ob==2)
        table=TABLE[name]
        a=np.asarray(table['table'][p-1],dtype=float)
        scale=table['det']**(-p/5)
        q=XS[:,None]*scale*a[None,:,0]
        x=np.pi*q if p==1 else 2*np.pi*np.sqrt(q)
        e=np.exp(-x)
        if p==1:
            v=e/x
            z=(e+.5*np.sqrt(np.pi/x)*erfc(np.sqrt(x)))/x
            y=(z+v/4 if du else v+z/4)
        else:y=2/np.sqrt(q)*(e/x*(1+3/x+6/x**2+6/x**3) if du else expn(2,x))
        result+=np.sum(y*a[None,:,1],axis=1)*SCALE
    return result

def masses(z,ob,p,bins=18):
    bp=np.sqrt(p*(5-p)/5)
    t=np.linspace(-bp,bp,bins+1)
    mids=(t[:-1]+t[1:])/2
    span=t[1]-t[0]
    near=np.minimum(t[:-1]*z.real,t[1:]*z.real)
    cos=np.cos(np.maximum(abs(t[:-1]*z.imag),abs(t[1:]*z.imag)))
    c=np.exp(near)*cos
    if c.min()<=XS[0]:return np.inf
    y=np.interp(c,XS,values(ob,p))
    x=np.vstack([np.ones(bins),mids,t[:-1]*t[1:]])
    # Bound the expectation by majorizing cell values with a quadratic.
    # For the numerical trial the first two moment intervals are relaxed.
    var=p*(5-p)/20
    A=np.vstack([mids,-mids,t[:-1]**2,-t[:-1]**2]);b=[span/2,span/2,var+2*bp*span,-var+2*bp*span]
    return -linprog(-y,A_ub=A,b_ub=b,A_eq=np.ones((1,bins)),b_eq=[1.],bounds=(0,None),method='highs').fun

def contour(a,b,r,ob,n=8,k=28):
    th=(np.arange(k)+.5)*np.pi/(2*k)
    z=a*np.cos(th)+1j*b*np.sin(th)
    dz=abs(-a*np.sin(th)+1j*b*np.cos(th))
    mass=np.array([sum(masses(v,ob,p) for p in (1,2)) for v in z])
    # Squares of the absolute inverse-kernel weights differ on the two half planes.
    out=0.
    for s in [-1,1]:
        g=s*r/z
        out+=np.mean(dz*mass/abs(z)**(n+2)*abs(n+1-n*g)/abs(1-g)**2)*r**(n-1)/2
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--radius',type=float,default=.4)
    args=parser.parse_args()
    for a in (1.25,1.5,1.75,2.,2.25):
        for b in (1.12,1.20,1.27,1.33,1.36):
            print(a,b,contour(a,b,args.radius,0),flush=True)
