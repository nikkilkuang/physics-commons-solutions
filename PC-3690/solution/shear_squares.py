"""Torus comparisons from real squares of Fourier characters and marginal bounds."""
import argparse
from collections import defaultdict
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from ewald import energy
from flat_support import DATA
from parabolic23 import Expansion,gram
from rank23_survey import kz_basis,shortest
from shear_moments import permitted,rank_one_parts


def key(w):
    w=tuple(map(int,w))
    return w if next((z for z in w if z),1)>0 else tuple(-z for z in w)


class TorusSquares:
    def __init__(self,B,C,obj,cut,number,threshold=5.e-5,quad=16,plus_rank2=0):
        spec=Expansion(B,C,cut,quad)
        self.B=B;self.C=C;self.obj=obj
        self.ct=spec.const[obj]
        self.zero=energy(gram(B,C,np.zeros((2,3))),5.5,14.)[obj]
        cs={key(w):f for w,f in zip(spec.freq,spec.coeff[:,obj])}
        wk=spec.freq[:spec.n1];v=spec.coeff[:spec.n1,obj]
        small=sorted([key(w) for w in wk[v>=threshold]])
        top=wk[np.argsort(-v)[:number]]
        if plus_rank2:
            w2=spec.freq[spec.n1:];v2=spec.coeff[spec.n1:,obj]
            top=np.vstack([top,w2[np.argsort(-v2)[:plus_rank2]]])
        self.exponents=np.vstack([np.zeros((1,6),int),top,-top])
        self.edges=np.triu_indices(len(self.exponents),1)
        diffs=[key(v) for v in self.exponents[self.edges[0]]-self.exponents[self.edges[1]]]
        st=set(small)|set(diffs)
        def first(w):
            a,b=np.reshape(w,(2,3))
            return not np.cross(a,b).any()
        self.rank1=sorted(w for w in st if first(w))
        self.rank2=sorted(st-set(self.rank1))
        self.W=self.rank1+self.rank2
        index={w:i for i,w in enumerate(self.W)}
        self.diff=np.array([index[w] for w in diffs])
        self.coeff=np.array([cs.get(w,0.) for w in self.W])
        self.tail=self.zero-self.ct-self.coeff.sum()
        self.n=len(self.rank1);self.m=len(self.rank2)
        tags=[rank_one_parts(np.reshape(w,(2,3))) for w in self.rank1]
        self.groups=[];self.keys=[]
        for side,G,K in [(0,B,np.linalg.inv(C)),(1,C,np.linalg.inv(B))]:
            by=defaultdict(list)
            for j,(a,b,c) in enumerate(tags):
                by[a if not side else b].append((j,c*np.array(b if not side else a)))
            for k,rows in by.items():
                self.groups.append((side,G,k@K@k,np.array([j for j,v in rows]),np.array([v for j,v in rows])))
                self.keys.append((side,k))

    def columns(self,vectors):
        a,b=self.edges
        return np.array([np.bincount(self.diff,2*v[a]*v[b],minlength=len(self.W)) for v in vectors])

    def solve(self,lower,mesh,kz,niter=32,goal=None,cap=None,arcs=None):
        stores=[]
        for j,(side,G,h,ids,v) in enumerate(self.groups):
            alpha=permitted(G,h,lower[side],mesh[side],kz if side==0 else None,
                            cap.get(self.keys[j]) if cap else None,arcs.get(self.keys[j]) if arcs else None)
            if not len(alpha):
                return dict(empty=self.keys[j])
            stores.append((ids,np.cos(2*np.pi*alpha@v.T),side))
        n=self.n;m=self.m;ng=len(stores);N=len(self.exponents)
        active=[set(range(0,len(C),max(1,len(C)//14))) for _,C,_ in stores]
        c1=self.coeff[:n];c2=self.coeff[n:]
        vecs=[];nc=0;B=np.zeros((0,n+m));norm=np.array([])
        best=None
        for rnd in range(niter+1):
            for it in range(70):
                pieces=[];rhs=[];rr=[];cc=[];vv=[];grB=[];pos=0;starts=[]
                for j,(ids,C,side) in enumerate(stores):
                    k=sorted(active[j]);A=C[k]
                    st=np.arange(pos,pos+len(k));starts.append((pos,pos+len(k),k))
                    rr.extend([np.repeat(st,len(ids)),st]);cc.extend([np.tile(ids,len(k)),np.full(len(k),n+j)])
                    vv.extend([(A if side else -A).ravel(),np.ones(len(k))])
                    grB.append(A@B[:,ids].T if side else np.zeros((len(k),nc)))
                    rhs.extend(A@c1[ids] if side else np.zeros(len(k)))
                    pos+=len(k)
                spm=sparse.csr_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(pos,n+ng+m))
                pieces.append(sparse.hstack([spm,sparse.csr_matrix(np.vstack(grB))]))
                eye=sparse.eye(m,format='csr')
                for sign in (-1,1):
                    pieces.append(sparse.hstack([sparse.csr_matrix((m,n+ng)),-eye,sign*sparse.csr_matrix(B[:,n:].T)]))
                    rhs.extend(sign*c2)
                M=sparse.vstack(pieces,format='csr');cost=np.r_[np.zeros(n),-np.ones(ng),np.ones(m),norm]
                ucap=np.maximum(.01,4*c1)
                lp=linprog(cost,A_ub=M,b_ub=np.array(rhs),bounds=list(zip(-ucap,ucap))+[(None,None)]*ng+
                           [(0,None)]*(m+nc),method='highs',options=dict(primal_feasibility_tolerance=3.e-9,dual_feasibility_tolerance=3.e-9))
                if not lp.success:
                    return dict(error=lp.message,round=rnd,best=None if best is None else best['proposal'])
                u=lp.x[:n];mu=lp.x[n+ng+m:];b=mu@B
                mins=[];added=0
                for j,(ids,C,side) in enumerate(stores):
                    w=(c1-b[:n]-u)[ids] if side else u[ids]
                    values=C@w;mins.append(values.min())
                    if values.min()<lp.x[n+j]-6.e-9:
                        sz=len(active[j]);active[j].update(map(int,np.argsort(values)[:4]))
                        added+=len(active[j])-sz
                if not added:
                    break
            value=self.ct-self.tail+sum(mins)-sum(abs(c2-b[n:]))-mu@norm
            if best is None or value>best['proposal']:
                used=np.flatnonzero(mu>1.e-12)
                best=dict(proposal=value,round=rnd,weights=u.tolist(),coeff=mu[used].tolist(),
                          vectors=[vecs[i].tolist() for i in used],mins=mins,rank1=n,rank2=m,
                          exponents=self.exponents.tolist(),w1=self.rank1,w2=self.rank2,tail=self.tail,constant=self.ct,
                          sos=mu@norm,free_rank2cost=sum(abs(c2-b[n:])),active=sum(map(len,active)))
            if goal is not None and value>goal:
                break
            marg=-lp.ineqlin.marginals
            moment=np.zeros(n+m)
            for (lo,hi,k),(ids,C,side) in zip(starts,stores):
                if side:
                    moment[ids]=marg[lo:hi]@C[k]
            moment[n:]=marg[pos+m:]-marg[pos:pos+m]
            momentmat=np.eye(N)
            momentmat[self.edges]=moment[self.diff]
            momentmat[(self.edges[1],self.edges[0])]=moment[self.diff]
            eig,V=np.linalg.eigh(momentmat)
            if eig[0]>-2.e-7 or rnd>=niter:
                break
            # Only a certificate of positivity of each proposed square is used.
            # Quantization avoids near-duplicate ill-conditioned LP columns.
            choose=V[:,eig<min(-2.e-7,.20*eig[0])].T
            choose=np.around(choose/np.max(abs(choose),axis=1)[:,None]*512.)/512.
            vecs.extend(v for v in choose)
            nc=len(vecs);B=np.vstack([B,self.columns(choose)])
            norm=np.r_[norm,(choose*choose).sum(axis=1)]
        return best


def selected_shape(i):
    if i<0:
        B=np.array([[1.35,.54],[.54,1.416]])
        C=np.eye(3)+np.ones((3,3));C*=(np.linalg.det(B)/np.linalg.det(C))**(1/3)
        return B,C,1.35,1.33,1.20
    row=json.loads((DATA/'rank23_shapes.json').read_text())[i]
    H=np.array(row['H'])
    if row['side']:
        H=np.linalg.inv(H)
    U=kz_basis(H);G=U.T@H@U
    B=G[:2,:2];C=np.linalg.inv(G)[2:,2:]
    W=kz_basis(C);C=W.T@C@W
    return B,C,B[0,0],shortest(np.linalg.inv(H))[0],np.linalg.det(B)/B[0,0]


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--shape',type=int,default=-1);p.add_argument('--objective',choices=['E3','Wilson'],default='Wilson')
    p.add_argument('--meshes',type=int,nargs=2,default=[22,12]);p.add_argument('--cut',type=float,default=18.)
    p.add_argument('--number',type=int,default=17);p.add_argument('--rank2',type=int,default=0)
    p.add_argument('--rounds',type=int,default=20);p.add_argument('--threshold',type=float,default=.00015)
    p.add_argument('--goal',type=float);p.add_argument('--free',action='store_true');p.add_argument('--out',type=Path)
    a=p.parse_args();tic=perf_counter();B,C,q,r,b=selected_shape(a.shape)
    m=TorusSquares(B,C,1+int(a.objective=='Wilson'),a.cut,a.number,a.threshold,plus_rank2=a.rank2)
    o=m.solve([0.,0.] if a.free else [q,r],a.meshes,None if a.free else b,a.rounds,a.goal)
    o.update(B=B.tolist(),C=C.tolist(),q=q,r=r,b=b,objective=a.objective,seconds=perf_counter()-tic)
    if a.out:
        a.out.write_text(json.dumps(o,default=lambda z:z.item() if hasattr(z,'item') else list(z))+'\n')
    print({k:v for k,v in o.items() if k not in ('B','C','vectors','coeff','weights','mins','w1','w2','exponents')},flush=True)
