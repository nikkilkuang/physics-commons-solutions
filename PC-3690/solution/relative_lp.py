"""Numerical proposals for the energy comparison in a physical pair of perfect charts."""
import argparse
import json
from functools import lru_cache
from itertools import combinations,product
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import linprog
from scipy.linalg import block_diag
from certify import all_vectors,lattices
from ewald import PAIRS,charges,compound
from flat_support import CONST,DATA,DEN,MAXQ,REF,TABLE

B=np.array(lattices()['D5'],float)
Bi=np.linalg.inv(B)
TABLES=np.load(TABLE,mmap_mode='r')


@lru_cache(16)
def minimal(name):
    w=json.loads((DATA/'perfect_shells.json').read_text())[name]
    g=sp.Matrix(w['matrix']).applyfunc(sp.Rational)
    den=sp.ilcm(1,*[q.q for q in g])
    return all_vectors(g*den,int(den))


@lru_cache(2)
def Dcenters():
    mats=[(np.eye(5),9/16,'Ddual')]
    for I in combinations(range(5),3):
        for ss in product((-1,1),repeat=2):
            u=np.zeros(5);u[list(I)]=ss+(1,)
            mats.append((np.eye(5)+(np.outer(u,u)-np.diag(u*u))*.5,9/16,'D'))
    for s in product((-1,1),repeat=4):
        v=np.array(s+(1,));mats.append((.75*np.eye(5)+.25*np.outer(v,v),.5,'Aext'))
    return mats


@lru_cache(2)
def column_set(dual):
    if dual:vs=np.array([v for v in product(range(-2,3),repeat=5) if 0<sum(t*t for t in v)<=6 and sum(v)%2==0])
    else:
        vs=np.array([v for v in product(range(-3,4),repeat=5) if 0<sum(t*t for t in v)<=13 and len({t%2 for t in v})==1])/2
    i=np.argmax(vs!=0,axis=1)
    return vs[vs[np.arange(len(vs)),i]>0]


def pure_rays(v):return np.einsum('ai,aj->aij',v,v)


def table_support(H,s,p):
    vec,pl,_=charges(H,4.3,9)
    V=vec if p==1 else pl
    i=np.argmax(V!=0,axis=1);V=np.unique(V*np.sign(V[np.arange(len(V)),i])[:,None],axis=0)
    M=H if p==1 else compound(H)
    q=((V@M)*V).sum(axis=1)
    idx=np.clip(np.rint(q*DEN).astype(int),DEN if p==1 else DEN//2,MAXQ*DEN)
    zz=idx/DEN
    wt=np.ones(len(V),int)
    if p==2:
        K=np.gcd.reduce(abs(V),axis=1)
        weights=[0]+[sum(h for h in range(1,k+1) if k%h==0) for k in range(1,int(K.max())+1)]
        wt=np.asarray(weights)[K]
    vals=TABLES[s,idx]
    inter=wt[:,None]*vals[:,:,0]
    mag=wt[:,None]*vals[:,:,1]
    if p==1:return inter.sum(axis=0),np.stack([V.T@(m[:,None]*V) for m in mag.T])
    C=np.zeros((len(V),5,5))
    a,b=PAIRS.T;C[:,a,b]=V;C[:,b,a]=-V
    R=(C.transpose(0,2,1)@H@C).reshape(-1,25)
    return (inter+mag*zz[:,None]).sum(axis=0),((mag*np.sqrt(zz/q)[:,None]).T@R).reshape(2,5,5)


def physical_support(A,S,ql,qh):
    # Each coefficient is obtained from an area tangent in the original Gram
    # matrix. This pilot is used to select comparison points for a later replay.
    ref=CONST.copy();AA=np.zeros((2,5,5));SS=AA.copy()
    for du,(z,F,fac) in enumerate([(A,Bi,qh),(S,B.T,1/ql)]):
        h=(F@z@F.T)*fac
        for p in (1,2):
            c,sl=table_support(h,2*(p-1)+du,p);ref+=c
            (SS if du else AA)[:]+=fac*F.T@sl@F
    return ref,AA,SS


class Pair:
    def __init__(self,name,row,p0,p1,ql,qh,extra,balls,shape,second=True):
        X=np.array(row['columns'],float).T;self.X=X
        self.root=column_set(True)
        ra=self.root[(self.root**2).sum(axis=1)==2];rs=minimal(name)@np.linalg.inv(X).T
        self.aa=pure_rays(ra);self.ss=pure_rays(rs)
        self.n=len(ra);self.m=len(rs)
        self.q=ql,qh;self.p=p0,p1
        self.bounds=[(0,5/p0)]*len(ra)+[(0,5.)]*len(rs)
        self.A=[];self.b=[];self.names=[]
        self.add(np.ones(self.n),None,5/p0,'traceA')
        self.add(None,np.ones(self.m),5.,'traceS')
        va=column_set(False);vs=self.root
        for v in va:self.add(-((ra@v)**2),None,-1,'primal_norm')
        for v in vs:self.add(None,-((rs@v)**2),-p0,'dual_norm')
        if extra:
            # Reference physical dual lattice vectors are X^-1 times every coordinate vector.
            for v in rs:self.add(-((ra@v)**2),None,-1,'extra_norm')
        mat2=np.array(lattices()[name],float)
        self.centers=[]
        if balls:
            for C,R,t in Dcenters():
                self.centers.append((C,R,t))
            if name=='D5' and second:
                Y=mat2@X
                for C,R,t in Dcenters():
                    # A center of the reciprocal metric has unnormalized primal matrix Y^t C^-1 Y.
                    self.centers.append((Y.T@np.linalg.inv(C)@Y/p0,R,'inverse_'+t))
            for C,R,t in self.centers:
                for scale in (.90,1.,1.12):
                    self.support(-np.linalg.inv(C)/scale,-C*scale,-10-R**2,'ball')
        if shape:
            h=4**.2
            self.support(-np.eye(5)*qh/h,-np.eye(5)*h/ql,-10.68,'shape')
            if name=='D5':
                Y=mat2@X;M=Y.T@Y
                self.support(-np.linalg.inv(M)*h*qh,-M/(h*ql),-10.68,'inverse_shape')

    def add(self,u,v,b,name):
        self.A.append(np.r_[np.zeros(self.n) if u is None else u,np.zeros(self.m) if v is None else v])
        self.b.append(b);self.names.append(name)

    def support(self,U,V,b,name):
        self.add(np.einsum('aij,ji->a',self.aa,U),np.einsum('aij,ji->a',self.ss,V),b,name)

    def decode(self,x):
        return np.einsum('a,aij->ij',x[:self.n],self.aa),np.einsum('a,aij->ij',x[self.n:],self.ss)

    def run(self,obj,niter,energy=False):
        ql,qh=self.q;p0,p1=self.p;hist=[]
        ref=REF[obj];last=np.zeros(2);ec=0
        # Tangents at both chart centers and a symmetric matrix mean.
        if energy:
            for r in [self.centers[0][0] if self.centers else np.eye(5),self.X.T@np.array(sp.Matrix(json.loads((DATA/'perfect_shells.json').read_text())['D5']['matrix']),float)@self.X]:
                r=r/(np.linalg.det(r)/(.5*(4/ql**5+4/qh**5)))**.2
                k,U,V=physical_support(r,np.linalg.inv(r),ql,qh)
                self.support(-U[obj],-V[obj],ref-k[obj],'energy');ec+=1
        for it in range(niter):
            z=linprog(np.zeros(self.n+self.m),A_ub=np.array(self.A),b_ub=np.array(self.b),bounds=self.bounds,method='highs')
            if not z.success:return dict(status=z.status,msg=z.message,it=it,energy_cuts=ec,n=len(self.A),history=hist[-5:])
            A,S=self.decode(z.x);new=0
            for isdual,M,detlo in [(False,A,4/qh**5),(True,S,ql**5/4)]:
                if np.linalg.det(M)<detlo*(1-1.e-6):
                    e,U=np.linalg.eigh(M);inv=(U/np.maximum(e,1.e-4))@U.T
                    low=5*(detlo*np.linalg.det(inv))**.2
                    self.support(np.zeros_like(M) if isdual else -inv,-inv if isdual else np.zeros_like(M),-low,'determinant')
                    new+=1
            Z=np.block([[A,np.eye(5)],[np.eye(5),S]])
            zz,v=np.linalg.eigh(Z)
            for e,u in zip(zz,v.T):
                if e>=-1.e-6:break
                a,b=u[:5],u[5:]
                self.support(-np.outer(a,a),-np.outer(b,b),2*a@b,'inverse_psd');new+=1
            if energy and min(np.linalg.eigvalsh(A)[0],np.linalg.eigvalsh(S)[0])>.05:
                k,U,V=physical_support(A,S,ql,qh);last=k-np.trace(U@A,axis1=1,axis2=2)-np.trace(V@S,axis1=1,axis2=2)
                if last[obj]>ref+1.e-6:
                    self.support(-U[obj],-V[obj],ref-k[obj],'energy');ec+=1;new+=1
            hist.append([np.linalg.det(A),np.linalg.det(S),np.linalg.norm(A@S-np.eye(5)),zz[0],*last])
            if not new:return dict(status=0,it=it,energy_cuts=ec,n=len(self.A),A=A.tolist(),S=S.tolist(),last=hist[-1])
        return dict(status=-1,it=niter,history=hist[-5:])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--p0',type=float,default=1.97)
    p.add_argument('--p1',type=float,default=2.);p.add_argument('--qlo',type=float);p.add_argument('--qhi',type=float,default=1.414125)
    p.add_argument('--obj',type=int,default=1);p.add_argument('--energy',action='store_true');p.add_argument('--balls',action='store_true')
    p.add_argument('--shape',action='store_true');p.add_argument('--iterations',type=int,default=150);p.add_argument('--out',type=Path);a=p.parse_args()
    records=json.loads(a.file.read_text())['charts'];out=[]
    for name,row in records.items():
        for j,r in enumerate(row['rows']):
            if r['product_upper']<a.p0:continue
            M=Pair(name,r,a.p0,a.p1,a.qlo or a.p0/1.414125,a.qhi,True,a.balls,a.shape)
            z=M.run(a.obj,a.iterations,a.energy);out.append([name,j,z])
            print(name,j,z['status'],z['it'],z.get('energy_cuts'),z.get('last',z.get('history',[])),flush=True)
    if a.out:a.out.write_text(json.dumps(out)+'\n')
