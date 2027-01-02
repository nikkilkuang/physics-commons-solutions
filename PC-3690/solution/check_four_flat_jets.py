"""Cross-check the five-axis jets by exterior representations and ungrouped lattice sums."""
import argparse
import json
from itertools import combinations
from time import perf_counter
import numpy as np
import sympy as sy
from scipy import special

from ewald import X4,X5,charges,compound
from flat_support import saturated_basis
from four_flat_cover import DEN,OUT,chart,read
from four_flat_fast import jet as fast
from four_flat_jets import PAIRS,feasible_point,jet as directed,subset


def symbolic():
    a=sy.symbols('a0:5');b=sy.symbols('b0:5');w={(i,j):a[i]*b[j]-a[j]*b[i] for i in range(5) for j in range(5)}
    j,k=0,1;rest=list(range(2,5));u=sum(w[j,h]**2 for h in rest);v=sum(w[k,h]**2 for h in rest)
    other=sum(w[g,h]**2 for g,h in combinations(rest,2));d=sum(w[j,h]*w[k,h] for h in rest)
    assert sy.expand(d*d-u*v+w[j,k]**2*other)==0
    A=sy.zeros(5);A[j,k]=A[k,j]=1
    B=sy.diag(1,-1,0,0,0);i2=sy.eye(5)
    W=sy.Matrix([w[q,r] for q,r in PAIRS]);J=sy.Matrix(a)
    for s in (A,B):
        K=sy.Matrix((compound(np.array(i2+s,object))-compound(np.array(i2-s,object))).tolist())/2
        e,h=(2*d,u+v) if s==A else (u-v,u+v)
        assert sy.expand((W.T*K*W)[0]-e)==0 and sy.expand((W.T*K*K*W)[0]-h)==0
        e,h=(2*a[j]*a[k],a[j]**2+a[k]**2) if s==A else (a[j]**2-a[k]**2,a[j]**2+a[k]**2)
        assert sy.expand((J.T*s*J)[0]-e)==0 and sy.expand((J.T*s*s*J)[0]-h)==0
    return 9


def direct(c,x):
    mats,scale=c.f.raw[0][:2];G=sum(mats,sy.zeros(5))
    C=sy.Matrix.hstack(*(saturated_basis(G-m,1) for m in mats));d=C.T*G*C
    assert d==sy.diag(*d.diagonal()) and d.is_positive_definite
    piv=np.array(d.diagonal(),float).ravel()*float(scale.mid())*np.exp(x/DEN)
    V=np.sqrt(piv)[:,None]*np.array(C.inv(),float);out=np.zeros((3,10));counts=[]
    D=np.zeros((20,5,5))
    for k,(i,j) in enumerate(PAIRS):
        D[k,i,i]=1.;D[k,j,j]=-1.;D[k+10,i,j]=D[k+10,j,i]=np.sqrt(.5)
    for s,W in enumerate((V,np.linalg.inv(V).T)):
        H=W.T@W;v,m,w=charges(H,7.15,16.25)
        for p,(rows,A,weights) in enumerate(((v,W,np.ones(len(v))),(m,compound(W),w)),1):
            Y=rows@A.T;Q=(Y*Y).sum(1);z=np.pi*(Q if p==1 else 2*np.sqrt(Q))
            def J(t):return special.gamma(t)*special.gammaincc(t,z)/z**t
            if p==1:
                cs=(-.25,1) if s else (1,-.25)
                f=-np.pi*(cs[0]*J(2)+cs[1]*J(2.5));g=np.pi**2*(cs[0]*J(3)+cs[1]*J(3.5))
                Dp=D
            else:
                a=np.sqrt(Q);v1=np.exp(-z);v2=v1.copy()
                if s:v1+=5*J(4);v2+=5*J(5)
                f=-v1/a**3;g=(3*v1+z*v2)/(2*a**5)
                Dp=np.stack([(compound(np.eye(5)+t)-compound(np.eye(5)-t))/2 for t in D])
            f*=weights/(X4*X5);g*=weights/(X4*X5)
            for k,t in enumerate(Dp):
                dy=Y@t;first=(Y*dy).sum(1);second=(dy*dy).sum(1)
                if k<10:out[0,k]+=(1-2*s)*(f@first)
                out[1+int(k>=10),k%10]+=f@second+g@(first*first)
            counts.append(len(rows))
    return out,counts


def test(i,count):
    c=chart(i);man=read(OUT/f'manifest_{i}.json.gz');ps=[r for r in man['rows'] if r[1]=='patch']
    rows=[]
    for id in np.linspace(0,len(ps)-1,count,dtype=int):
        p=ps[id];l,h=np.asarray(p[2:]);x=feasible_point(l,h);lo=np.maximum(l,x-DEN//24);hi=np.minimum(h,x+DEN//24)
        D=c.charges(lo,hi,12,5.5);packet=subset(D,lo,hi,12,5.5);value,charges=direct(c,x)
        radii=[];maxerr=[]
        for L,H in ((lo,hi),(x,x)):
            a,b=fast(packet,L,H),directed(packet,L,H)
            assert np.all(np.maximum(a[:,:,0],b[:,:,0])<=np.minimum(a[:,:,1],b[:,:,1]))
            for tab in (a,b):assert np.all(tab[:,:,0]<=value) and np.all(value<=tab[:,:,1]),(i,p[0],tab-value[:,:,None])
            radii.append((a[:,:,1]-a[:,:,0]).max(1).tolist());maxerr.append(np.max(abs(a.mean(2)-value),axis=1).tolist())
        rows.append(dict(family=i,head=p[0],point=x.tolist(),box=[lo.tolist(),hi.tolist()],charges=charges,ranges=radii,discrepancy=maxerr))
        print(i,p[0],radii[-1],maxerr[-1],flush=True)
    return rows


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('indices',nargs='*',type=int);p.add_argument('--count',default=2,type=int)
    a=p.parse_args();start=perf_counter();n=symbolic();rows=[]
    for i in a.indices or range(8):rows.extend(test(i,a.count))
    f=OUT/('direct_checks.json' if not a.indices else 'direct_checks_'+''.join(map(str,a.indices))+'.json')
    f.write_text(json.dumps(dict(symbolic=n,samples=rows,seconds=perf_counter()-start),indent=1)+'\n')
