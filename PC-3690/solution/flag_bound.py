"""Conditional LP with a primitive vector and its rank-four projection."""
import argparse,json
from math import pi
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from spectral_bound import rel,sj,laguerres,DATA,CONST1,CONST2,Z5,X4,X5

def matrices(q,n=7,m=7,orientation=0):
    # Each row bounds a combination of the dimension-five and dimension-four identities.
    svec=orientation;sdual=1-orientation;sply=2+orientation;sdply=3-orientation
    h=np.arange(1,m+1,2)
    n5=2*(n+1);n4=m+1;z4=n4+len(h)
    c5=rel((n,n),np.array([1.]),0)[2]
    base=Z5/X5*(CONST1+pi/(15*X4)*CONST2)
    def spectral(r,slot):
        a,b,_=rel((n,n),r,slot)
        x=(pi if slot<2 else 2*pi)*r
        w=np.exp(-x)/(1 if slot<2 else r)
        return np.column_stack([a,b])*w[:,None]
    ks=np.arange(1,4)**2*q
    fixed=spectral(ks,svec).sum(axis=0)
    obj=np.hstack([c5-fixed[:-1],-((np.arange(n4)%2).astype(float)),.5-pi/12*(1+h)])
    constant=base+fixed[-1]
    mats=[];rhs=[]
    def add(ab,aux):
        a=np.column_stack([ab[:,:-1],aux])
        norm=np.maximum(np.max(abs(a),axis=1),1.e-220)
        mats.append(a/norm[:,None]);rhs.append(ab[:,-1]/norm)
    # The preceding unrestricted certificate supplies these two lower cutoffs.
    lo=[max(1.009,q),max(.995,q)]
    for s in range(4):
        low=lo[s] if s<2 else np.sqrt(3)/2*lo[s-2]
        r=np.hstack([np.arange(low,12,.033),np.geomspace(12.02,120.,45)])
        a,b,_=rel((n,n),r,s)
        add(np.column_stack([a,b]),np.zeros((len(r),z4)))
    # Projected primitive/vector measures, with all imprimitive multiples.
    pq=q**.25;pa=q**.375
    for s in range(2):
        rl=.75*q**1.25 if s==0 else lo[sdual]/pq
        R=np.hstack([np.arange(rl,12,.045),np.geomspace(12.1,95.,43)])
        x=pi*R;wei=np.exp(-x)
        vc=laguerres(x,m,2)*(1 if s==0 else -(-1.)**np.arange(n4))
        vcc=np.column_stack([vc,np.tile(.5/x[:,None],(1,len(h)))])*wei[:,None]
        if s:
            orig=spectral(pq*R,sdual);add(orig,vcc)
        else:
            pp=spectral(pa*np.sqrt(R),sply)
            for t in np.linspace(0,.5,13):
                orig=pp.copy()
                for k in range(-2,3):
                    orig+=spectral(R/pq+q*(t+k)**2,svec)
                ok=R/pq+q*t*t>=q-1.e-12
                add(orig[ok],vcc[ok])
    # The orthogonal rank-four dual sublattice supplies entire binary sublattices.
    rl=np.sqrt(3)/2*max(.75*q**1.25,lo[sdual]/pq)
    R=np.hstack([np.arange(rl,9,.035),np.geomspace(9.02,48.,35)])
    x=2*pi*R
    pc=np.column_stack([np.zeros((len(R),n4)),laguerres(x,m,2)[:,h]])*(np.exp(-x)/R)[:,None]
    add(spectral(pq*R,sdply),pc)
    return np.vstack(mats),np.hstack(rhs),obj,constant

def run(q,n,m,orientation=0):
    a,b,c,k=matrices(q,n,m,orientation)
    result=linprog(-c,A_ub=a,b_ub=b-1e-8,bounds=(None,None),method='highs',
                   options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
    if not result.success:return result.message,None
    return k-result.fun,result.x.tolist()

if __name__=='__main__':
    import sys
    for q in [1.,1.12,1.24,1.31,1.36,1.42,1.47,1.516,1.59,1.7]:
        for o in (0,1):
            z,v=run(q,7,7,o)
            print(q,o,z,flush=True)
