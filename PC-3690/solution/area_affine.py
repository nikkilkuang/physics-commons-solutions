"""Lower supports for both energies using only the primal and inverse Gram matrices."""
from functools import lru_cache
from itertools import combinations
from math import isqrt

import numpy as np
import sympy as sp
from flint import arb
from numba import njit

from ambient import bounds
from certify import PI, X4, X5
from ewald import PAIRS, charges, compound
from flat_support import CONST, DEN, MAXQ, REF, TABLE
from kernel_table import FILE, phi
from real_block_cover import CoverChart
from real_block_fast import exp_table, exphi, necessary

PREC=2**42
PROXY=64
UNIT=2.**-800
SKEW=np.zeros((10,5,5),np.int64)
for k,(i,j) in enumerate(PAIRS):
    SKEW[k,i,j]=1
    SKEW[k,j,i]=-1


@lru_cache(1)
def weights_table():
    # Integer lower intercepts, and upper magnitudes of the negative slopes.
    # In the plane slots the stored slope includes the reference square root.
    old=np.load(TABLE,mmap_mode='r');ker=np.load(FILE,mmap_mode='r')
    result=np.zeros((4,MAXQ*DEN+1,2,2),np.int64)
    for slot in range(4):
        if slot<2:
            result[slot,:,:,0]=np.floor(old[slot,:,:,0]*PREC).astype(np.int64)
            result[slot,:,:,1]=np.ceil(old[slot,:,:,1]*PREC).astype(np.int64)
            continue
        coef=[1/(X4*X5),arb(5).zeta()*PI/(15*X4*X5)]
        for j in range(DEN//2,MAXQ*DEN+1):
            x=j/DEN;k=4+slot%2
            val=arb(phi(ker,k,0,x,False))
            low=arb(phi(ker,k,1,x,False));high=arb(phi(ker,k,1,x,True))
            for o,a in enumerate(coef):
                alpha=(val+2*arb(x)*low)*a
                beta=high*arb(x).sqrt()*a
                result[slot,j,o]=int(np.floor(bounds(alpha*PREC)[0])),int(np.ceil(bounds(beta*PREC)[1]))
    assert result.min()>=0 and result.max()<2**59
    return result


def packet(m,point,vector,area):
    out=[]
    for du in (0,1):
        v,z,_=charges(m.floating_metric(point,du),area,vector)
        for p,rows in enumerate((v,z),1):
            assert len(rows) and int(abs(rows).max())<2**23
            first=rows[np.arange(len(rows)),np.argmax(rows!=0,axis=1)]
            assert np.all(first!=0)
            rows=np.unique(rows*np.sign(first)[:,None],axis=0)
            if p==1:
                weights=np.ones(len(rows),dtype=np.int64)
            else:
                idx={tuple(ij):i for i,ij in enumerate(PAIRS)}
                for a,b,c,d in combinations(range(5),4):
                    assert np.all(rows[:,idx[a,b]]*rows[:,idx[c,d]]-
                                  rows[:,idx[a,c]]*rows[:,idx[b,d]]+
                                  rows[:,idx[a,d]]*rows[:,idx[b,c]]==0)
                gcd=np.gcd.reduce(abs(rows),axis=1);assert gcd.max()<2048
                div=np.array([0]+[sum(i for i in range(1,k+1) if k%i==0) for k in range(1,int(gcd.max())+1)])
                weights=div[gcd]
            out.append((rows,weights))
    return out


@njit(cache=True)
def accumulate(rows,mass,K,ext,p,slot,table):
    # All integer matrix and quadratic-form products are guarded at their call sites.
    n=rows.shape[1]
    intercept=np.zeros(2,np.int64);C=np.zeros((2,n,n),np.int64)
    total=np.zeros(2,np.int64)
    for i in range(len(rows)):
        v=rows[i]
        q=0
        for a in range(n):
            if v[a]:
                for b in range(n):q+=v[a]*ext[a,b]*v[b]
        assert 0<q<2**51
        j=max(DEN if p==1 else DEN//2,int(np.rint(q*(DEN/PROXY**(2*p)))))
        if j>DEN*MAXQ:continue
        for o in range(2):
            alpha=table[slot,j,o,0];beta=table[slot,j,o,1]
            if p==2:
                # Positive integer q is exactly representable. The guard covers the
                # square root and division in round-to-nearest binary64.
                beta=int(np.ceil((float(beta)/np.sqrt(float(q)))*(1.+2.**-47)+UNIT))
            assert mass[i]<2**18 and alpha<2**60//mass[i] and beta<2**60//mass[i]
            alpha*=mass[i];beta*=mass[i]
            assert intercept[o]<2**61-alpha
            intercept[o]+=alpha
            total[o]+=beta
            assert total[o]<2**61
            vm=0
            for a in range(n):vm=max(vm,abs(v[a]))
            assert vm*vm*float(beta)<2.**58
            for a in range(n):
                for b in range(a,n):
                    d=beta*v[a]*v[b]
                    assert abs(C[o,a,b])<2**61
                    C[o,a,b]+=d
    for o in range(2):
        for a in range(n):
            for b in range(a):C[o,a,b]=C[o,b,a]
    return intercept,C


def coefficients(m,rows,point):
    c=np.zeros(2,np.int64);slopes=[];table=weights_table()
    for du in (0,1):
        R=np.rint(PROXY*np.linalg.cholesky(m.floating_metric(point,du)).T).astype(np.int64)
        assert min(R.diagonal())>0 and max(map(int,abs(R).flat))<2**20
        K=R.T@R
        # A deliberately loose cap covers each product in the compound.
        assert 2*int(abs(K).max())**2<2**51
        K2=compound(K);A=np.zeros((2,5,5),np.int64)
        for p,E in ((1,K),(2,K2)):
            z,w=rows[2*du+p-1];n=z.shape[1]
            assert n*n*int(abs(E).max())*int(abs(z).max())**2<2**51
            alpha,C=accumulate(z,w,K,E,p,2*(p-1)+du,table)
            assert int(c.max())+int(alpha.max())<2**61
            c+=alpha
            if p==1:A=C;continue
            # Each physical entry has at most 25 nonzero products in the skew basis.
            assert 25*int(abs(C).max())*int(abs(K).max())+int(abs(A).max())<2**61
            for o in (0,1):
                A[o]+=np.einsum('aik,kl,bjl,ab->ij',SKEW,K,SKEW,C[o],optimize=True)
        P,d=m.factors_int[du]
        assert 25*int(abs(P).max())**2*int(abs(A).max())<2**61
        assert np.array_equal(A,np.swapaxes(A,1,2))
        v=(P@A@P.T).astype(float)*m.scales[du]/(d*d*PREC)
        slopes.append(v)
    # The saved integer intercepts are already rounded down.
    return np.nextafter(CONST+np.nextafter(c.astype(float)/PREC,-np.inf),-np.inf),np.stack(slopes,axis=1)


@njit(cache=True)
def vertices(lo,hi,slopes,axes,table):
    n=slopes.shape[1];t=len(axes)
    nv=1 if np.all(hi[:n]==lo[:n]) else 2**n
    nt=1 if np.all(hi[n:]==lo[n:]) else 2**t
    V=np.empty((nv,2,len(slopes)));N=np.empty((nt,2,5,5))
    for w in range(nv):
        for k in range(len(slopes)):
            z=0.;mass=0.
            for j in range(n):
                T=slopes[k,j]*(hi[j] if w>>j&1 else lo[j])
                z+=T;mass+=abs(T)
            for du in (0,1):V[w,du,k]=exphi((1-2*du)*z+2.**-42*mass+UNIT,table)
    for h in range(nt):
        P=np.eye(5);Pinv=np.eye(5)
        for j in range(t):
            i,k=axes[j]
            P[i,k]=hi[n+j] if h>>j&1 else lo[n+j]
            assert abs(P[i,k])<=.5
        # Inverse of a unit upper triangular matrix, one column at a time.
        for j in range(1,5):
            for i in range(j-1,-1,-1):
                z=0.
                for k in range(i+1,j+1):z-=P[i,k]*Pinv[k,j]
                Pinv[i,j]=z
        N[h,0]=P;N[h,1]=Pinv.T
    return V,N


@njit(cache=True)
def trace_upper(B,V,N,starts,K):
    out=np.zeros(B.shape[0])
    for o in range(B.shape[0]):
        eps=2.**-37*(1.+np.sum(np.abs(B[o])))*max(1.,np.max(np.abs(K)))
        for h in range(len(N)):
            sector=np.zeros((2,V.shape[2]))
            for du in (0,1):
                C=N[h,du]@B[o,du]@N[h,du].T
                for i in range(5):
                    for j in range(5):
                        sector[du,starts[i]]+=C[i,j]*K[du,i,j]
            # Each true block contraction is nonnegative by positive semidefiniteness.
            for j in range(len(V)):
                up=0.
                for du in (0,1):
                    for k in range(V.shape[2]):
                        up+=(sector[du,k]+eps)*V[j,du,k]
                out[o]=max(out[o],up)
    return np.nextafter(out*(1+2.**-44)+UNIT,np.inf)


class Affine(CoverChart):
    def __init__(self,row,j):
        super().__init__(row,j)
        self.factors_int=[]
        for P in (self.b,self.b.inv().T):
            d=int(sp.ilcm(1,*[x.q for x in P]))
            self.factors_int.append((np.array(P*d,np.int64),d))
        self.scales=[float(a.mid()) for a in (self.scale,1/self.scale)]
        for z,a in zip(self.scales,(self.scale,1/self.scale)):assert abs(arb(z)-a)<arb(2)**-48*abs(a)
        self.ks=np.ascontiguousarray(self.metric_blocks)
        self.axis=np.array(self.axes,np.int64);self.pairlist=np.array(self.pairs,np.int64);self.etab=exp_table()
        self.radius=51/256

    def packet(self,point,fast=True):
        return packet(self,point,7.,3.15) if getattr(self,'lean',False) else packet(self,point,10.,4.25)

    def tangent(self,packet,at):
        return coefficients(self,packet,at)

    def geometry(self,lo,hi):
        k,i=necessary(lo,hi,self.pm,self.pb,self.slopes,self.pairlist,self.n,self.etab)
        return [('stable' if k==1 else 'pivot'),int(i)] if k else None

    def add_mark(self,side,raw,transform):
        desc=dict(dual=side,raw=raw.tolist(),basis=transform.tolist());G=sp.Matrix(raw)
        T=[]
        for du in (0,1):
            C=G.inv() if du==side else G
            P,d=self.factors_int[du]
            C=sp.Matrix(P)*C*sp.Matrix(P).T/d**2
            scale=(arb(4).root(5)**(1 if du==side else -1))*(self.scale if du==0 else 1/self.scale)
            T.append(np.array(C,float)*float(scale.mid()))
            assert abs(arb(float(scale.mid()))-scale)<abs(scale)*arb(2)**-48
        self.marks.append((np.array(T),None,desc))

    def check_bounds(self,support,lo,hi):
        if support is None and not self.marks:return None
        V,N=vertices(lo,hi,self.slopes,self.axis,self.etab)
        if support is not None:
            c,T=support
            lb=np.nextafter(c-trace_upper(T,V,N,self.starts,self.ks),-np.inf)
            if np.all(lb>REF):return ['value',*map(float,lb)]
        if self.marks:
            T=np.array([v[0] for v in self.marks])
            q=np.nextafter(trace_upper(T,V,N,self.starts,self.ks)-10.,np.inf)
            i=int(q.argmin())
            if q[i]<self.radius**2:return ['D',i,float(q[i])]
        return None

UPPER=np.triu_indices(5)
MULT=1+(UPPER[0]!=UPPER[1]).astype(np.int64)


def fixed_packet(m,point,vector,area):
    raw=packet(m,point,vector,area);out=[]
    for du in (0,1):
        h=m.floating_metric(point,du)
        R=np.rint(PROXY*np.linalg.cholesky(h).T).astype(np.int64)
        assert min(R.diagonal())>0 and int(abs(R).max())<2**20
        K=R.T@R
        for p in (1,2):
            v,w=raw[2*du+p-1]
            if p==1:
                D=v[:,:,None]*v[:,None,:];Q=np.ones(len(v),np.int64)
            else:
                xmax=int(abs(v).max());kmax=int(abs(K).max())
                assert 625*xmax*xmax*kmax*kmax<2**53
                Z=np.zeros((len(v),5,5),np.int64)
                Z[:,PAIRS[:,0],PAIRS[:,1]]=v;Z[:,PAIRS[:,1],PAIRS[:,0]]=-v
                D=(Z@K)@np.swapaxes(Z,1,2)
                twice=np.einsum('nij,ij->n',D,K)
                assert np.all(twice%2==0);Q=twice//2;assert np.all(Q>0)
            assert np.array_equal(D,np.swapaxes(D,1,2))
            A=np.ascontiguousarray(D[:,UPPER[0],UPPER[1]])
            floors=1./np.sqrt(Q.astype(float))
            out.append((A,w,np.max(abs(A),axis=1),floors))
    return out


@njit(cache=True)
def fixed_sum(A,wt,amax,r,gram,table,slot):
    p=1+slot//2
    const=np.zeros(2,np.int64);result=np.zeros((2,15),np.int64)
    mass=np.zeros(2,np.int64)
    for i in range(len(wt)):
        q=0.
        for j in range(15):q+=A[i,j]*gram[j]
        if p==2:q=(.5*q*r[i])**2
        assert np.isfinite(q) and abs(q)<1.e12
        k=max(DEN if p==1 else DEN//2,int(np.rint(DEN*q)))
        if k>MAXQ*DEN:continue
        for o in range(2):
            a=table[slot,k,o,0];b=table[slot,k,o,1]
            if p==2:
                b=int(np.ceil((float(b)*r[i])*(1.+2.**-46)+UNIT))
            assert 0<wt[i]<2**20 and a<2**60//wt[i] and b<2**60//wt[i]
            a*=wt[i];b*=wt[i]
            assert const[o]<2**61-a and float(b)*amax[i]<2.**59
            const[o]+=a
            term=b*amax[i]
            assert mass[o]<2**61-term;mass[o]+=term
            for j in range(15):result[o,j]+=b*A[i,j]
    return const,result


class FixedAffine(Affine):
    def packet(self,point,fast=True):
        return fixed_packet(self,point,6.5,2.80) if getattr(self,'lean',False) else fixed_packet(self,point,9.5,4.)

    def tangent(self,packet,at):
        T=[];const=np.zeros(2,np.int64);table=weights_table()
        for du in (0,1):
            G=self.floating_metric(at,du)[UPPER]*MULT
            coef=np.zeros((2,15),np.int64)
            for p in (1,2):
                k=2*(p-1)+du
                a,b=fixed_sum(*packet[2*du+p-1],G,table,k)
                # Each slot sums absolute coefficients below 2^61 in fixed_sum.
                coef+=b
                assert int(const.max())+int(a.max())<2**61
                const+=a
            A=np.empty((2,5,5),np.int64)
            A[:,UPPER[0],UPPER[1]]=A[:,UPPER[1],UPPER[0]]=coef
            P,d=self.factors_int[du];assert 25*int(abs(P).max())**2*int(abs(A).max())<2**61
            T.append((P@A@P.T).astype(float)*self.scales[du]/(d*d*PREC))
        c=np.nextafter(CONST+np.nextafter(const.astype(float)/PREC,-np.inf),-np.inf)
        return c,np.stack(T,axis=1)
