"""Test the potential competitors on a shortest-vector face of the trace-cut Ryshkov polytope."""
import argparse
from fractions import Fraction
from functools import lru_cache
import json
from math import gcd
from time import perf_counter

import numpy as np
from scipy.optimize import linprog

from cone_marks import chart
from flat_support import DATA, REF
from product_energy_cover import EnergyBounds, Pair
from ryshkov_vertices import all_facets, FOLDER
from area_affine import packet
from ewald import PAIRS

OUT=DATA/'marked_ryshkov'
HMAX=11313/8000


def norm(v):
    return v if next(i for i in v if i)>0 else -v


@lru_cache(6)
def domain(name,floor):
    p,group,_,rays=chart(name)
    P=np.array(4*p,dtype=np.int64)
    cap=Fraction(5)/floor
    assert cap < Fraction(5120,1521) and (16*cap).denominator!=1
    old=json.loads((FOLDER/f'packet_{name}.json').read_text())
    vertices={}
    centers={}
    for row in old['rows']:
        if Fraction(row['trace'])>cap:
            continue
        Z=np.array(row['matrix4'],np.int64)
        V=np.array(row['basis'],np.int64)
        delta=V.T@all_facets(row['vertex'])@V
        tr=int((P*Z).sum())
        jump=(delta*P).sum(axis=(1,2))
        keep=(tr+jump)*cap.denominator>16*cap.numerator
        seen=set()
        for U in group:
            M=U@Z@U.T
            key=tuple(M.ravel())
            if key in seen:continue
            seen.add(key)
            vertices[(4,*key)]=M/4.
            centers[key]=row['vertex']
            for diff,j in zip(U@delta[keep]@U.T,jump[keep]):
                f=(16*cap-tr)/int(j)
                assert 0<f<1
                B=M*f.denominator+diff*f.numerator
                d=4*f.denominator
                g=gcd(d,int(np.gcd.reduce(abs(B).ravel())))
                key2=(d//g,*tuple((B//g).ravel()))
                assert key2 not in vertices
                vertices[key2]=B/d
    C=[]
    for coords,label in centers.items():
        mat=np.array(coords,dtype=float).reshape(5,5)
        C.append((mat/np.linalg.det(mat)**.2,label))
    invp=np.linalg.inv(np.array(p,float));C.append((invp/np.linalg.det(invp)**.2,name))
    return vertices,C,rays


def marked_face(name,p,index):
    marks=[r for r in json.loads((DATA/'cone_flags.json').read_text()) if r['chart']==name and r['kind']=='open']
    r=marks[index];x=np.array(r['v']);y=np.array(r['w'])
    data,C,rays=domain(name,p)
    V=[]
    for key,M in data.items():
        d=key[0];R=np.array(key[1:],dtype=np.int64).reshape(5,5)
        val=int(x@R@x)
        assert val>=d
        if val==d:V.append(M)
    return x,y,np.array(V),C,rays


class Supports:
    energy_tangent=EnergyBounds.energy_tangent

    def __init__(self,H,G):
        self.banks=packet(Pair(),[H,G],7.5,3.6)
        self.skew={};self.row_cache={};self.energy_calls=0
        for k in (1,3):
            Z=np.zeros((len(self.banks[k][0]),5,5),np.int64)
            Z[:,PAIRS[:,0],PAIRS[:,1]]=self.banks[k][0]
            self.skew[k]=Z-Z.transpose(0,2,1)


class Relaxation:
    def __init__(self,name,prod,index,steps,part,reflect):
        self.prod=prod;p=float(prod)
        self.x,self.y,V,self.C,self.rays=marked_face(name,prod,index)
        self.vertices=len(V)
        if not len(V):return
        ql=max(39/32,p/HMAX);qh=HMAX
        edges=np.linspace(1/qh,1/ql,steps+1)
        T=edges[part:part+2]
        self.V=np.repeat(V,2,axis=0);self.I=np.repeat(np.linalg.inv(V),2,axis=0)
        self.t=t=np.tile(T,len(V))
        self.H=self.V/t[:,None,None];self.G=self.I*t[:,None,None]
        self.rows=[];self.tags=[];self.used=set()
        self.add('det',t-np.repeat(np.linalg.det(V)**.2,2))
        # The other normalized mark has M^{-1}[y] <= 49/25.
        self.add('dual_upper_loewner0',self.V[:,0,0]*0+0)
        bank=set(tuple(norm(v)) for v in self.rays)
        for i in range(5):
            for j in range(i+1,5):
                u=np.eye(5,dtype=np.int64)[i];v=np.eye(5,dtype=np.int64)[j]
                for f in (-1,1):bank.add(tuple(u+f*v))
        bank.update(map(tuple,np.eye(5,dtype=np.int64)))
        self.bank=np.array(sorted(bank))
        self.dual=np.einsum('ki,nij,kj->kn',self.bank,self.I,self.bank)
        for i,row in enumerate(self.dual):self.add(('dual',i),row-p)
        self.hi_p=min(49/25,HMAX**2)
        self.center_inv=[np.linalg.inv(c) for c,_ in self.C]
        for k,((c,label),ci) in enumerate(zip(self.C,self.center_inv)):
            a=5.30799 if label=='D5' else 5.11115
            r=.76 if label=='D5' else .25
            A=np.einsum('ij,nji->n',ci,self.H)
            B=np.einsum('ij,nji->n',c,self.G)
            self.add(('center',k),A+B-10-r)
            self.add(('low_trace',0,k),A-a)
            self.add(('low_trace',1,k),B-a)
        if reflect:
            # Ordinary geometric pilot conditional on the nonsplit fixed-tube calculation.
            vs=set(map(tuple,np.eye(5,dtype=np.int64)))
            for c,_ in self.C:
                from ewald import lattice_vectors
                V0=lattice_vectors(np.linalg.cholesky(c).T,2.08)
                vs.update(tuple(norm(v)) for v in V0 if gcd(*v)==1)
            vs=np.array(sorted(vs))
            A=np.einsum('ki,nij,kj->kn',vs,self.V,vs)
            indices=np.argwhere(abs(vs@self.bank.T)==2)
            thresh=4*np.cosh(reflect/np.sqrt(2))**2
            for i,j in indices:
                self.add(('reflection',int(i),int(j)),A[i]-thresh/self.dual[j])
        H0=self.H.mean(0);G0=self.G.mean(0)
        self.supports=Supports(H0,G0)

    def add(self,tag,v):
        tag=str(tag)
        if tag in self.used:return False
        self.used.add(tag)
        if v.min()>=0:return False
        self.tags.append(tag);self.rows.append(v)
        return True

    def improve(self,w):
        H=(w@self.H.reshape(-1,25)).reshape(5,5)
        G=(w@self.G.reshape(-1,25)).reshape(5,5)
        M=(w@self.V.reshape(-1,25)).reshape(5,5)
        S=(w@self.I.reshape(-1,25)).reshape(5,5)
        old=len(self.rows)
        # Inverse tangents at two different means preserve the convex upper test.
        for A in (np.linalg.inv(M),S):
            z=np.rint(1024*(A@self.y)).astype(np.int64)
            lin=np.einsum('i,nij,j->n',z,self.V,z)/1024**2-2*z@self.y/1024
            self.add(('upper',list(z)),lin+self.hi_p)
            for i in range(len(self.bank)):
                self.add(('marked',list(z),i),self.dual[i]+lin)
        t0=w@self.t
        for i,A in enumerate((M,S)):
            Z=np.rint(np.linalg.inv(A)*2**16).astype(np.int64)/2**16
            assert np.linalg.eigvalsh(Z)[0]>0
            row=np.einsum('ij,nji->n',Z,self.V if i==0 else self.I)
            scale=self.t if i==0 else 2/t0-self.t/t0**2
            self.add(('det',i,Z.ravel().tolist()),row-5*np.linalg.det(Z)**.2*scale)
        refs,(c,tensor)=self.supports.energy_tangent(H,G)
        v=np.einsum('oij,nji->on',tensor[:,0],self.H)+np.einsum('oij,nji->on',tensor[:,1],self.G)
        self.add(('energy',refs),np.maximum((v[0]+REF[0]-c[0])/3,v[1]+REF[1]-c[1]))
        return len(self.rows)>old

    def solve(self,rounds):
        if self.vertices==0:return dict(status='empty',vertices=0)
        self.improve(np.full(len(self.t),1/len(self.t)))
        witnesses=[]
        for it in range(rounds):
            rows=np.array(self.rows)
            hi=rows.max(axis=1)
            if hi.min() < -1.e-8:
                return dict(status='excluded',vertices=self.vertices,stage=it,margin=float(hi.min()),weights=[[1.,self.tags[hi.argmin()]]])
            scale=np.maximum(.0001,np.abs(rows).max(axis=1))
            U=rows/scale[:,None]
            # Solve the primal in the smaller of the two variable spaces.
            A=np.column_stack((U.T,-np.ones(U.shape[1])))
            z=linprog(np.r_[np.zeros(len(rows)),1.],A_ub=A,b_ub=np.zeros(len(A)),
                       A_eq=np.r_[np.ones(len(rows)),0.][None],b_eq=[1.],
                       bounds=[(0,None)]*len(rows)+[(None,None)],method='highs')
            if not z.success:return dict(status='solver',message=z.message)
            score=float(z.fun);w=-z.ineqlin.marginals
            if score< -1.e-8:
                y=z.x[:-1]/scale
                return dict(status='excluded',vertices=self.vertices,stage=it,margin=score,
                            weights=[[float(y[k]),self.tags[k]] for k in np.flatnonzero(y>1.e-11)])
            witnesses.append((score,int((w>1.e-7).sum())))
            if not self.improve(w):break
        return dict(status='open',vertices=self.vertices,rows=len(self.rows),history=witnesses)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('chart',choices=('D5','A5plus2'));p.add_argument('indices',type=int,nargs='*')
    p.add_argument('--floor',type=Fraction,default=Fraction(19,10));p.add_argument('--steps',type=int,default=1);p.add_argument('--reflect',type=float,default=0.)
    p.add_argument('--rounds',type=int,default=10)
    a=p.parse_args();OUT.mkdir(exist_ok=True)
    for i in a.indices or range(10):
        for j in range(a.steps):
            at=perf_counter();m=Relaxation(a.chart,a.floor,i,a.steps,j,a.reflect);r=m.solve(a.rounds)
            r.update(chart=a.chart,index=i,part=j,steps=a.steps,floor=str(a.floor),reflection=a.reflect,seconds=perf_counter()-at)
            f=OUT/f'{a.chart}_{i}_{a.floor.numerator}-{a.floor.denominator}_{a.steps}_{j}_{a.reflect}.json'
            f.write_text(json.dumps(r,separators=(',',':'))+'\n')
            print(i,j,r['status'],r.get('vertices'),r.get('margin',r.get('history')),round(r['seconds'],3),flush=True)
