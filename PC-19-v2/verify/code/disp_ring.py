"""Displaced-ring branch: circle-symmetric (K=1) solutions of the coupling family bifurcating from the exact M=8 ring family where the
ring lies on the dual circle O (c<0) and the second cos(psi) mode vanishes.  Gauge: the interior critical circle sits at zeta=0.
usage: disp_ring.py OUT.pkl sign tmax [level]"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle
_a=sys.argv; sys.argv=['x']
from ddwedge import *
from ring_modes import Ring
from ring_modes1d import Bead
sys.argv=_a
def drow(D,S0,C0,f,d):
    v=np.zeros(3*D.nb); i=int(D.which(np.array([float(S0)]))[0]); b=D.pb(i,np.array([float(S0)]),np.array([float(C0)]))[d,0]; v[f*D.nb+D.off[i]:f*D.nb+D.off[i+1]]=b; return v
def cstar(lo=-0.14,hi=-0.09):
    f=lambda c: Bead(c,34).smin(1.0,3)[1]
    from scipy.optimize import minimize_scalar
    r=minimize_scalar(f,bounds=(lo,hi),method='bounded',options=dict(xatol=1e-9)); return r.x,r.fun
if __name__=='__main__':
    print([ (round(c,3),['%.1e'%v for v in Bead(c,34).smin(1.0,3)]) for c in (-0.09,-0.095,-0.1,-0.105,-0.11,-0.115,-0.12)],flush=True)
    c0,s=cstar(); print('c*',c0,'phi_O',2*c0,'smin2 %.1e'%s,flush=True)
