"""Own checks of Sec. 6.6: limit formula for S*_K, Kerr membranes, finite-Omega1 rings against limit strings, merger extrapolation."""
import json,numpy as np
from sstar_own import *
from scipy.optimize import brentq,least_squares,minimize_scalar
from scipy.interpolate import CubicSpline
D='scratch/review5/solution/data/'
# 1. S*_K -> pi (D^2-J2^2)/D for D=E-J1 -> infinity at fixed J2/D
print('S*_K/(pi(D^2-J2^2)/D)-1:',[(d,b,'%.1e'%(sstar(d*(1-b),50*d*d,b*d)[0]/(pi*(d*d-(b*d)**2)/d)-1)) for d in (1e2,1e4,1e6) for b in (0.,.3,.7)])
# 2. membranes: limits of my own Kerr-AdS formulas a->1 at fixed r,b; e=Omega1-1
def mem_num(r,b,h=1e-6):
    a=1-h; E,J1,J2,S,T,O1,O2=hole(r,a,b); e=O1-1; return 2*pi*T,O2,e*S,e*e*J1,e*J2,e*(E-J1)
def mem(r,b): q=r*r+b*b; X=1-b*b; return r+r*(1+r*r)/q-1/r,b*(1+r*r)/q,pi*pi*q*(1-r*r)/(4*r*X),pi*q*(1-r*r)**2/(16*r*r*X),pi*b*(1+r*r)*q*(1-r*r)/(8*r*r*X*X)
for r,b in ((.4,.0),(.5,.3),(.45,.45)):
    n,m=mem_num(r,b),mem(r,b); k,O2,S,f,J=m; DD=2*f+k*S/(2*pi)+O2*J; print('membrane r=%.2f b=%.2f: numerical a->1 vs formulas'%(r,b),np.array(n[:5])/np.where(np.array(m)==0,1,m),' D:',n[5]/DD,' ratio',S*DD/(pi*(DD**2-J*J)),2*r/(1+r*r))
# 3. kappa_max(Omega2) of the membranes and value at kappa=0
for O2 in (1.05,1.1,1.15,1.2,1.22,1.2247,1.25,1.3):
    rm=O2-np.sqrt(O2*O2-1); bs=lambda r,sg:2*O2*r*r/((1+r*r)+sg*np.sqrt(max((1+r*r)**2-4*O2*O2*r*r,0))); out=[]
    for sg in (1,-1):
        g=np.linspace(.01,rm,20001); k=np.array([mem(r,bs(r,sg))[0] if bs(r,sg)<1 else np.nan for r in g]); i=np.nanargmax(k); z=np.where((k[:-1]*k[1:]<0))[0]; out.append('branch b%s: kappa_max %.4f at r=%.3f (ratio %.3f); kappa=0 at r=%s (ratio %s)'%('-' if sg>0 else '+',k[i],g[i],2*g[i]/(1+g[i]**2),np.round(g[z],3),np.round(2*g[z]/(1+g[z]**2),3)))
    print('O2=%.4f r_max=%.4f '%(O2,rm),' | '.join(out))
