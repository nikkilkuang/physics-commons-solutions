"""Propose Poisson functionals conditional on a known short vector."""
import argparse
import json
import numpy as np
from scipy.optimize import linprog

from spectral_bound import DATA, rel, X4, X5, Z5, CONST1, CONST2


def search(obj,degree,orientation,q,pair=False):
    c0=[1.009,.995] if obj=='Wilson' else [.989,1.012]
    lo=[max(q-.0125,x) if (pair or i==orientation) else x for i,x in enumerate(c0)]
    lo+=list(np.sqrt(3)/2*np.array(lo))
    base=Z5/X5*(CONST1+np.pi/(15*X4)*CONST2) if obj=='Wilson' else CONST2/(X4*X5)
    mats=[];rhs=[]
    for s in range(4):
        weight=np.pi if s<2 else 2*np.pi
        r=np.unique(np.hstack([np.linspace(lo[s]-.008,4,481),np.linspace(4.01,20,321),
                               np.geomspace(20.02,240,150)]))
        a,f,c=rel((degree,degree),r,s,obj)
        scale=np.maximum(1,np.max(np.abs(a),axis=1))
        mats.append(a/scale[:,None])
        rhs.append((f-.04/(1+weight*r))/scale-3e-9)
    # One primitive vector contributes all its integer multiples. Use the first three.
    lens=q*np.arange(1,4,dtype=float)**2
    aq,fq,_=rel((degree,degree),lens,orientation,obj)
    weights=np.exp(-np.pi*lens)
    c=c-weights@aq
    base+=weights@fq
    ans=linprog(-c,A_ub=np.vstack(mats),b_ub=np.hstack(rhs),bounds=(None,None),method='highs',
                options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
    if not ans.success:return None
    return dict(objective=obj,degree=degree,orientation=orientation,q=q,paired=pair,
                proposal=base-ans.fun,coefficients=ans.x.tolist(),lower=lo)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--degree',type=int,default=11)
    a=ap.parse_args();data=[]
    for obj in ['Wilson','E3']:
        for paired,qs in [(False,[1.,1.04,1.08,1.12]),(True,[1.15,1.22,1.30,1.36,1.42,1.46,1.50,1.57])]:
            for q in qs:
                for orientation in (0,1):
                    r=search(obj,a.degree,orientation,q,paired)
                    if r:data.append(r)
                    print(obj,paired,q,orientation,None if not r else r['proposal'],flush=True)
    (DATA/f'conditional_short_{a.degree}.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
