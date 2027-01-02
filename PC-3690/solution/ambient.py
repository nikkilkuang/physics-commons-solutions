"""Validated fourteen-dimensional Hessian at a ball enclosure of a critical form."""
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations,combinations_with_replacement
from math import isqrt
from pathlib import Path
import json

import numpy as np
import sympy as sp
from flint import arb,arb_mat,fmpz_mat

from certify import PI,X4,X5,all_vectors,ceil_upper
from ewald import PAIRS
from interval_value import exact_q,integer_planes
from kernel_table import FILE,phi
from lines import DATA,line
from optimize import integer_reduce
from tail_bounds import split_upper


def am(c):
    return arb_mat([[arb(int(x)) for x in row] for row in c.tolist()])


def symm(m):
    return (m+m.transpose())/2


def chol(m):
    n=m.nrows()
    v=arb_mat(n,n)
    for j in range(n):
        for k in range(j,n):
            z=m[j,k]-sum(v[i,j]*v[i,k] for i in range(j))
            if j==k:
                if not z>0:raise ValueError('Cholesky enclosure')
                v[j,j]=z.sqrt()
            else:v[j,k]=z/v[j,j]
    return v


def wedge(m):
    return arb_mat([[m[int(a),int(i)]*m[int(b),int(j)]-m[int(a),int(j)]*m[int(b),int(i)]
                     for i,j in PAIRS] for a,b in PAIRS])


def physical_directions(p):
    ident=arb_mat(np.eye(5,dtype=int).tolist())
    dirs=[]
    for k in range(1,5):
        a=np.zeros((5,5),int);a[range(k),range(k)]=1;a[k,k]=-k
        dirs.append(am(a)/arb(k*(k+1)).sqrt())
    for i,j in PAIRS:
        a=np.zeros((5,5),int);a[i,j]=a[j,i]=1
        dirs.append(am(a)/arb(2).sqrt())
    if p==2:dirs=[(wedge(ident+g)-wedge(ident-g))/2 for g in dirs]
    return dirs


def aux(m):
    mid=np.array([[float(m[i,j].mid()) for j in range(5)] for i in range(5)])
    for mul in (8,16,32,64,128,1024):
        u=sp.Matrix(np.rint(mid*mul).astype(np.int64))
        if u.is_positive_definite:break
    else:u=sp.eye(5)
    b=arb(1)/mul
    while True:
        try:
            chol(m-b*am(u));return u,b
        except ValueError:b=b*9/10


def charges(m,vcut,rcut,denominator=None):
    if denominator is None:
        u,b=aux(m)
    else:
        # This is a proposal for a tighter rational lower metric. Both checks
        # are needed before using its ellipsoids to bound the charge bank.
        mid=np.array([[float(v.mid()) for v in row] for row in m.tolist()])
        u=sp.Matrix(np.rint(mid*denominator).astype(np.int64))-4*sp.eye(5)
        assert u==u.T and u.is_positive_definite
        b=arb(1)/denominator
        chol(m-b*am(u))
    small=all_vectors(u,min(int(u[i,i]) for i in range(5)))
    amin=int(exact_q(small,u).min())
    nv=ceil_upper(arb(vcut)/b);nd=ceil_upper((arb(rcut)/b)**2)
    vmax=max(nv,(4*nd+amin**2)//(4*amin),isqrt(4*nd//3))
    rows=all_vectors(u,vmax)
    ci=np.array(u,dtype=np.int64)
    assert 25*int(abs(rows).max())**2*int(abs(ci).max())<2**63 and 10*vmax**2<2**63
    v=rows[exact_q(rows,u)<=nv]
    q=integer_planes(rows,ci,nd)
    return [(v,np.full(len(v),6,np.int64)),(q[:,:10],q[:,10])]


def bounds(x):
    return np.nextafter(float(x.lower()),-np.inf),np.nextafter(float(x.upper()),np.inf)


def qbounds(m,z,ids):
    lo=np.zeros(len(z));hi=np.zeros(len(z))
    for s,(i,j) in enumerate(ids):
        l,h=bounds(m[i,j]*(1 if i==j else 2))
        v=z[:,s]
        lo=np.nextafter(lo+np.nextafter(np.where(v>=0,l,h)*v,-np.inf),-np.inf)
        hi=np.nextafter(hi+np.nextafter(np.where(v>=0,h,l)*v,np.inf),np.inf)
    assert lo.min()>0
    return lo,hi


def accumulate(lo,hi,m,l,h):
    # m is an exact signed integer tensor with entries representable in binary64.
    lo[:]=np.nextafter(lo+np.nextafter(m*np.where(m>=0,l,h),-np.inf),-np.inf)
    hi[:]=np.nextafter(hi+np.nextafter(m*np.where(m>=0,h,l),np.inf),np.inf)


def ball_matrix(lo,hi):
    return arb_mat([[arb(float(a)).union(arb(float(b))) for a,b in zip(aa,bb)] for aa,bb in zip(lo,hi)])


def moments(table,co,wt,m,wt_types):
    d=co.shape[1]
    ids=list(combinations_with_replacement(range(d),2))
    ia,ib=np.array(ids).T
    z=co[:,ia]*co[:,ib]
    assert (int(abs(co).max())**4)*int(wt.sum())<2**52
    lo,hi=qbounds(m,z,ids)
    # Only a grouping hint. The outer endpoints over the whole group are used.
    keys=np.rint(np.log((lo+hi)/2)*1e7).astype(np.int64)
    perm=keys.argsort();keys=keys[perm]
    sz=len(ids)
    l1=np.zeros(sz);h1=l1.copy()
    l2=np.zeros((sz,sz));h2=l2.copy()
    buckets=arb(0)
    for inds in np.split(perm,np.flatnonzero(np.diff(keys))+1):
        qlo,qhi=float(lo[inds].min()),float(hi[inds].max())
        f=[arb(0),arb(0)]
        for kind,cf in wt_types:
            for o in (1,2):
                small=phi(table,kind,o,qhi,False);big=phi(table,kind,o,qlo,True)
                f[o-1]+=cf*arb(small).union(arb(big))/6
        zz=z[inds];ww=wt[inds]
        weighted=zz*ww[:,None]
        signed1=weighted.sum(axis=0)
        signed2=zz.T@weighted
        absolute1=np.abs(weighted).sum(axis=0)
        absolute2=np.abs(zz).T@np.abs(weighted)
        # Kernel values vary within each norm interval. Retain both signs.
        for lo_acc,hi_acc,total,absolute,factor in (
                (l1,h1,signed1,absolute1,f[0]),(l2,h2,signed2,absolute2,f[1])):
            positive=(absolute+total)//2
            negative=total-positive
            fl,fh=bounds(factor)
            accumulate(lo_acc,hi_acc,positive,fl,fh)
            accumulate(lo_acc,hi_acc,negative,fl,fh)
        buckets+=int(ww.sum())/(arb(6)*arb(qlo)**3)
    first=arb_mat(d,d)
    for i,(a,b) in enumerate(ids):
        first[a,b]=first[b,a]=arb(float(l1[i])).union(arb(float(h1[i])))
    return first,ball_matrix(l2,h2),buckets


def inertia(mat,shift):
    a=[[float(x).as_integer_ratio() for x in row] for row in mat]
    s,ds=float(shift).as_integer_ratio()
    den=max(ds,max(d for row in a for _,d in row))
    c=[[n*(den//d)+(s*(den//ds) if i==j else 0) for j,(n,d) in enumerate(row)] for i,row in enumerate(a)]
    signs=[1]
    for k in range(1,len(c)+1):
        det=fmpz_mat([row[:k] for row in c[:k]]).det()
        if not det:raise ArithmeticError('zero leading minor in inertia test')
        signs.append(1 if det>0 else -1)
    return sum(a!=b for a,b in zip(signs,signs[1:]))


def plucker_charges(m,vc,rc):
    from box_charges import enumerate_box
    from ewald import compound
    mid=arb_mat([[arb(float(m[i,j].mid())) for j in range(5)] for i in range(5)])
    for t in (.98,.9,.75):
        lower=mid*arb(t)
        try:chol(m-lower)
        except ValueError:continue
        u,sets=enumerate_box(lower,vc,rc)
        result=[]
        for p,(z,w) in enumerate(sets,1):
            tr=u if p==1 else compound(u)
            assert len(tr)*int(abs(tr).max())*int(abs(z).max())<2**29
            result.append((z@tr.T,6*w))
        return result
    raise ValueError('local box needs a tighter relative lower metric')


def certificate(h,objective,vc=14,rc=6,binned=False,plucker=False):
    moment_sum=moments
    if binned:
        from interval_moments import moments as moment_sum
    mid=np.array([[float(h[i,j].mid()) for j in range(5)] for i in range(5)])
    tr=am(integer_reduce(mid)[1])
    h=symm(tr.transpose()*h*tr)
    v=chol(h);iv=v.inv().transpose()
    b2=1/(X4*X5);b1=arb(0)
    if objective=='Wilson':b1=arb(5).zeta()/X5;b2=b2*PI*arb(5).zeta()/15
    table=np.load(FILE,mmap_mode='r')
    hess=arb_mat(14,14);sums=[arb(0),arb(0)]
    for dual,(m,root) in enumerate([(h,v),(symm(h.inv()),iv)]):
        ch=plucker_charges(m,vc,rc) if plucker else charges(m,vc,rc)
        for p,(co,wt) in enumerate(ch,1):
            if p==2:
                wm=wedge(m);wroot=wedge(root);weights=[(5 if dual else 4,b2)]
            else:
                wm=m;wroot=root
                weights=[(1,-b2/4 if dual else b2),(2,b2 if dual else -b2/4)]
                if objective=='Wilson':weights.append((0 if dual else 3,b1))
            zz,outer,bs=moment_sum(table,co,wt,wm,weights);sums[p-1]+=bs
            dirs=physical_directions(p)
            d=co.shape[1];ids=list(combinations_with_replacement(range(d),2))
            mats=[wroot.transpose()*s*wroot for s in dirs]
            coords=arb_mat([[m0[a,b]*(1 if a==b else 2) for a,b in ids] for m0 in mats])
            hess+=coords*outer*coords.transpose()
            zz=wroot*zz*wroot.transpose()
            mixed=[s*zz for s in dirs]
            for i in range(14):
                for j in range(i,14):
                    val=sum(mixed[i][a,b]*dirs[j][a,b] for a in range(d) for b in range(d))
                    hess[i,j]-=val
                    if i!=j:hess[j,i]-=val
    vs,ps=split_upper(*sums,vc,rc)
    tail=(abs(b1)+arb(5)/4*abs(b2))*2*(PI*(vc+1)+1)*vs+abs(b2)*50*ps
    hess=symm(hess)
    m=np.array([[float(hess[i,j].mid()) for j in range(14)] for i in range(14)])
    m=(m+m.T)/2
    err=max(sum(abs(hess[i,j]-arb(float(m[i,j]))) for j in range(14)).upper() for i in range(14))+tail
    eps=bounds(err)[1]
    n1,n2=inertia(m,-eps),inertia(m,eps)
    return dict(negative_interval=[n2,n1],operator_error=eps,numerical_eigenvalues=np.linalg.eigvalsh(m).tolist(),
                midpoint=m.tolist())


def line_ball(data,left,right):
    k,a,b,_,_=data
    x=arb(left).union(arb(right))
    scale=1/arb(int((a+b).det())).root(5)
    return (am(a)*(-2*(5-k)*x/5).exp()+am(b)*(2*k*x/5).exp())*scale


def run(index):
    row=[r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==1][index]
    data=line(row)
    roots=json.loads((DATA/'lines'/f'roots_{index:02d}.json').read_text())
    out=[]
    for r in roots:
        h=line_ball(data,*r['interval'])
        cert=certificate(h,r['objective'])
        out.append(dict(id=r['id'],objective=r['objective'],index=r['index'],interval=r['interval'],**cert))
    (DATA/'lines'/f'hess_{index:02d}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    return index,[(r['negative_interval'],r['operator_error']) for r in out]


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--start',type=int,default=0)
    ap.add_argument('--count',type=int,default=22)
    ap.add_argument('--jobs',type=int,default=5)
    args=ap.parse_args()
    with ProcessPoolExecutor(args.jobs) as pool:
        for r in pool.map(run,range(args.start,args.start+args.count)):print(r,flush=True)
