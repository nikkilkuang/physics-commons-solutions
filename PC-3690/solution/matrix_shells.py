"""Exact shell polynomials in a physical Gram matrix, and a second computation of the angular tensors."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import argparse,json
import numpy as np
import sympy as sp
from flint import arb,fmpq_mat

from certify import all_vectors,lattices
from flat_support import DATA
from geodesic_tensors import action,orbits
from spectral_bound import rational_lag
from stationary_shell import shell_data
from moment_bound import DUAL


def ext(M):
    pairs=list(combinations(range(len(M)),2))
    return np.array([[M[i,k]*M[j,l]-M[i,l]*M[j,k] for k,l in pairs] for i,j in pairs],dtype=M.dtype)


@lru_cache(8)
def charges(chart,side,marks):
    B=lattices()[chart if side else DUAL[chart]];g=B.T*B
    sc=1/arb(int(g.det())).root(5)
    sp1,sp2=(shell_data(chart,side,k) for k in (1,2))
    norms1=[round(q/float(sc)) for q,n in sp1[:min(marks,len(sp1)-1)]]
    norms2=[round(q/float(sc**2)) for q,n in sp2[:min(marks,len(sp2)-1)]]
    nv,nd=norms1[-1],norms2[-1]
    # Least vector norm is the first integer shell of the independently known reference spectrum.
    m0=norms1[0];limit=max(nv,nd//m0+m0//4+2)
    Z=all_vectors(g,limit)
    BB=np.asarray(B,dtype=np.int64)
    assert Z.shape[1]*int(abs(Z).max())*int(abs(BB).max())<2**19
    V=Z@BB.T
    N=(V*V).sum(axis=1)
    assert N.min()==m0
    order=np.argsort(N);V,N=V[order],N[order]
    vdata=[];pdata=[]
    for q in norms1:
        s=V[N==q]
        vdata.append((s,np.ones(len(s),dtype=np.int64),q))
    from collections import defaultdict
    planes=defaultdict(Counter)
    i1,i2=np.triu_indices(B.rows,1)
    for i,u in enumerate(V):
        a=int(N[i])
        if 3*a*a>4*nd:break
        end=np.searchsorted(N,(4*nd+a*a)//(4*a),side='right')
        if end<=i+1:continue
        vec=V[i+1:end];bs=N[i+1:end];dot=vec@u
        ds=a*bs-dot*dot
        active=(2*abs(dot)<=a)&(ds<=nd)
        sub=vec[active]
        U=u[i1]*sub[:,i2]-u[i2]*sub[:,i1]
        for w,q,t,b in zip(U,ds[active],dot[active],bs[active]):
            nz=np.flatnonzero(w)
            if not len(nz):continue
            key=tuple(map(int,w if w[nz[0]]>0 else -w))
            wt=(2 if a==b else 3) if 2*abs(t)==a else 6
            planes[int(q)][key]+=wt
    for q in norms2:
        items=planes[q]
        assert all(v%6==0 for v in items.values())
        pdata.append((np.asarray(list(items),dtype=np.int64),np.asarray([n//6 for n in items.values()],dtype=np.int64),q))
    for p,t,tab in [(1,vdata,sp1),(2,pdata,sp2)]:
        for (v,w,q),(b,N) in zip(t,tab):
            assert sum(map(int,w))==N and abs(q*float(sc)**p-b)<1.e-8
    return vdata,pdata


def frame(chart,x,project):
    dim=5 if chart=='D5' else 6
    co=action(dim)[0]
    Y=np.zeros((dim,dim),np.int64)
    for (i,j),v in zip(co,x):Y[i,j]=Y[j,i]=v
    if dim==6:Y=Y-np.diag(Y.sum(axis=1))
    if not project:return Y,1
    if dim==5:return 5*Y-int(Y.trace())*np.eye(5,dtype=np.int64),5
    return 30*Y-int(Y.trace())*(6*np.eye(6,dtype=np.int64)-np.ones((6,6),np.int64)),30


@lru_cache(32)
def tests(dim,k):
    keys,groups=[],[]
    for key,sz in orbits(dim,k):
        g=np.unique(np.sort(action(dim)[1][:,key],axis=1),axis=0)
        assert len(g)==sz
        keys.append(key);groups.append(g)
    rng=np.random.default_rng(20273690+dim*13+k)
    X=rng.integers(-3,4,size=(len(keys)+10,15))
    rows=np.array([np.prod(X[:,g],axis=2).sum(axis=1) for g in groups]).T
    ids=list(sp.Matrix(rows.T).rref()[1])
    assert len(ids)==len(keys)
    return keys,X[ids],fmpq_mat(rows[ids].tolist())


def order_sum(V,W,q,terms,den):
    # Arbitrary precision products after integer matrix-vector multiplication.
    vals=W.astype(object)
    for z,e in terms:
        if e:vals*=z.astype(object)**e
    return F(sum(vals), int(W.sum())*q**sum(k for z,k in terms)*den)


def jt(V,T,power):
    cap=int(np.max(abs(T).sum(axis=1)))
    high=int(abs(V).max())
    assert V.shape[1]*high*high*max(1,cap)**power<2**61
    w=V;out=[]
    for j in range(power):
        w=w@T
        out.append((w*V).sum(axis=1))
    return out


def compute(chart,marks=24,check=False):
    dim=5 if chart=='D5' else 6
    tab=json.loads((DATA/'geodesic_tensors'/f'{chart}_24_4.json').read_text())['tensors']
    clouds=[charges(chart,s,marks) for s in (0,1)]
    new={}
    comparisons=0
    for degree in range(1,5):
        keys,xs,A=tests(dim,degree)
        entries=[]
        for s in range(4):
            p=s//2+1
            for i,swq in enumerate(clouds[s%2][p-1]):
                for k in range(1,(4 if p==1 else 2)+1):
                    n=degree-k
                    if 0<=n<=(k if p==2 else 0):entries.append((s,i,k,n))
        trial=[]
        for x in xs:
            T,d=frame(chart,x,False)
            K=(ext(np.eye(dim,dtype=np.int64)+T)-ext(np.eye(dim,dtype=np.int64)-T))//2;L=ext(T)
            vals={}
            for s in range(4):
                p=s//2+1
                for i,(V,W,q) in enumerate(clouds[s%2][p-1]):
                    a=jt(V,T if p==1 else K,1)[0];b=jt(V,L,1)[0] if p==2 else np.zeros_like(a)
                    for k in range(1,(4 if p==1 else 2)+1):
                        n=degree-k
                        if 0<=n<=(k if p==2 else 0):
                            vals[s,i,k,n]=comb(k,n)*order_sum(V,W,q,[(a,k-n),(b,n)],1)
            trial.append([str(vals[t]) for t in entries])
        if entries:
            B=A.solve(fmpq_mat(trial))
            new[str(degree)]=dict(entries=entries,orbits=[[k,[str(v) for v in B.tolist()[j]]] for j,k in enumerate(keys)])
        if check and degree>=2:
            er=[(s,i,tuple(key)) for s,i,key in tab[str(degree)]['entries']]
            rt=tab[str(degree)]['orbits']
            assert keys==[tuple(k) for k,n,v in rt]
            table=fmpq_mat([[str(q) for q in row] for _,_,row in rt])
            target=(A*table).tolist()
            for j,x in enumerate(xs):
                T,d=frame(chart,x,True)
                t2=int((T*T).sum())
                diag=int(T.diagonal()@T.diagonal())
                K=(ext(np.eye(dim,dtype=np.int64)+T)-ext(np.eye(dim,dtype=np.int64)-T))//2
                vals={}
                for s in range(4):
                    p=s//2+1;op=(1-2*(s%2))*(T if p==1 else K)
                    tags=set(k for ss,i,k in er if ss==s)
                    high=max(h+1 for k in tags for h in range(len(k)) if k[h])
                    for i,(V,W,q) in enumerate(clouds[s%2][p-1]):
                        jets=jt(V,op,high)
                        for k in tags:
                            vals[s,i,k]=order_sum(V,W,q,list(zip(jets,k)),d**degree)
                for i,key in enumerate(er):
                    assert vals[key]==F(str(target[j][i])),(chart,degree,j,key)
                    comparisons+=1
                if degree%2==0:
                    assert F(t2**(degree//2),d**degree)==F(str(target[j][-2]))
                    tau=F(diag) if dim==5 else F(3*diag,2)
                    assert tau*t2**((degree-2)//2)/d**degree==F(str(target[j][-1]))
    file=DATA/'matrix_shells';file.mkdir(exist_ok=True)
    (file/f'{chart}.json').write_text(json.dumps(dict(chart=chart,marks=marks,tensors=new,angular_checks=comparisons),separators=(',',':'))+'\n')
    print(chart,comparisons,[(k,len(v['orbits'])) for k,v in new.items()],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart');p.add_argument('--checks',action='store_true')
    a=p.parse_args();compute(a.chart,check=a.checks)
