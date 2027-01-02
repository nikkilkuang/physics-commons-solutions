"""Numerical proposals with the rank-four projection perpendicular to a shortest vector."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from axis_functional import angles, radial
from spectral_bound import CONST1,CONST2,X4,X5,Z5,laguerres,rel,sj


def objective_second(x,s,name):
    a,b=(Z5/X5,Z5*np.pi/(15*X4*X5)) if name=='Wilson' else (0.,1/(X4*X5))
    off=int(s>=2)
    def diff(k):
        return x+off+k+off+(k+off)**2*sj(k,x)
    if s==0:return a*diff(2.5)+b*(diff(1)-diff(1.5)/4)
    if s==1:return a*diff(0)+b*(diff(1.5)-diff(1)/4)
    return 2*b*diff(-1 if s==2 else 4)


def traces(p,m,m2):
    ax=1.25*(m2-2*m*p/5+(p/5)**2);au=1.25*(m-m2)
    sh=2*(m-m2);su=p/2+(.5-p)*m+2*m2
    return [ax,sh,p-p*p/5-ax-sh],[au,su,p*(5-p)/2-au-su]


def propose(name,orient,qlo,qhi,other,n,d,k,path,curv=True,exclude=False,nosec=False,margin_input=None):
    q=(qlo+qhi)/2
    nknown=max(3,int(np.ceil(np.sqrt(9/qlo)))) if exclude else 3
    L=[qlo,other] if orient==0 else [other,qlo]
    volume_floor=0. if exclude else 513/512
    area_mark=max(volume_floor,np.sqrt(3)*qlo/2)
    vlow=[np.pi*t for t in L]+[2*np.pi*max(volume_floor,np.sqrt(3)*t/2) for t in L]
    slots=[orient,1-orient,1-orient,2+orient,2+orient,3-orient]
    lows=[np.floor(vlow[s]*4096)/4096 for s in slots]
    lows[2]=max(lows[2],np.floor(4096*np.pi/qhi)/4096)
    opp_area=max(volume_floor,np.sqrt(3)*other/2)
    minaway=min(opp_area/np.sqrt(qhi),2*max(volume_floor,np.sqrt(3)*qlo/2))
    lows[3]=max(lows[3],np.floor(4096*2*np.pi*minaway)/4096)
    _,_,rhs=rel((n,n),np.array([1.]),0,name)
    c=np.r_[rhs,np.zeros(2*(d+1)+1),((np.sqrt(q)*(-1.)**np.arange(k+1))-1)/2,
            np.zeros(3 if curv else 0)]
    B=CONST2/(X4*X5) if name=='E3' else Z5*(CONST1+np.pi*CONST2/(15*X4))/X5
    if exclude:B=0.
    def core(x,sector,select=None,known=False):
        s=slots[sector];p=1+(s>=2);sg=1 if s%2==orient else -1
        a,da,f,_=radial(x,s,name,n,d)
        ddf=objective_second(x,s,name) if curv else None
        ex=np.zeros((len(x),k+1))
        if sector==1:
            ex=-(np.sqrt(q)*(-1.)**np.arange(k+1))*laguerres(x,k,2)
        if sector==4:
            z=x*x/(4*np.pi*q)
            with np.errstate(under='ignore'):
                ex=(x/(2*np.pi)*np.exp(x-z))[:,None]*laguerres(z,k,2)
        ang=angles(x,s,orient,qlo,qhi,area_mark)
        ml,mr=np.zeros(len(x)),np.ones(len(x))
        if known:ml[:]=1
        elif sector==0:
            v=x/np.pi
            mr=np.minimum.reduce([np.ones(len(x)),v/(4*qlo),1-area_mark**2/(qhi*v)])
            mr=np.maximum(0.,mr)
            mr=np.where(v>=(nknown+1)**2*qlo-1e-6,1.,mr)
        elif sector==1:mr[:]=0.
        elif sector==2:ml=np.minimum(1,np.pi/(qhi*x));mr=p/5+ang[1]*p/sg
        elif sector==3:
            area=x/(2*np.pi)
            mr=np.where(area>=2*max(volume_floor,np.sqrt(3)*qlo/2)-1e-9,1.,
                        np.maximum(0.,1-opp_area**2/(qhi*area**2)))
        elif sector==4:ml[:]=1.
        elif sector==5:
            mr=np.where(x/(2*np.pi)>=np.sqrt(other/qhi)-1e-9,1.,0.)
        many=(5 if curv else 2) if sector not in (1,4) and not known else 1
        parts=[]
        for frac in (np.linspace(0,1,many) if select is None else [select]):
            m=ml+(mr-ml)*frac
            values=[a,da*(sg*(m-p/5)/p)[:,None],ex]
            if curv:
                m2=m*m-(mr-ml)**2/16 if many==5 and frac in (.25,.75) else m*m
                t,u=traces(p,m,m2)
                values.append(np.column_stack([ddf*vk/p**2+da[:,-1]*wk/p for vk,wk in zip(t,u)]))
            parts.append(np.column_stack(values))
        if exclude:f=np.zeros_like(f)
        return np.vstack(parts),np.tile(f,len(parts)),many
    x=np.pi*q*np.arange(1,nknown+1)**2
    a,f,_=core(x,0,known=True)
    c-=np.exp(-x)@a;B+=np.exp(-x)@f
    limit=4*max(n,d,k)+28
    def cons(x,s,angle=None):
        a,f,many=core(x,s,angle)
        sc=np.maximum(1.,np.max(abs(a),axis=1))
        margin=(.00025 if exclude else .025) if margin_input is None else margin_input
        return a/sc[:,None],(f-np.tile(margin/(1+x),many if angle is None else 1))/sc-(2e-10 if exclude else 4e-9),many
    pts=[]
    for sector,l in enumerate(lows):
        extras=([(nknown+1)**2*qlo*np.pi] if sector==0 else np.pi*np.arange(1,12)**2/qhi if sector==2 else [4*np.pi*max(volume_floor,np.sqrt(3)*qlo/2)] if sector==3 else [2*np.pi*np.sqrt(other/qhi)] if sector==5 else [])
        pts.append(np.unique(np.r_[np.arange(l,limit,.18),limit,np.geomspace(limit+1,1.4e3,24),
                                   [z for z in extras if z>=l]]))
    from scipy.optimize import minimize_scalar
    inp=[(None,None)]*(len(c)-3)+[(0,None)]*3 if curv else (None,None)
    if exclude:inp=[(-250,250)]*(len(c)-(3 if curv else 0))+([(0,250)]*3 if curv else [])
    if nosec:
        if not isinstance(inp,list):inp=[inp]*len(c)
        pos=len(c)-(3 if curv else 0)-(k+1)
        inp[pos:pos+k+1]=[(0,0)]*(k+1)
    for it in range(15):
        pts0=[cons(y,s) for s,y in enumerate(pts)]
        res=linprog(-c,A_ub=np.vstack([a for a,b,m in pts0]),b_ub=np.hstack([b for a,b,m in pts0]),
                    bounds=inp,method='highs',options=dict(dual_feasibility_tolerance=1e-10,primal_feasibility_tolerance=1e-10))
        if not res.success:raise ArithmeticError(res.message)
        added=0
        for s,l in enumerate(lows):
            grid=np.r_[np.arange(l,limit,.043),limit]
            a,b,many=cons(grid,s)
            vals=(b-a@res.x).reshape(many,-1)
            ww=np.linspace(0,1,many);fresh=[]
            for ix,row in enumerate(vals):
                idx=np.flatnonzero((row[1:-1]<row[:-2])&(row[1:-1]<=row[2:])&(row[1:-1]<3e-6))+1
                def gap(v):
                    h,f,_=cons(np.array([v]),s,ww[ix])
                    return (f-h@res.x)[0]
                for i in idx:
                    best=minimize_scalar(gap,bounds=(grid[i-1],grid[i+1]),method='bounded')
                    if best.fun<-8e-10:fresh.append(best.x)
            added+=len(fresh);pts[s]=np.unique(np.r_[pts[s],fresh])
        if not added:break
    result=dict(objective=name,orientation=orient,qlo=qlo,qhi=qhi,opposite=other,degree=n,
                derivative_degree=d,section_degree=k,hessian=curv,coefficients=res.x.tolist(),lp_bound=B-res.fun,
                lower=lows,iterations=it+1,exclude=exclude,known_multiples=nknown,angular_ranges=2,bernstein=True,no_projection=nosec)
    path.write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--objective',default='Wilson');ap.add_argument('--orientation',type=int,default=0)
    ap.add_argument('--degree',type=int,default=11);ap.add_argument('--angular',type=int,default=5);ap.add_argument('--section',type=int,default=5)
    ap.add_argument('--width',type=float,default=.001);ap.add_argument('--q',type=float,nargs='+',required=True)
    ap.add_argument('--without-hessian',action='store_true');ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--exclude',action='store_true');ap.add_argument('--no-projection',action='store_true')
    ap.add_argument('--margin',type=float)
    a=ap.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    for q in a.q:
        l=q-a.width/2;r=q+a.width/2
        f=a.out/f'{a.objective}_{a.orientation}_{a.degree}_{a.angular}_{a.section}_{q:.4f}.json'
        try:
            z=propose(a.objective,a.orientation,l,r,l,a.degree,a.angular,a.section,f,not a.without_hessian,a.exclude,a.no_projection,a.margin)
            print(q,z['lp_bound'],z['iterations'],flush=True)
        except ArithmeticError as e:print(q,str(e),flush=True)
