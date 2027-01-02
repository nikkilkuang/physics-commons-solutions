"""Linear lower bounds from Poisson on vectors and the binary theta integral."""
import argparse,json
from fractions import Fraction
from math import pi,factorial,prod
from pathlib import Path
import numpy as np
from scipy import special
from scipy.optimize import linprog
from ewald import X5,X4,Z5,CONST1,CONST2
from planespace import DATA

def sj(v,x):
    # e^x J_v(x); asymptotic evaluation only in the proposal LP.
    x=np.asarray(x)
    if v==1:return 1/x
    if v==4:return (1+3/x+6/x**2+6/x**3)/x
    if v==1.5:return (1+.5*(np.pi/x)**.5*special.erfcx(np.sqrt(x)))/x
    if v==2.5:return (1+1.5*sj(1.5,x))/x
    z=np.zeros_like(x);mask=x<600
    z[mask]=np.exp(x[mask])*special.expn(1-v,x[mask])
    # Repeated integration by parts, through the indicated asymptotic order.
    y=x[~mask];r=np.ones_like(y);p=1
    for j in range(1,10):
        p*=v-j;r+=p/y**j
    z[~mask]=r/y
    return z

def laguerres(x,n,d):
    return np.column_stack([special.eval_genlaguerre(j,d-1,2*x)/special.binom(j+d-1,j) for j in range(n+1)])

def rel(deg,r,slot,objective="Wilson"):
    nv,np_=deg
    ev=(-1.)**np.arange(nv+1);ep=(-1.)**np.arange(np_+1)
    bv=(ev-1)/2
    bp=(1-ep)*(5/12-pi/12*(1+2*np.arange(np_+1)/3))
    c1,c2=(Z5/X5,Z5*pi/(15*X4*X5)) if objective=="Wilson" else (0.,1/(X4*X5))
    if slot<2:
        x=pi*r
        j1=sj(1,x);j15=sj(1.5,x)
        av=laguerres(x,nv,2.5)*(1 if slot==0 else -ev)
        aj=(j1[:,None]-ep*j15[:,None])/2 if slot==0 else (j15[:,None]-ep*j1[:,None])/2
        f=(c1*sj(2.5,x)+c2*(j1-j15/4) if slot==0 else c1*sj(0,x)+c2*(j15-j1/4))
    else:
        x=2*pi*r
        av=np.zeros((len(x),nv+1))
        aj=laguerres(x,np_,3)*(1 if slot==2 else -ep)
        f=2*c2*sj(-1 if slot==2 else 4,x)
    return np.column_stack([av,aj]),f,np.hstack([bv,bp])

def search(n,lower,out=None,objective="Wilson",margin=0.):
    deg=(n,n)
    mats=[];vals=[]
    for slot in range(4):
        r=np.concatenate([np.linspace(lower[slot],4,601),np.linspace(4.01,20,501),np.geomspace(20.02,300,201)])
        a,f,c=rel(deg,r,slot,objective)
        f-=margin/(1+r*(pi if slot<2 else 2*pi))
        # Very large x is only needed to control polynomial signs.
        scale=np.maximum(1,np.max(abs(a),axis=1))
        mats.append(a/scale[:,None]);vals.append(f/scale)
    a=np.vstack(mats);f=np.hstack(vals)
    # Row scaling eliminates large monomials, all columns are dimensionless.
    res=linprog(-c,A_ub=a,b_ub=f,bounds=(None,None),method='highs',options=dict(dual_feasibility_tolerance=1e-9,primal_feasibility_tolerance=1e-9))
    if not res.success:return res.message
    base=Z5/X5*(CONST1+pi/(15*X4)*CONST2) if objective=="Wilson" else CONST2/(X4*X5)
    if out:Path(out).write_text(json.dumps(dict(objective=objective,degree=n,lower=lower,coefficients=res.x.tolist(),lp_bound=base-res.fun),indent=2)+'\n')
    return base-res.fun,max(abs(res.x)),res.x

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--degree',type=int,default=7)
    ap.add_argument('--out',type=Path)
    args=ap.parse_args()
    print(search(args.degree,[.64,.60,.55,.55],args.out))

def rational_lag(n,d):
    den=Fraction(1)
    z=[]
    from math import comb
    for h in range(n+1):
        if h:den*=d+h-1
        z.append(Fraction((-2)**h*comb(n,h))/den)
    return z

def exchange(n,obj,out,lower=None,short=None):
    from scipy.optimize import minimize_scalar
    lower=np.array(lower if lower is not None else [1/256]*4)
    xmax=4*n+20.
    points=[np.unique(np.hstack([np.geomspace(lo,min(1,lo) if lo>1 else 1,45),np.arange(max(lo,1),xmax,.12),xmax,np.geomspace(xmax+1,1e3,25)])) for lo in lower]
    def constraints(x,s):
        a,f,c=rel((n,n),x/(pi if s<2 else 2*pi),s,obj)
        sc=np.maximum(1,np.max(abs(a),axis=1))
        return a/sc[:,None],(f-.04/(1+x))/sc-5e-9,c
    correction=0.
    fixed=0.
    if short is not None:
        slot,q=short
        radii=q*np.arange(1,4,dtype=float)**2
        a0,f0,_=rel((n,n),radii,slot,obj)
        weights=np.exp(-pi*radii)
        correction=weights@a0
        fixed=weights@f0
    for it in range(20):
        mats=[];rhs=[]
        for s in range(4):
            a,v,c=constraints(points[s],s);mats.append(a);rhs.append(v)
        if obj=='E3' and lower[0]<.1:
            c2=1/(X5*X4);z=np.zeros(n+1)
            mats.append(np.array([np.hstack([z,-(-1.)**np.arange(n+1)/2]),np.hstack([z,np.ones(n+1)/2])]))
            rhs.append(np.array([-c2/4-.015,c2-.015]))
        res=linprog(-(c-correction),A_ub=np.vstack(mats),b_ub=np.hstack(rhs),bounds=(None,None),method='highs',
                    options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
        if not res.success:raise RuntimeError(res.message)
        coeff=res.x
        violations=0
        for s in range(4):
            x=np.hstack([np.geomspace(lower[s],max(1,lower[s]),120),np.arange(max(lower[s],1)+.001,xmax,.018),xmax])
            def fun(g):
                a,t,_=constraints(g,s)
                return t-a@coeff
            delta=fun(x);new=[]
            for i in np.flatnonzero((delta[1:-1]<delta[:-2])&(delta[1:-1]<=delta[2:]))+1:
                v=minimize_scalar(lambda z:fun(np.array([z]))[0],bounds=(x[i-1],x[i+1]),method='bounded',options=dict(xatol=1e-12))
                if v.fun<-3e-10:new.append(v.x)
            points[s]=np.unique(np.hstack([points[s],new]))
            violations+=len(new)
        if not violations:break
    base=Z5/X5*(CONST1+pi/(15*X4)*CONST2) if obj=='Wilson' else CONST2/(X4*X5)
    base+=fixed
    out.write_text(json.dumps(dict(objective=obj,degree=n,coefficients=res.x.tolist(),lp_bound=base-res.fun,
                                   iterations=it+1,lower_x=lower.tolist()),indent=2)+'\n')
    return base-res.fun,violations
