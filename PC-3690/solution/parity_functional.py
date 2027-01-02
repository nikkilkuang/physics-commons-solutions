"""Propose rank-five Poisson bounds after marking the coset of a shortest vector."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize_scalar

from spectral_bound import DATA, CONST1, CONST2, X4, X5, Z5, laguerres, rel


def rows(x, sector, n, m, orient, objective):
    """Return coefficients and objective residual in a common exponential scale."""
    x = np.asarray(x)
    slot = [orient, orient, 1-orient, 1-orient, 2, 3][sector]
    a, f, _ = rel((n, n), x / (np.pi if slot < 2 else 2*np.pi), slot, objective)
    extra = np.zeros((len(x), m+1))
    if sector == 1:
        damping = np.exp(-.75*x)
        a = a*damping[:, None]
        f = f*damping
        extra = laguerres(x/4, m, 2.5)
    elif sector in (2, 3):
        extra = (1 if sector == 3 else -1)*laguerres(x, m, 2.5)*(-1.)**np.arange(m+1)
    return np.column_stack([a, extra]), f


def propose(objective, n, m, orient, q, qlow, other, out=None, margin=.018):
    # All interval conditions are verified separately before use.
    L=[qlow,other]
    if orient:L.reverse()
    lower=np.array([np.pi*qlow, 3*np.pi*qlow, np.pi*other, np.pi*other]+
                   [2*np.pi*max(513/512,np.sqrt(3)*r/2) for r in L])
    lower=np.floor(1024*lower)/1024
    _,_,c0=rel((n,n),np.array([1.]),0,objective)
    c=np.r_[c0, (-1.)**np.arange(m+1)/2]
    const=CONST2/(X4*X5) if objective=='E3' else Z5*(CONST1+np.pi*CONST2/(15*X4))/X5
    for j in range(1,6):
        x=np.array([np.pi*j*j*q])
        s=j%2
        a,f=rows(x,s,n,m,orient,objective)
        w=np.exp(-x[0]*(.25 if s else 1.))
        const+=w*f[0];c-=w*a[0]
    limit=4*max(n,4*m)+28
    def constraints(x,s):
        a,f=rows(x,s,n,m,orient,objective)
        scale=np.maximum(1,np.max(abs(a),axis=1))
        # The marked sector is scaled by exp(-x/4).
        small=(.25 if s==1 else 1)
        return a/scale[:,None],(f-margin/(1+x*small))/scale-8e-9
    pts=[np.unique(np.r_[np.arange(v,limit,.24),limit,np.geomspace(limit+1.,1300.,24)]) for v in lower]
    for iteration in range(15):
        part=[constraints(x,i) for i,x in enumerate(pts)]
        res=linprog(-c,A_ub=np.vstack([z[0] for z in part]),b_ub=np.hstack([z[1] for z in part]),
                    bounds=(None,None),method='highs',options=dict(primal_feasibility_tolerance=1e-10,
                                                                  dual_feasibility_tolerance=1e-10))
        if not res.success:raise ArithmeticError(res.message)
        new_count=0
        for s,l in enumerate(lower):
            x=np.r_[np.arange(l,limit,.047),limit]
            def delta(xx):
                a,f=constraints(xx,s)
                return f-a@res.x
            v=delta(x);fresh=[]
            for k in np.flatnonzero((v[1:-1]<=v[2:])&(v[1:-1]<v[:-2])&(v[1:-1]<2e-5))+1:
                optimum=minimize_scalar(lambda z:delta(np.array([z]))[0],bounds=(x[k-1],x[k+1]),method='bounded')
                if optimum.fun < -5e-10:fresh.append(optimum.x)
            pts[s]=np.unique(np.r_[pts[s],fresh]);new_count+=len(fresh)
        if new_count==0:break
    data=dict(objective=objective,degree=n,marked_degree=m,orientation=orient,q=q,qlow=qlow,
              opposite_lower=other,lower=lower.tolist(),lp_bound=float(const-res.fun),
              coefficients=res.x.tolist(),iterations=iteration+1,margin=margin)
    if out:Path(out).write_text(json.dumps(data,indent=2)+'\n')
    return data


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--objective',default='Wilson');p.add_argument('--degree',type=int,default=11)
    p.add_argument('--marked-degree',type=int,default=7);p.add_argument('--orientation',type=int,default=0)
    p.add_argument('--q',type=float,nargs='+',default=[1.,1.15,1.3,1.45])
    p.add_argument('--other',type=float,default=(513/512)**2);p.add_argument('--paired',action='store_true')
    p.add_argument('--out',type=Path,required=True);p.add_argument('--margin',type=float,default=.018)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    for q in a.q:
        f=a.out/f'{a.objective}_{a.orientation}_{a.degree}_{a.marked_degree}_{q:.4f}.json'
        try:
            r=propose(a.objective,a.degree,a.marked_degree,a.orientation,q,q-.002,
                      q-.002 if a.paired else a.other,f,a.margin)
            print(q,r['lp_bound'],r['iterations'],flush=True)
        except ArithmeticError as exc:print(q,str(exc),flush=True)
