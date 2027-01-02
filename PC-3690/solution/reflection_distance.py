"""Numerical stress test for proximity of competing rank-five metrics to a reflection."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
from time import perf_counter

import numpy as np
from scipy.optimize import minimize

from ewald import examples,lattice_vectors
from flat_support import DATA
from optimize import FRAME,integer_reduce


def vectors(H,cut):
    v=lattice_vectors(np.linalg.cholesky(H).T,np.sqrt(cut))
    return v[np.gcd.reduce(abs(v),axis=1)==1]


def initial(seed):
    gen=np.random.default_rng([3690,43,seed])
    H=list(examples().values())[seed%7]
    root=np.linalg.cholesky(H).T
    direction=gen.standard_normal(14)
    direction*=gen.uniform(.18,.85)/np.linalg.norm(direction)
    l,U=np.linalg.eigh(np.einsum('a,aij->ij',direction,FRAME))
    return integer_reduce(root.T@((U*np.exp(l))@U.T)@root)[0]


class Local:
    def __init__(self,H):
        self.H=H;self.V=np.linalg.cholesky(H).T;self.I=np.linalg.inv(self.V).T
        self.vec=[vectors(h,8.1) for h in [H,np.linalg.inv(H)]]
        self.b=[self.vec[i]@V.T for i,V in enumerate((self.V,self.I))]
        self.mats=[np.einsum('ki,kj->kij',v,v).reshape(-1,25) for v in self.b]
        self.iv,self.iw=np.nonzero(abs(self.vec[0]@self.vec[1].T)==2)
        self.last=None
        D=np.einsum('akl->akl',FRAME)
        self.flat=D.reshape(-1,25)
    def evaluate(self,z):
        if self.last is not None and np.array_equal(z,self.last):return self.record
        self.last=z.copy()
        x=np.einsum('a,aij->ij',z[:14],FRAME);l,U=np.linalg.eigh(x)
        e=np.exp(l);E=np.array([e,1/e])
        values=[];der=[];Gs=[]
        for k,ph in enumerate(E):
            sign=1-2*k
            div=l[:,None]-l;mask=abs(div)>1.e-9
            dd=(sign*(ph[:,None]+ph)/2).copy()
            np.divide(ph[:,None]-ph,div,out=dd,where=mask)
            m=(U*ph)@U.T
            DV=U@(dd*(U.T@FRAME@U))@U.T
            gs=self.mats[k]@m.ravel()
            values.append(gs);der.append(self.mats[k]@DV.reshape(14,25).T)
            Gs.append((self.V if k==0 else self.I).T@m@(self.V if k==0 else self.I))
        f,g=values;df,dg=der
        pp=f[self.iv]*g[self.iw]/4
        grad=(df[self.iv]*g[self.iw,None]+f[self.iv,None]*dg[self.iw])/4
        self.record=(values,der,pp,grad,Gs[0])
        return self.record
    def run(self,floor):
        start=np.zeros(15);start[-1]=1
        L,G,p,d,M=self.evaluate(start)
        short=[set(np.argsort(v)[:14]) for v in L];pairs=set(np.argsort(p)[:25])
        for _ in range(12):
            si=[sorted(x) for x in short];keys=sorted(pairs)
            def constraints(z,jac=False):
                L,D,p,dt,_=self.evaluate(z)
                if not jac:return np.r_[L[0][si[0]]-floor,L[1][si[1]]-floor,p[keys]-z[-1],.60**2-z[:14]@z[:14]]
                raw=np.vstack([D[0][si[0]],D[1][si[1]],dt[keys],-2*z[:14]])
                return np.column_stack((raw,np.r_[np.zeros(len(si[0])+len(si[1])),-np.ones(len(keys)),0.]))
            r=minimize(lambda z:-z[-1],start,jac=lambda z:np.r_[np.zeros(14),-1.],
                       constraints=[dict(type='ineq',fun=constraints,jac=lambda z:constraints(z,True))],
                       method='SLSQP',options=dict(maxiter=150,ftol=2.e-11))
            L,D,p,dt,M=self.evaluate(r.x);new=0
            for h in (0,1):
                old=len(short[h]);short[h].update(np.flatnonzero(L[h]<floor-1.e-7));new+=len(short[h])-old
            old=len(pairs);pairs.update(np.flatnonzero(p<r.x[-1]-1.e-7));new+=len(pairs)-old
            if not new:break
            start=r.x
        return M,min(L[0]),min(L[1]),min(p),r.success


def geometry(H):
    g=np.linalg.inv(H);v,w=[vectors(m,7.5) for m in (H,g)]
    q=((v@H)*v).sum(1);r=((w@g)*w).sum(1);i,j=np.nonzero(abs(v@w.T)==2)
    prod=q[i]*r[j];h=prod.argmin();dist=float(np.sqrt(2)*np.arccosh(np.sqrt(max(1.,prod[h]/4))))
    return dict(distance=dist,primal=float(q.min()),dual=float(r.min()),u=v[i[h]].tolist(),v=w[j[h]].tolist())


def case(arg):
    seed,floor,passes=arg;H=initial(seed);history=[]
    for k in range(passes):
        H,q,r,p,success=Local(H).run(floor);H=integer_reduce(H)[0];stats=geometry(H)
        stats['optimizer']=bool(success);history.append(stats)
        if k and abs(history[-2]['distance']-stats['distance'])<1.e-6:break
    return dict(seed=seed,H=H.tolist(),history=history)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--seeds',type=int,default=40);p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--passes',type=int,default=4);p.add_argument('--floor',type=float,default=39/32)
    a=p.parse_args();result=[];start=perf_counter()
    with ProcessPoolExecutor(a.jobs) as pool:
        for t in as_completed([pool.submit(case,(j,a.floor,a.passes)) for j in range(a.seeds)]):
            z=t.result();result.append(z);s=z['history'][-1]
            print(z['seed'],s['distance'],s['primal'],s['dual'],s['optimizer'],flush=True)
    (DATA/'reflection_extrema.json').write_text(json.dumps(dict(floor=a.floor,rows=sorted(result,key=lambda z:z['seed']),
            seconds=perf_counter()-start),separators=(',',':'))+'\n')
