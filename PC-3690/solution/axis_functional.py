"""Propose lower functionals using the deformation in the direction of one shortest vector."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy import special
from scipy.optimize import linprog

from spectral_bound import CONST1, CONST2, X4, X5, Z5, laguerres, rel, sj


def derivative_lag(x, n, d):
    p = laguerres(x, n, d)
    if n == 0:
        return -x[:, None]*p
    dp = np.column_stack((np.zeros(len(x)), laguerres(x, n-1, d+1)*(-2*np.arange(1,n+1)/d)))
    return x[:, None]*(dp-p)


def radial(x, slot, objective, n, d):
    a, f, c = rel((n,n), x/(np.pi if slot < 2 else 2*np.pi), slot, objective)
    parity = (-1.)**np.arange(d+1)
    cv, cp = (Z5/X5,Z5*np.pi/(15*X5*X4)) if objective == 'Wilson' else (0.,1/(X4*X5))
    if slot < 2:
        deriv = lambda j: -1-j*sj(j,x)
        u,v=deriv(1),deriv(1.5)
        pv = derivative_lag(x,d,2.5)*(1 if slot == 0 else -parity)
        pp = (u[:,None]-v[:,None]*parity)/2 if slot == 0 else (v[:,None]-u[:,None]*parity)/2
        df = cv*deriv(2.5 if slot == 0 else 0)+cp*(u-v/4 if slot == 0 else v-u/4)
    else:
        k=-1 if slot == 2 else 4
        pv=np.zeros((len(x),d+1))
        pp=(derivative_lag(x,d,3)-laguerres(x,d,3))*(1 if slot == 2 else -parity)
        df=2*cp*(-1-(k+1)*sj(k,x))
    return a,np.column_stack((pv,pp,df)),f,c


def angles(x,slot,orient,qlo,qhi,alow):
    p=1+(slot>=2);sig=1 if slot%2==orient else -1
    if p==2:
        lo=np.zeros(len(x));hi=np.ones(len(x))
    elif slot==orient:
        v=x/np.pi
        lo=np.zeros(len(x));hi=np.maximum(0.,np.minimum.reduce([np.ones(len(x)),v/(4*qlo),1.-alow**2/(qhi*v)]))
        # Higher parallel multiples not explicitly removed can use their exact angle.
        hi=np.where(v>=16*qlo-.000001,1.,hi)
    else:
        v=x/np.pi
        lo=np.zeros(len(x))
        hi=np.minimum(1.,np.floor(np.sqrt(qhi*v)+1e-12)**2/(qlo*v))
    return [sig*(b-p/5)/p for b in (lo,hi)]


def propose(name,orient,qlo,qhi,other,n,d,out=None,stat=True,spacing=.16):
    q=(qlo+qhi)/2;alow=513/512
    L=[qlo,other] if orient==0 else [other,qlo]
    lower=np.array([np.pi*v for v in L]+[2*np.pi*max(alow,np.sqrt(3)*v/2) for v in L])
    lower=np.floor(lower*4096)/4096
    base=CONST2/(X4*X5) if name=='E3' else Z5*(CONST1+np.pi*CONST2/(15*X4))/X5
    c=np.r_[rel((n,n),np.array([1.]),0,name)[2],np.zeros(2*(d+1)+int(stat))]
    x=np.pi*q*np.arange(1,4)**2
    v,da,f,_=radial(x,orient,name,n,d)
    wa=np.exp(-x)
    specific=np.column_stack((v,.8*da if stat else .8*da[:,:-1]))
    c-=wa@specific;base+=wa@f
    highest=4*max(n,d)+24
    def newrows(x,s):
        a,da,f,_=radial(x,s,name,n,d)
        arr=np.vstack([np.column_stack((a,scale[:,None]*(da if stat else da[:,:-1])))
                       for scale in angles(x,s,orient,qlo,qhi,alow)])
        fac=np.maximum(1.,np.max(abs(arr),axis=1))
        return arr/fac[:,None],np.tile(f-.02/(1+x),2)/fac-3e-9
    pts=[]
    for s,l in enumerate(lower):
        extra=[16*np.pi*qlo] if s==orient else []
        if s==1-orient:
            extra.extend(np.pi*np.arange(1,int(np.sqrt(qhi*highest/np.pi))+2)**2/qhi)
        pts.append(np.unique(np.r_[np.arange(l,highest,spacing),highest,np.geomspace(highest+1,1200.,30),
                                   [v for v in extra if v>=l]]))
    from scipy.optimize import minimize_scalar
    for it in range(16):
        parts=[newrows(x,s) for s,x in enumerate(pts)]
        ans=linprog(-c,A_ub=np.vstack([a for a,b in parts]),b_ub=np.hstack([b for a,b in parts]),
                    bounds=(None,None),method='highs',options=dict(primal_feasibility_tolerance=1.e-10,
                                                                   dual_feasibility_tolerance=1.e-10))
        if not ans.success:raise ArithmeticError(ans.message)
        new=0
        for s,l in enumerate(lower):
            x=np.unique(np.r_[np.arange(l,highest,.039),pts[s][pts[s]<=highest],highest])
            def delta(y,k=None):
                a,b=newrows(y,s)
                z=(b-a@ans.x).reshape(2,-1)
                return z if k is None else z[k,0]
            ds=delta(x);fresh=[]
            for k,row in enumerate(ds):
                for i in np.flatnonzero((row[1:-1]<=row[:-2])&(row[1:-1]<row[2:])&(row[1:-1]<3.e-6))+1:
                    if row[i]<-1.e-9:fresh.append(x[i])
                    best=minimize_scalar(lambda v:delta(np.array([v]),k),bounds=(x[i-1],x[i+1]),method='bounded')
                    if best.fun<-8.e-10:fresh.append(best.x)
            pts[s]=np.unique(np.r_[pts[s],fresh]);new+=len(fresh)
        if not new:break
    result=dict(objective=name,orientation=orient,qlo=qlo,qhi=qhi,opposite=other,degree=n,
                derivative_degree=d,stationary=stat,coefficients=ans.x.tolist(),lp_bound=base-ans.fun,
                lower=lower.tolist(),iterations=it+1)
    if out:Path(out).write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--objective',default='Wilson');p.add_argument('--degree',type=int,default=11)
    p.add_argument('--angular',type=int,default=5);p.add_argument('--orientation',type=int,default=0)
    p.add_argument('--q',type=float,nargs='+',required=True);p.add_argument('--width',type=float,default=.004)
    p.add_argument('--paired',action='store_true');p.add_argument('--no-stationary',action='store_true')
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    for q in a.q:
        l=q-a.width/2;r=q+a.width/2;o=l if a.paired else (513/512)**2
        file=a.out/f'{a.objective}_{a.orientation}_{a.degree}_{a.angular}_{q:.4f}.json'
        try:
            z=propose(a.objective,a.orientation,l,r,o,a.degree,a.angular,file,not a.no_stationary)
            print(q,z['lp_bound'],z['iterations'],flush=True)
        except ArithmeticError as exc:print(q,str(exc),flush=True)
