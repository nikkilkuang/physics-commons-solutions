"""Search for third-weight minima by following plane-series minima to s=5/2."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from math import pi
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import special
from scipy.linalg import expm
from scipy.optimize import minimize as optimize

from ewald import CONST2, X2, X4, X5, charges, compound, examples, generic, xi
from optimize import FRAME, compound_pullback, integer_reduce, minimize, start_form, value_grad
from reduce_search import match_d, minkowski

OUT=Path(__file__).resolve().parent/'data/parameter_continuation'


def jint(n,x):
    if n<=0:
        return special.expn(1-n,x)
    term=np.exp(-x)
    v=term/x
    for j in range(1,n):v=(term+j*v)/x
    return v


def energy_gradient(h, ell, area, vcut):
    # Only the H-dependent part of the completed series. ell is twice s.
    assert ell>=5 and int(ell)==ell
    a=1/(ell-4)
    b=-1/(ell-1)
    inv=np.linalg.inv(h)
    value=0.
    grad=np.zeros((5,5))
    for side,G in enumerate((h,inv)):
        v,z,m=charges(G,area,vcut)
        v=v.astype(float)
        z=z.astype(float)
        x=pi*np.sum((v@G)*v,axis=1)
        e=np.exp(-x)
        j1=e/x
        j15=(e+.5*np.sqrt(pi/x)*special.erfc(np.sqrt(x)))/x
        u,w=(a,b) if side==0 else (b,a)
        value+=np.sum(u*j1+w*j15)
        dv=-pi*(u*(e+j1)+w*(e+1.5*j15))/x
        M=v.T@(dv[:,None]*v)
        A=np.sqrt(np.sum((z@compound(G))*z,axis=1))
        y=2*pi*A
        n=ell-1 if side else 4-ell
        j=jint(n,y)
        d=j+y*jint(n+1,y)
        value+=np.sum(m*2*j/A)
        M+=compound_pullback(z.T@((-m*d/A**3)[:,None]*z),G)
        grad+=-inv@M@inv if side else M
    return value,grad


@lru_cache(None)
def norm(ell,area,vcut):
    a,_=energy_gradient(examples()['D5dual'],ell,area,vcut)
    assert a>0
    return a


def step(h,ell,area=3.6,vcut=9.5):
    scale=norm(ell,area,vcut)
    stats=[]
    for sweep in range(12 if ell==25 else 4):
        C=np.linalg.cholesky(h).T
        def at(t,metric=False):
            s=np.einsum('i,ijk->jk',t,FRAME)
            w,p=np.linalg.eigh(s)
            d=np.exp(w);B=p.T@C
            Z=B.T@(d[:,None]*B)
            if metric:return Z
            v,g=energy_gradient(Z,ell,area,vcut)
            diff=(w[:,None]-w)/2
            T=np.ones_like(diff)
            ids=abs(diff)>1e-8
            T[ids]=np.sinh(diff[ids])/diff[ids]
            T*=np.exp((w[:,None]+w)/2)*(B@g@B.T)
            return v/scale,np.einsum('aij,ij->a',FRAME,p@T@p.T)/scale
        z=optimize(at,np.zeros(14),method='L-BFGS-B',jac=True,bounds=[(-.24,.24)]*14,
                   options=dict(ftol=1e-14,gtol=8e-7,maxiter=65,maxls=20))
        h=integer_reduce(at(z.x,True))[0]
        stats.append(dict(it=int(z.nit),calls=int(z.nfev),scaled=float(z.fun),grad=float(np.linalg.norm(z.jac))))
        if np.max(abs(z.x))<.23999 and np.linalg.norm(z.jac)<2e-5:break
    return h,stats


def benchmark():
    from large_s import continued
    h=generic()
    D=FRAME[4]+.3*FRAME[0]+.1*FRAME[8]
    C=np.linalg.cholesky(h).T;d=C.T@D@C
    report=[]
    for n in [25,17,11,8,6,5]:
        args=(n,3.6,9.5)
        a,g=energy_gradient(h,*args)
        with_times=[]
        for _ in range(5):
            ts=perf_counter();energy_gradient(h,*args);with_times.append(perf_counter()-ts)
        eps=1e-5
        a1,_=energy_gradient(C.T@expm(eps*D)@C,*args)
        a2,_=energy_gradient(C.T@expm(-eps*D)@C,*args)
        delta=abs(np.sum(g*d)-(a1-a2)/(2*eps))/max(1.,abs(a))
        assert delta<2e-6
        if n==5:
            v2,g2=value_grad(h,'E3',3.6,9.5)
            err=abs((a+CONST2)/(X4*X5)-v2)
            assert err<2e-12 and np.linalg.norm(g/(X4*X5)-g2)<2e-11
        else:
            v=continued(h,n/2,3.6,9.5)[1]
            fact=float(xi(n)*xi(n-1))
            offset=X2*(1/(n-5)-1/n)-5/6*(1/(n-4)-1/(n-1))
            err=abs((a+offset)/fact-v)/max(1.,abs(v))
            assert err<2e-11
        report.append(dict(ell=n,median=float(np.median(with_times)),relative_directional_error=float(delta),
                           split_check_error=err))
    (OUT/'benchmark.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report,flush=True)


def random_offset(h,rng,r):
    C=np.linalg.cholesky(h).T
    y=rng.normal(size=14);S=np.einsum('i,ijk->jk',y/np.linalg.norm(y),FRAME)
    return C.T@expm(r*S)@C


def run(seed):
    saved=OUT/f'chain_{seed:05}.json'
    previous=None
    if saved.exists():
        previous=json.loads(saved.read_text())
        if previous['stages'][0]['iterates'][-1]['grad']<2.e-5:
            return previous['match']
    rng=np.random.default_rng(np.random.SeedSequence([3690,53001,seed]))
    if seed%4==0:
        from frame_edge_cover import full_domain
        B=full_domain(int(rng.integers(612)))
        weights=rng.dirichlet(np.full(15,.3))
        X=np.einsum('i,ijk->jk',weights,B);A=X*(4/np.linalg.det(X))**.2
        U=np.eye(5);U[:,4]=.5
        h=U.T@A@U
        if seed%8:h=np.linalg.inv(h)
        family='five-coordinate glue'
    elif seed%4==1:
        name=list(examples())[(seed//4)%7]
        h=random_offset(examples()[name],rng,rng.uniform(.08,.8));family='perturbed '+name
    else:h,family=start_form(12001+seed)
    h=integer_reduce(h)[0]
    origin=h.tolist()
    stages=[]
    t=perf_counter()
    for ell in [25,17,11,8,6,5]:
        if stages:h=random_offset(h,rng,.018)
        h,rows=step(h,ell)
        stages.append(dict(ell=ell,H=h.tolist(),iterates=rows))
    h,fine=minimize(h,'E3',4.8,12.,60,6e-7)
    um=minkowski(h);G=um.T@h@um
    match=None;mt=None;d=None
    for du in (False,True):
        mat,dist=match_d(G,du)
        if mat is not None:
            match='D5dual' if du else 'D5';mt=(um@mat).tolist();d=dist
            break
    rec=dict(seed=seed,family=family,initial=origin,stages=stages,H=h.tolist(),fine=fine,
             minkowski=um.tolist(),match=match,change=mt,distance=d,seconds=perf_counter()-t)
    if previous is not None:
        assert np.allclose(previous['initial'],rec['initial'],rtol=0.,atol=1.e-12)
        archive=OUT/'first_pass';archive.mkdir(exist_ok=True)
        old=archive/saved.name
        if not old.exists():old.write_bytes(saved.read_bytes())
    tmp=saved.with_suffix('.new')
    tmp.write_text(json.dumps(rec,separators=(',',':'))+'\n');tmp.replace(saved)
    print(seed,match,fine['value'],fine['norm'],round(rec['seconds'],2),flush=True)
    return match


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--benchmark',action='store_true');parser.add_argument('--count',type=int)
    parser.add_argument('--first',type=int,default=0);parser.add_argument('--jobs',type=int,default=1)
    q=parser.parse_args();OUT.mkdir(exist_ok=True)
    if q.benchmark:benchmark()
    if q.count:
        with ProcessPoolExecutor(q.jobs) as ex:
            for _ in ex.map(run,range(q.first,q.first+q.count)):pass
