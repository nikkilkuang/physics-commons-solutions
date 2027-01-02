"""Recheck a complete rank-five mark census with chord errors for whole angular ordinates."""
import argparse
import json
import hashlib
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from functools import lru_cache
from math import comb, ceil
from pathlib import Path

from flint import arb, arb_mat, arb_poly, ctx

from ambient import bounds
from flat_support import DATA
from polar_proof import Proof
from verify_spectral import A, PI


@lru_cache(64000)
def gamma_value(j,w):
    x=arb(w)
    return x.exp()*x.gamma_upper(arb(j))/(x**arb(j))


@lru_cache(16000)
def matrix(a,b,d):
    # Basis from degree elevation of (a+(b-a)t)^k. This is distinct from
    # the formula involving the multiset of the two endpoint coordinates.
    a,b=arb(a),arb(b)
    return arb_mat([[sum((A(F(comb(k,j)*comb(i,j),comb(d,j)))*(b-a)**j*a**(k-j)
                          for j in range(min(k,i)+1)),arb(0)) for k in range(d+1)] for i in range(d+1)])


def angular_ranges(proof,s,l,h):
    degree=1+s//2
    q0,q1=proof.qL,proof.qH
    low,high=arb(l)/(degree*PI),arb(h)/(degree*PI)
    same=(s%2==proof.o)
    def bound(a,b):
        if a>1 or b<0 or a>b:return []
        return [(max(0.,bounds(a)[0]),min(1.,bounds(b)[1]))]
    if degree==2:
        if same:
            return [(1.,1.)]+bound(arb(0),1-proof.ar[1-proof.o]**2/(q1*high**2))
        return [(0.,0.)]+bound(proof.opp/(q1*high**2),arb(1))
    if not same:
        D=int((q1*high).sqrt().upper().ceil().unique_fmpz())
        return [piece for j in range(D+1) for piece in bound(j*j/(q1*high),j*j/(q0*low))]
    cap=(1-proof.ar[proof.o]**2/(q1*high)).upper()
    for j in range(1,5):
        def val(t):return (t+2*(j*j-1)+(j*j-1)**2/t)/(4*j*j)
        cap=min(cap,max(val(low/q1).upper(),val(high/q0).upper()))
    return bound(arb(0),cap)+([(1.,1.)] if not high<16*q0 else [])


def kernel_data(fun,l,h):
    keys=sorted(set().union(*(v.k for v in fun)))
    z=arb(l);w=arb(h);mid=(z+w)/2;half=(w-z)/2
    C=arb_mat([[v.k.get(j,arb(0)) for j in keys] for v in fun])
    K0=arb_mat([[gamma_value(j,l),gamma_value(j,h)] for j in keys])
    ends=arb_mat([[v.p(z),v.p(w)] for v in fun])+C*K0
    seconds=[v.p.derivative().derivative()(arb_poly([mid,half])) for v in fun]
    n=max(1,max(map(len,seconds)))
    poly=arb_mat([[p[i] for i in range(n)] for p in seconds])
    return ends,poly,C,[gamma_value(j+2,l)-2*gamma_value(j+1,l)+gamma_value(j,l) for j in keys]


def finite_sign(proof,s,T):
    p=1+s//2;start=bounds(p*PI*(proof.flo[s] if p==1 else proof.ar[s%2]))[0]
    # Closed elementary cells of width close to .71, followed by adaptive bisection.
    n=ceil((T-start)/.71);xs=[start+(T-start)*j/n for j in range(n)]+[float(T)]
    assert xs[0]<=start and all(l<h for l,h in zip(xs,xs[1:]))
    todo=[(l,h,0) for l,h in zip(xs,xs[1:])]
    nr=na=0;least=1.e80
    while todo:
        l,h,d=todo.pop()
        if d>=36:raise ArithmeticError(('scalar sign',s,l,h))
        E,P,C,M=kernel_data(proof.residual[s],l,h)
        factor=(arb(h)-arb(l))**2/8
        domains=angular_ranges(proof,s,l,h)
        work=[(a,b,0) for a,b in domains];minimum=1.e80;num=0;ok=True
        while work:
            a,b,dep=work.pop()
            B=matrix(a,b,proof.S)
            ends=B*E;pol=B*P;ker=B*C
            vals=[]
            for i in range(B.nrows()):
                upper=sum((abs(pol[i,j]) for j in range(pol.ncols())),arb(0))
                upper+=sum((abs(ker[i,j])*m for j,m in enumerate(M)),arb(0))
                vals.append(min(ends[i,0].lower(),ends[i,1].lower())-factor*upper)
            if all(v>0 for v in vals):
                minimum=min(minimum,bounds(min(v.lower() for v in vals))[0]);num+=1;continue
            if a==b or dep>=12 or vals[0]<=0 or vals[-1]<=0:ok=False;break
            mid=(a+b)/2
            work.extend([(a,mid,dep+1),(mid,b,dep+1)])
        if ok:least=min(least,minimum);na+=num;nr+=1
        else:
            mid=(l+h)/2;todo.extend([(l,mid,d+1),(mid,h,d+1)])
    return dict(radial=nr,angular=na,min_sign=least)


def infinite(proof,s,T):
    functions=proof.residual[s]
    for i in range(23):
        l=float(F(i,23));h=float(F(i+1,23))
        # Consecutive binary64 cut endpoints are shared exactly, including zero and one.
        B=matrix(l,h,proof.S)
        for k in range(proof.S+1):
            coeff=[B[k,j] for j in range(proof.S+1)]
            poly=sum((u.p*c for u,c in zip(functions,coeff)),arb_poly([]))(arb_poly([T,1]))
            if not all(v>=0 for v in list(poly)[1:]):return False
            keys=set().union(*(u.k for u in functions));lower=poly[0]
            for j in keys:
                c=sum((z*u.k.get(j,arb(0)) for u,z in zip(functions,coeff)),arb(0))
                lower+=min(arb(0),c.lower())*gamma_value(j,T)
            if not lower>0:return False
    return True


def mark(proof,l,h,goal):
    r=proof.combination(proof.o,[arb(1)]*(proof.S+1))
    todo=[(l,h,0)];ans=[]
    while todo:
        a,b,d=todo.pop();val=proof.constant
        for n in range(1,4):
            x=PI*n*n*arb(a).union(arb(b));lo,hi=bounds(x)
            middle=(arb(lo)+arb(hi))/2;half=(arb(hi)-arb(lo))/2
            shifted=r.p(arb_poly([middle,half]))
            radius=sum((abs(u) for u in list(shifted)[1:]),arb(0))
            ran=shifted[0]+arb(0,radius.upper())
            for j,c in r.k.items():ran+=c*gamma_value(j,lo).union(gamma_value(j,hi))
            val+=(-x).exp()*ran
        if val>goal:ans.append(bounds(val)[0]);continue
        if d>35:raise ArithmeticError(('marked',a,b))
        mid=(a+b)/2;todo.extend([(a,mid,d+1),(mid,b,d+1)])
    return min(ans),len(ans)


def verify_file(task):
    file,goal=task;ctx.prec=192
    src=json.loads(file.read_text());z=src['spec'];m=Proof(z)
    assert m.N==3 and z['orientation'] in (0,1)
    l,h=bounds(m.qL)[0],bounds(m.qH)[1]
    value,nmarks=mark(m,l,h,A(goal))
    checks=[]
    for s in range(4):
        for T in (71,89,103,147,205,301,513,1025):
            if infinite(m,s,T):break
        else:raise ArithmeticError(('tail',file,s))
        checks.append(dict(T=T,**finite_sign(m,s,T)))
    return dict(file=file.name,source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),goal=str(goal),lo=str(F(str(z['lo']))),hi=str(F(str(z['hi']))),other=str(F(str(z['other']))),
                obj=z['obj'],orientation=z['orientation'],value=value,parts=nmarks,signs=checks,
                heat=z['degree'],order=z['order'],mixed=z['mixed'])


def cover(rows,obj,goal,floor_test=None):
    low=F(37,32) if obj=='E3' else F(75,64);high=F('1.414125')
    ends=sorted({low,high}|({floor_test} if floor_test is not None else set())|{v for z in rows for k in ['lo','hi','other'] if low<(v:=F(z[k]))<high})
    count=other=0;used=set();mind=100
    for a,b in zip(ends,ends[1:]):
        for c,d in zip(ends,ends[1:]):
            if floor_test is not None and min(b,d)>floor_test:continue
            r=[(a,b),(c,d)]
            usable=[z for z in rows if z['obj']==obj and
                    F(z['lo'])<=r[z['orientation']][0] and r[z['orientation']][1]<=F(z['hi']) and
                    F(z['other'])<=r[1-z['orientation']][0] and F(z['value'])>goal]
            assert usable,(obj,r)
            z=max(usable,key=lambda z:z['value'])
            count+=1;other+=int(r[z['orientation']][0]>r[1-z['orientation']][0])
            used.add(z['file']);mind=min(mind,z['value'])
    return dict(rectangles=count,marked_longer=other,files=len(rows),used=sorted(used),least= float(mind),edges=list(map(str,ends)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('objective',choices=['E3','Wilson']);p.add_argument('--goal',required=True)
    p.add_argument('--floor-test',type=F);p.add_argument('--jobs',type=int,default=3);p.add_argument('--additional',nargs='*',type=Path,default=[]);p.add_argument('--out',type=Path)
    a=p.parse_args();g=F(a.goal);paths=sorted((DATA/f'polar_survey_{float(g):g}').glob('*.json'))+a.additional
    if a.floor_test is not None:
        paths=[p for p in paths if F(str(json.loads(p.read_text())['spec']['hi']))<=a.floor_test]
        assert a.out is not None
    out=a.out or DATA/f'polar_verified_{a.objective}.json';cache=out.parent/(out.stem+'_parts');cache.mkdir(exist_ok=True)
    def current(path):
        cached=cache/path.name
        if not cached.exists():return False
        z=json.loads(cached.read_text())
        return z.get('source_sha256')==hashlib.sha256(path.read_bytes()).hexdigest() and z.get('goal')==str(g)
    todo=[(path,g) for path in paths if not current(path)];rows=[]
    with ProcessPoolExecutor(a.jobs) as pool:
        for z in pool.map(verify_file,todo):
            (cache/z['file']).write_text(json.dumps(z)+'\n');print(z['file'],z['value'],sum(r['radial'] for r in z['signs']),flush=True)
    rows=[json.loads((cache/f.name).read_text()) for f in paths]
    res=cover(rows,a.objective,g,a.floor_test)
    out.write_text(json.dumps(dict(census=res,witnesses=rows),indent=2)+'\n')
    print({k:v for k,v in res.items() if k not in ('used','edges')},flush=True)
