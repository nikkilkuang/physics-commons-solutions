"""Propose a Poisson functional conditioned on two explicit binary flag sections."""
import argparse
from functools import lru_cache
import json

import numpy as np
from scipy.optimize import linprog, minimize_scalar

from flag_residuals import DATA,sigma
from spectral_bound import rel, Z5, X5, X4, CONST1, CONST2


def fixed(flag,du):
    q,t,x=flag
    es=np.exp(-t)
    values=[m*m*q for m in range(1,4)]+[q*((m+n*x)**2+n*n*es) for n in range(1,4) for m in range(-5,6)]
    area=q*np.sqrt(es)
    return [(du,np.array(values),np.ones(len(values))), (du+2,area*np.arange(1,6),np.array([sigma(i) for i in range(1,6)]))]


def coefficients(n,obj,witness,shortest,swapped=False,both=False):
    # At each eligible KZ cell the marked primal q bounds ALL primal lengths.
    const=CONST2/(X5*X4) if obj=='E3' else Z5*(CONST1+np.pi*CONST2/(15*X4))/X5
    _,_,c=rel((n,n),np.array([1.]),0,obj)
    c=c.copy()
    for oriented,pin in enumerate(witness):
        for s,v,wt in fixed(pin,oriented^int(swapped)):
            scale=np.pi if s<2 else 2*np.pi
            w=(wt if s<2 else wt/v)*np.exp(-scale*v)
            a0,f0,_=rel((n,n),v,s,obj)
            const+=float(w@f0);c-=w@a0
    minv=[1.0039]*2
    minv[int(swapped)]=max(minv[int(swapped)],shortest)
    if both:minv[1-int(swapped)]=max(minv[1-int(swapped)],shortest)
    mins=[np.floor(1024*np.pi*q)/1024 for q in minv]+[np.floor(1024*2*np.pi*max(1.00195,q*np.sqrt(3)/2))/1024 for q in minv]
    def cons(x,s):
        a,f,_=rel((n,n),x/(np.pi if s<2 else 2*np.pi),s,obj)
        fac=np.maximum(1,np.max(abs(a),axis=1))
        return a/fac[:,None],(f-.018/(1+x))/fac-8e-9
    xmax=4*n+20
    pts=[np.unique(np.hstack([np.arange(l,xmax,.10),xmax,np.geomspace(xmax+1,1100.,22)])) for l in mins]
    for it in range(20):
        cs=[cons(x,s) for s,x in enumerate(pts)]
        res=linprog(-c,A_ub=np.vstack([z[0] for z in cs]),b_ub=np.hstack([z[1] for z in cs]),
                    bounds=(None,None),method='highs',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
        if not res.success:raise ArithmeticError(res.message)
        co=res.x;added=0
        for s,l in enumerate(mins):
            x=np.hstack([np.arange(l,xmax,.017),xmax])
            def delta(v):
                a,f=cons(v,s);return f-a@co
            ds=delta(x);new=[]
            for i in np.flatnonzero((ds[1:-1]<ds[:-2])&(ds[1:-1]<=ds[2:]))+1:
                g=minimize_scalar(lambda y:delta(np.array([y]))[0],bounds=(x[i-1],x[i+1]),method='bounded')
                if g.fun<-2e-10:new.append(g.x)
            pts[s]=np.unique(np.hstack([pts[s],new]));added+=len(new)
        if not added:break
    return dict(objective=obj,degree=n,coefficients=co.tolist(),lp_bound=const-res.fun,
                starts=mins,threshold=shortest,witness=witness,swapped=swapped,both=both,passes=it+1)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--objective',required=True);ap.add_argument('--degree',type=int,default=11)
    ap.add_argument('--shortest',type=float,default=1.25);ap.add_argument('--swapped',action='store_true');ap.add_argument('--both',action='store_true')
    ap.add_argument('--witness',type=float,nargs=6,default=[1.48,.20,.48,1.36,.265,.49]);ap.add_argument('--out',required=True)
    a=ap.parse_args()
    r=coefficients(a.degree,a.objective,[a.witness[:3],a.witness[3:]],a.shortest,a.swapped,a.both)
    (DATA/a.out).write_text(json.dumps(r,indent=2)+'\n')
    print(r['lp_bound'],r['starts'],r['passes'])
