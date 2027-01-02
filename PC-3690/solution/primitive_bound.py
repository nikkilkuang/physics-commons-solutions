"""Propose lower functionals after grouping all multiples of each primitive object."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize_scalar

from flat_support import DATA
from spectral_bound import rel, Z5, X5, X4, CONST1, CONST2
from flag_residuals import sigma


def constraints(x,slot,n,obj):
    def raw(t):
        return rel((n,n),t/(np.pi if slot<2 else 2*np.pi),slot,obj)[:2]
    a,v=raw(x)
    for m in range(2,16):
        h=m*m if slot<2 else m
        weight=1. if slot<2 else sigma(m)/m
        keep=(h-1)*x < 120.
        if not np.any(keep):break
        z=x[keep]
        c,f=raw(h*z)
        w=weight*np.exp(-(h-1)*z)
        a[keep]+=w[:,None]*c;v[keep]+=w*f
    s=np.maximum(1,np.max(abs(a),axis=1))
    return a/s[:,None],(v-.015/(1+x))/s-2e-9


def propose(n,obj,starts):
    xmax=4*n+20
    pts=[np.unique(np.hstack([np.arange(l,xmax,.09),xmax,np.geomspace(xmax+1,1e3,26)])) for l in starts]
    _,_,c=rel((n,n),np.array([1.]),0,obj)
    for it in range(25):
        v=[constraints(p,s,n,obj) for s,p in enumerate(pts)]
        res=linprog(-c,A_ub=np.vstack([t[0] for t in v]),b_ub=np.hstack([t[1] for t in v]),
                    bounds=(None,None),method='highs',options={'dual_feasibility_tolerance':1e-10,'primal_feasibility_tolerance':1e-10})
        if not res.success:raise ArithmeticError(res.message)
        co=res.x;fails=0
        for s,l in enumerate(starts):
            x=np.hstack([np.arange(l,xmax,.022),xmax])
            def fun(g):
                a,f=constraints(g,s,n,obj)
                return f-a@co
            delta=fun(x);new=[]
            for i in np.flatnonzero((delta[1:-1]<delta[:-2])&(delta[1:-1]<=delta[2:]))+1:
                out=minimize_scalar(lambda g:fun(np.array([g]))[0],bounds=(x[i-1],x[i+1]),method='bounded')
                if out.fun<-2e-10:new.append(out.x)
            pts[s]=np.unique(np.hstack([pts[s],new]));fails+=len(new)
        if not fails:break
    const=CONST2/(X5*X4) if obj=='E3' else Z5*(CONST1+np.pi*CONST2/(15*X4))/X5
    return dict(objective=obj,degree=n,coefficients=co.tolist(),lp_bound=const-res.fun,
                passes=it+1,certified_starts=list(starts))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--degree',type=int,default=15);ap.add_argument('--objective',choices=['E3','Wilson'],required=True)
    a=ap.parse_args();start=[3.15,3.15,6.29,6.29]
    out=propose(a.degree,a.objective,start);print(out['lp_bound'],out['passes'],flush=True)
    (DATA/f'primitive_{a.objective}_{a.degree}.json').write_text(json.dumps(out,indent=2)+'\n')
