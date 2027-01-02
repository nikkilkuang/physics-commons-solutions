"""Single-Gram supporting hyperplanes from complementary compressed determinants."""
from itertools import combinations
from time import perf_counter
import argparse
import json
import numpy as np

from area_affine import SKEW,packet
from flat_support import DATA,CONST,DEN,MAXQ,REF,TABLE
from ewald import compound,energy


def normalize(X):
    return X/np.linalg.det(X)[...,None,None]**.2


def packed(X):
    i,j=np.triu_indices(5)
    return X[...,i,j]


def pack_gradient(X):
    i,j=np.triu_indices(5)
    return X[...,i,j]*(1+(i!=j))


class OneMetric:
    def __init__(self,basis,anchors,vector=9.,area=3.8):
        self.basis=basis
        self.table=np.load(TABLE,mmap_mode='r')
        pools=[{} for _ in range(4)]
        for anchor in anchors:
            g=basis.T@normalize(anchor)@basis
            class Reference:
                def floating_metric(self,point,side):
                    return np.linalg.inv(g) if side else g
            for bank,(rows,weights) in zip(pools,packet(Reference(),None,vector,area)):
                bank.update(zip(map(tuple,rows),map(int,weights)))
        self.slots=[]
        for du in (0,1):
            u=np.linalg.inv(basis).T if du else basis
            for p in (1,2):
                pool=pools[2*du+p-1];rows=np.array(list(pool));w=np.array(list(pool.values()))
                r=rows@(compound(u) if p==2 else u).T
                self.slots.append((du,p,r,w))

    def tangent(self,X,rev,obj):
        """Numerical support at X, with coefficient T positive semidefinite."""
        d=np.linalg.det(X);Y=np.linalg.inv(X);T=np.zeros((5,5));c=CONST[obj]
        for du,p,rows,w in self.slots:
            H=Y if du else X
            sq=np.einsum('ij,ij->i',rows@(compound(H) if p==2 else H),rows)
            q=d*sq if du else sq
            k=5-p if du else p
            ids=np.maximum(np.rint(q*DEN).astype(int),DEN if p==1 else DEN//2)
            good=ids<=MAXQ*DEN;ids=np.minimum(ids,MAXQ*DEN)
            alpha,beta=self.table[2*(p-1)+(du^rev),ids,obj].T
            bar=ids/DEN
            mass=w*good
            c+=np.sum(mass*(alpha+(k-1)*beta*bar))
            weights=mass*beta*(bar/q)**(1-1/k)
            S=rows.T@(weights[:,None]*rows)
            if p==2:S=np.einsum('ab,aij,jk,blk->il',S,SKEW,H,SKEW,optimize=True)
            if du:T+=d*(np.dot(weights,sq)*Y-Y@S@Y)
            else:T+=S
        return c,T

    def value(self,X,rev,obj):
        G=self.basis.T@normalize(X)@self.basis
        return energy(np.linalg.inv(G) if rev else G,4.65,11.)[1+obj]


def benchmark():
    from scipy.linalg import expm
    rng=np.random.default_rng(369039)
    R=np.eye(5);R[:,4]=.5;R*=4**.1
    S=rng.normal(size=(5,5));S=(S+S.T)/2;S-=np.eye(5)*np.trace(S)/5;S/=np.linalg.norm(S)
    X=expm(.64*S);data=[]
    bank=OneMetric(R,[X,np.eye(5)],12.,5.)
    for rev in (0,1):
        for obj in (0,1):
            t=perf_counter();c,T=bank.tangent(X,rev,obj);elapsed=perf_counter()-t
            f=bank.value(X,rev,obj)
            points=[]
            for j in range(36):
                Z=rng.normal(size=(5,5));Z=(Z+Z.T)/2;Z-=np.trace(Z)*np.eye(5)/5
                W=expm(rng.uniform(.02,.6)*Z/np.linalg.norm(Z))@np.linalg.cholesky(X).T
                H=W.T@W;v=bank.value(H,rev,obj)
                points.append(v-(c-np.sum(T*H)))
            data.append(dict(rev=rev,obj=obj,value=float(f),support=float(c-np.sum(T*X)),time=elapsed,
                             minimum_check=float(min(points)),slope_eigenvalues=np.linalg.eigvalsh(T).tolist()))
    return dict(charges=[len(r) for _,_,r,_ in bank.slots],runs=data)


if __name__=='__main__':
    z=benchmark();(DATA/'single_gram_benchmark.json').write_text(json.dumps(z,indent=2)+'\n')
    for v in z['runs']:print(v,flush=True)
