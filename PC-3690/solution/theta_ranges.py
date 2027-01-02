"""Bound the needed vector theta moments on the rank-five comparison sublevels."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
from math import comb

import numpy as np
from scipy.optimize import linprog
from flint import arb, ctx
from ambient import bounds
from check_axis_functional import Radial, combination
from certify import PI, X2, X4, X5, XI2DER, CFP
from geodesic_verify import tail_sign
from spectral_bound import laguerres, rational_lag, rel, CONST1,CONST2,X4 as FX4,X5 as FX5,Z5
from verify_spectral import A


def propose(obj,order,degree,qs):
    target=26.231529092 if obj=='Wilson' else 68.831070127
    base=Z5/FX5*(CONST1+np.pi*CONST2/(15*FX4)) if obj=='Wilson' else CONST2/(FX4*FX5)
    rhs=rel((degree,degree),np.array([1.]),0,obj)[2]
    lower=[np.pi*v for v in qs]+[2*np.pi*max(513/512,np.sqrt(3)*v/2) for v in qs]
    rows=[];goals=[];xxs=[]
    for scale in [.045,.018]:
        rows=[];goals=[]
        for s,low in enumerate(lower):
            x=np.unique(np.r_[np.arange(low-1e-7,6*degree+45,scale),np.geomspace(6*degree+45,760,75)])
            a,f,_=rel((degree,degree),x/((1+s//2)*np.pi),s,obj)
            M=np.column_stack([a,-f])
            vv=2*laguerres(x,order,2.5) if s==0 else np.zeros((len(x),order+1))
            sc=np.maximum(1.,np.max(abs(M),axis=1))
            rows.append(M/sc[:,None]);goals.append((vv/sc[:,None],.01/((1+x)*sc)+5.e-9))
        # Require growing positive-degree coefficients at the beginning of the
        # infinite bin. Sampling several large abscissae alone need not ensure this.
        pol=[];vv=[]
        shift=64
        for s in range(4):
            polys=[rational_lag(k,F(5,2) if s<2 else F(3)) for k in range(degree+1)]
            for h in range(1,degree+1):
                coeff=np.array([float(sum(v*comb(j,h)*shift**(j-h) for j,v in enumerate(P) if j>=h)) for P in polys])
                signed=coeff*(1 if not s%2 else -(-1.)**np.arange(degree+1))
                row=np.r_[signed,np.zeros(degree+1),0.] if s<2 else np.r_[np.zeros(degree+1),signed,0.]
                v=2*coeff[:order+1] if s==0 else np.zeros(order+1)
                sc=max(1e-30,np.max(abs(row)))
                pol.append(row/sc);vv.append(v/sc)
        rows.append(np.stack(pol));goals.append((np.stack(vv),np.full(len(vv),4e-9)))
        mat=np.vstack(rows);co=np.r_[rhs,base-target];out=[]
        for i in range(order+1):
            entry=[]
            for sig in [1,-1]:
                v=np.concatenate([sig*vv[:,i]-dd for vv,dd in goals])
                ans=linprog(-co,A_ub=mat,b_ub=v,bounds=[(None,None)]*(len(co)-1)+[(0.,None)],method='highs',options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
                if not ans.success:raise ArithmeticError(ans.message)
                entry.append(dict(index=i,sign=sig,estimate=sig+co@ans.x,coef=ans.x.tolist()))
            out.append(entry)
        try:
            ranges=[[one(obj,degree,qs,r) for r in e] for e in out]
            return dict(rows=out,ranges=[[a,-b] for a,b in ranges],objective=obj,degree=degree,qs=qs)
        except ArithmeticError as e:print('sign retry',e,flush=True)
    return dict(rows=out,objective=obj,degree=degree,qs=qs,unverified=True)


def one(obj,n,qs,z):
    ctx.prec=160
    sig=z['sign'];i=z['index']
    c=[F(str(x)) for x in z['coef']]
    a,b,e=c[:n+1],c[n+1:2*(n+1)],A(c[-1])
    assert e>=0
    cv,cp=((arb(5).zeta()/X5,arb(5).zeta()*PI/(15*X4*X5)) if obj=='Wilson' else (arb(0),1/(X5*X4)))
    B=sig+e*(cv*(-arb(1)/5-CFP)+cp*(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)-arb('26.231529092' if obj=='Wilson' else '68.831070127'))
    B-=sum((A(q) for j,q in enumerate(a) if j%2),arb(0))
    B+=sum((A(q)*(arb(5)/6-PI/6*(1+arb(2*j)/3)) for j,q in enumerate(b) if j%2),arb(0))
    for s in range(4):
        rank=1+s//2
        R=combination(s,[-q for q in a],[-q for q in b],(cv*e,cp*e))
        if s==0:R=R.plus(Radial([2*sig*A(q) for q in rational_lag(i,F(5,2))]))
        floor=A(F(str(qs[s%2])))
        if rank==2:floor=max(arb(513)/512,arb(3).sqrt()*floor/2)
        tail_sign(R,Radial(),arb(0),PI*rank*floor,limits=(0,))
    return bounds(B)[0]


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('objective');p.add_argument('--order',type=int,default=6)
    p.add_argument('--degree',type=int,default=9);p.add_argument('--floor',nargs=2,type=float,default=[75/64]*2)
    p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    v=propose(a.objective,a.order,a.degree,a.floor)
    a.out.write_text(json.dumps(v)+'\n');print(v.get('ranges',[[r['estimate'] for r in e] for e in v['rows']]),flush=True)
