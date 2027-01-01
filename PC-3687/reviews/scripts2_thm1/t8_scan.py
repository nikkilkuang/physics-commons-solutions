"""number of real zeros of N_I(.,t) in I_k(t)=(sigma_k,sigma_{k+1}) for t in [-1,-1/2]; also on s<=0"""
import numpy as np, sys, time
from mylib import *
t0=time.time(); setprec(90)
def NAl(s,t): return Q.hypgeom_2f1(-s,-t,1-s-t,regularized=True)
def NBl(s,t): return acb(3)/4*Q.hypgeom_2f1(1-s,1-t,2-s-t,regularized=True)
def nA(s,t): s=acb(s);t=acb(t); return float((NAl(s,t)*norm_factor(s,t)).real.mid())
def nI(s,t): s=acb(s);t=acb(t); return float((NI_lib(s,t)*norm_factor(s,t)).real.mid())
def zero_near(f,c,w=0.3):
    xs=np.linspace(c-w,c+w,13); v=[f(x) for x in xs]
    r=[i for i in range(12) if v[i]*v[i+1]<0]
    if len(r)!=1: return None
    a,b=xs[r[0]],xs[r[0]+1]; fa=v[r[0]]
    for _ in range(40):
        m=0.5*(a+b);fm=f(m)
        if fa*fm<=0:b=m
        else:a=m;fa=fm
    return 0.5*(a+b)
ks=[int(x) for x in sys.argv[1:]]
ts=np.linspace(-0.995,-0.5,100)
for k in ks:
    row=[]
    for t in ts:
        a=zero_near(lambda s:nA(s,t),k-t); b=zero_near(lambda s:nA(s,t),k+1-t)
        if a is None or b is None: row.append(-1); continue
        d=b-a
        x=np.concatenate([a+d*np.geomspace(1e-9,0.03,10),np.linspace(a+0.04*d,b-0.04*d,60),b-d*np.geomspace(0.03,1e-9,10)])
        v=np.array([nI(s,t) for s in x]); row.append(int((v[:-1]*v[1:]<0).sum()))
    ch=[(round(ts[i],4),row[i],row[i+1]) for i in range(len(row)-1) if row[i]!=row[i+1]]
    print("k=%2d: zeros in I_k at t=-0.995: %d, at t=-1/2: %d; changes (t, before, after): %s   [%.0fs]"%(k,row[0],row[-1],ch,time.time()-t0),flush=True)
