"""Exploratory conditional comparison using common shell means in perfect charts."""
import argparse,json
from fractions import Fraction as F
from math import pi,isqrt
import numpy as np
from scipy.optimize import linprog
from optimize_sections import weighted,tail
from perfect_envelope import representative_data,eigen_range
from spectral_bound import rel,CONST1,CONST2,X4,X5,Z5
from flat_support import DATA


def divisor(n):
    return sum(d for d in range(1,n+1) if n%d==0)


def marks(table,p):
    prim={}
    for i,j,N in table:
        b=F(i,j);c=N
        for v,count in prim.items():
            q=b/v
            n=isqrt(q.numerator)
            if q.denominator==1 and n*n==q:c-=count*(divisor(n) if p==2 else 1)
        assert c>=0
        if c:prim[b]=c
    return prim


def solve(obj,Ps,qs,n,sel,cap):
    rows=representative_data();cnt=2*n+2
    slotinfo=[];origin=[];cones=[]
    for s in range(4):
        p=1+int(s>=2);P=Ps[s%2];q=qs[s%2];opp=qs[1-s%2]
        flip=sel[s%2]=='1'
        if flip:P=Ps[1-s%2];opp=q
        row=rows[P];d=float(F(row['det']));rank=5-p if flip else p
        rg=eigen_range(row['det'],opp,rank)
        if not rg:return 'impossible Hermite'
        c=1/d if flip else 1
        lochart=d**(rank/5)*c;hichart=c/opp**rank
        floor=q if p==1 else max(513/512,q*np.sqrt(3)/2)
        for b,N in marks(row['perfect_shells' if flip else 'inverse_shells'][p-1],p).items():
            b=float(b)
            l=max(floor,(b*c*rg[0])**(1/p));h=(b*c*rg[1])**(1/p)
            if l**p>b*hichart+1.e-10:return 'impossible shell'
            if l>cap:continue
            origin.append((s,b,N,l,h,lochart,hichart))
        slotinfo.append(floor)
        cones.append((lochart,hichart))
    M=len(origin);d=cnt+2*M+4
    A=[];B=[];cuts=[]
    for s,lo in enumerate(slotinfo):
        x=np.unique(np.r_[np.arange(lo*pi*(1+(s>=2)),6*n+45,.16),np.geomspace(6*n+45,1300,60)])
        a,f,_=rel((n,n),x/(pi*(1+(s>=2))),s,obj)
        sc=np.maximum(1,np.max(abs(a),axis=1));a/=sc[:,None];f=(f-.001/(1+x))/sc
        mat=np.zeros((len(a),d));mat[:,:cnt]=a
        A.append(mat);B.append(f-2.e-9)
    pol=tail(n);ta=np.zeros((len(pol),d));ta[:,:cnt]=pol;A.append(ta);B.append(-np.ones(len(pol))*2.e-9)
    def charge(i,x):
        s,b,N,l,h,lo,hi=origin[i];p=1+int(s>=2)
        raw=np.zeros((len(x),1+cnt))
        for j in range(1,5):
            raw+=(divisor(j) if p==2 else 1)*weighted(x*(j if p==2 else j*j),s,n,obj)
        a=np.zeros((len(x),d));a[:,:cnt]=-N*raw[:,1:];a[:,cnt+2*i]=1.
        a[:,cnt+2*i+1]=x**p/(b*hi)-1
        return a,N*raw[:,0]
    for i,(s,b,N,l,h,lo,hi) in enumerate(origin):
        x=np.linspace(l,h,80)
        a,rhs=charge(i,x);A.append(a);B.append(rhs)
    for s in range(4):
        lo,hi=cones[s]
        for ratio in (lo/hi,1.):
            a=np.zeros(d);a[cnt+2*M+s]=1.
            for i,(j,b,N,l,h,l0,h0) in enumerate(origin):
                if j==s:a[cnt+2*i]=-1;a[cnt+2*i+1]=1-ratio
            A.append(a[None,:]);B.append(np.array([0.]))
    c=np.zeros(d);c[:cnt]=rel((n,n),np.ones(1),0,obj)[2];c[-4:]=1.
    bounds=[(-9000.,9000.)]*cnt+[(-20.,20.)]*(2*M)+[(None,None)]*4
    base=CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+pi*CONST2/(15*X4))
    for it in range(5):
        v=linprog(-c,A_ub=np.vstack(A),b_ub=np.concatenate(B),bounds=bounds,method='highs',
                  options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
        if not v.success:return v.message
        worst=0
        for i,(s,b,N,l,h,lo,hi) in enumerate(origin):
            x=np.linspace(l,h,600)
            a,h2=charge(i,x);slack=h2-a@v.x
            j=slack.argmin();worst=min(worst,slack[j])
            if slack[j]<-1.e-8:
                A.append(a[j:j+1]);B.append(h2[j:j+1])
        if worst>=-1.e-8:break
    name=f'{obj}_{Ps[0]}_{Ps[1]}_{qs[0]}_{qs[1]}_{sel}_{n}'
    path=DATA/'perfect_proposals';path.mkdir(exist_ok=True)
    record=dict(objective=obj,degree=n,coefficients=v.x[:cnt].tolist(),charts=Ps,systoles=qs,reflected=sel,
                mark_limit=cap,relaxed_value=base-v.fun,origins=origin,line_proposals=v.x[cnt:-4].tolist())
    (path/(name+'.json')).write_text(json.dumps(record,separators=(',',':'))+'\n')
    return (round(base-v.fun,9),M,it,float(worst))


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('obj',choices=['E3','Wilson']);a.add_argument('pair',nargs=2)
    a.add_argument('q',type=float,nargs=2);a.add_argument('--degree',type=int,default=13);a.add_argument('--reflected',default='00');a.add_argument('--cap',type=float,default=4.)
    t=a.parse_args();print(solve(t.obj,t.pair,t.q,t.degree,t.reflected,t.cap),flush=True)
