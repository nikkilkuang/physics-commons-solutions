"""Independent charge tensor identities, gamma evaluation and radial half-line checks."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np
from flint import arb, arb_poly, arb_series, ctx


def ar(q):
    q=F(q);return arb(q.numerator)/q.denominator


def tensor_rows(p,S):
    # Frobenius Parseval frame: all five projected unit diagonals and ten symmetric pairs.
    def pair(m):
        return int(np.trace(m[:p,:p]))**2,int(np.sum(m[:p,p:]**2))
    eye=np.eye(5,dtype=np.int64)
    def entry(i,j):
        o=np.zeros((5,5),np.int64);o[i,j]=1;return o
    def mixed(T):
        return 5*(S@T+T@S)-2*int(np.trace(S@T))*eye
    normal=pair(S);rot=[0,0];gl=[F(0),F(0)]
    for i,j in combinations(range(5),2):
        k=entry(i,j)-entry(j,i);t=entry(i,j)+entry(j,i)
        v=pair(S@k-k@S); w=pair(mixed(t))
        for n in range(2):rot[n]+=v[n];gl[n]+=F(w[n],50)
    for i in range(5):
        v=pair(mixed(5*entry(i,i)-eye))
        for n in range(2):gl[n]+=F(v[n],625)
    return tuple(map(F,normal+tuple(rot)+tuple(gl)))+(F(int(np.sum(S[:p,:]**2)))-F(p,5)*int(np.sum(S**2)),)


@lru_cache(2)
def verify_tensors(p):
    eye=np.eye(5,dtype=np.int64); sectors={}; traceless=[]
    for i,j in combinations(range(5),2):
        t=np.zeros((5,5),np.int64);t[i,j]=t[j,i]=1
        traceless.append(t);sec='inside' if j<p else 'cross' if i<p else 'outside'
        sectors[sec]=t
    for i in range(4):
        t=np.zeros((5,5),np.int64);t[i,i]=1;t[4,4]=-1;traceless.append(t)
    t=-p*eye;t[:p,:p]+=5*np.eye(p,dtype=np.int64);sectors['axis']=t
    rows={k:tuple(a/int((S*S).sum()) for a in tensor_rows(p,S)) for k,S in sectors.items()}
    checks=0
    for S in traceless+[a+b for a,b in combinations(traceless,2)]:
        t=int(S[:p,:p].trace());w={
            'axis':F(5*t*t,p*(5-p)), 'cross':F(2*int(np.sum(S[:p,p:]**2))),
            'outside':F(int(np.sum(S[p:,p:]**2)))-F(t*t,5-p)}
        if p>1:w['inside']=F(int(np.sum(S[:p,:p]**2)))-F(t*t,p)
        assert sum(w.values())==int((S*S).sum())
        assert tensor_rows(p,S)==tuple(sum(w[k]*v[j] for k,v in rows.items()) for j in range(7))
        checks+=1
    return rows,checks


def add(dst,k,z):dst[k]=dst.get(k,arb(0))+z


def apply(rad,p,a,b,c):
    # Explicit basis formulas for c+bD_p+aD_p^2, with no derivative recursion.
    out={};v=p-1
    for (op,h),z in rad.items():
        if op=='x':
            t=h-v
            add(out,('x',h),z*(c+b*t+a*t*t));add(out,('x',h+1),z*(-b-a*(2*t+1)));add(out,('x',h+2),z*a)
        else:
            t=h+v
            add(out,('S',h),z*(c-b*t+a*t*t));add(out,('x',0),z*(-b+a*(h+2*v)));add(out,('x',1),z*a)
    return out


def raw_heat(s,j,t):
    p=1+s//2;dual=s%2
    out={}
    if t==p-1:
        z=F(1); dim=F(5,2) if p==1 else F(3)
        for i in range(j+1):
            if i:z *= -2/(dim+i-1)
            out['x',i]=ar(z*comb(j,i)*(-(-1)**j if dual else 1))
    if t and p==1:
        out['S',1.5 if dual else 1]=arb(1)/2
        out['S',1 if dual else 1.5]=-arb((-1)**j)/2
    return out


def analytic(obj):
    pi=arb.pi();Z=arb(5).zeta();x5=3*Z/(4*pi*pi);x4=pi*pi/90;x2=pi/6
    cv,cp=(Z/x5,Z*pi/(15*x4*x5)) if obj=='Wilson' else (arb(0),1/(x4*x5))
    c=(arb.const_euler()-(4*pi).log())/2
    a=arb_series([2,1],2).zeta();xp=x2*(a[1]/a[0]-(arb.const_euler()+pi.log())/2)
    constant=cv*(-arb(1)/5-c)+cp*(-arb(5)/8-x2*(arb(1)/5+c)-xp)
    physical=[{('S',k):u for k,u in zip(indices,vals)} for indices,vals in
              [([1,1.5,2.5],[cp,-cp/4,cv]),([1.5,1,0],[cp,-cp/4,cv]),([-1],[2*cp]),([4],[2*cp])]]
    return constant,physical


def assemble(record):
    const,phys=analytic(record['objective']);ref=ar(record['ref']);c=list(map(lambda x:F(str(x)),record['coeff']))
    labels=[('heat',j,k) for j in range(record['degree']+1) for k in (0,1)]
    labels += [(op,j,k) for op in ('usual','rotation','mixed','quadratic') for j in range(record['derivative']+1) for k in (0,1)]
    if not record.get('regular',False):labels+=[('gradient',0,0),('rot-H',0,0),('mix-H',0,0)]
    labels+=[('upper',0,0)]
    assert len(labels)==len(c)
    cap=arb(0);out=[]
    for (op,j,k),mult in zip(labels,c):
        if op=='heat' and j%2:
            cap+=ar(mult)*(1 if not k else -arb(5)/6+arb.pi()/6*(1+arb(2*j)/3))
        if op=='upper':cap+=ar(mult)*(ref-const)
        if op in ('upper','rot-H','mix-H'):assert mult>=0
    for slot,f in enumerate(phys):
        p=1+slot//2; eps=1-2*(slot%2)
        tensors,_=verify_tensors(p)
        for key,m in tensors.items():
            rc=apply(f,p,-ar(m[0])/p**2,-ar(m[1])/p,0)
            for (op,j,k),mult in zip(labels,c):
                if not mult:continue
                a=b=d=arb(0)
                kernel=f if op in ('gradient','rot-H','mix-H','upper') else raw_heat(slot,j,k)
                if op=='upper':d=arb(-1)
                elif op=='heat':d=arb(1)
                elif op in ('quadratic','gradient'):b=ar(m[-1])*eps/p
                else:
                    pair=0 if op=='usual' else 1 if op in ('rotation','rot-H') else 2
                    a=ar(m[2*pair])/p**2;b=ar(m[2*pair+1])/p
                for u,z in apply(kernel,p,a,b,d).items():add(rc,u,-ar(mult)*z)
            polynomial=arb_poly([rc.get(('x',i),0) for i in range(max(v for k,v in rc if k=='x')+1)])
            gammas={j:x for (k,j),x in rc.items() if k=='S' and not x.is_zero()}
            out.append((slot,key,polynomial,gammas))
    return cap,out


@lru_cache(10000)
def sg(h,x):
    t=arb(x);return t.exp()*t.gamma_upper(h)/t**h


def radial(poly,gs,lo):
    def lower_at(x):return poly(x)+sum((v*sg(j,x) for j,v in gs.items()),arb(0))
    def count(t):
        u=t/arb.pi()
        if plane:
            r=u/2
            return (1+2*(4*r/3).sqrt())**5*(1+2*(r*r+r/3).sqrt())**5
        return (1+2*u.sqrt())**5
    plane,lo=lo
    def loss(t):
        def one(y):
            v=arb(y+1)
            absolute=sum((abs(c)*v**i for i,c in enumerate(poly)),arb(0))+sum((abs(c)*sg(j,y) for j,c in gs.items()),arb(0))
            return (-arb(y)).exp()*count(v)*absolute
        ratio=(-arb(1)).exp()*(1+1/arb(t+9))**(8+max(0,len(poly)-1));assert ratio<1
        return sum((one(y) for y in range(t,t+8)),arb(0))+one(t+8)/(1-ratio)
    extra=arb(0)
    for T in (27,35,43,51,59,67,71):
        shifted=poly(arb_poly([T,1])); low=shifted[0]+sum((min(v.lower(),arb(0))*sg(j,T) for j,v in gs.items()),arb(0))
        if low>0 and all(c>=0 for c in list(shifted)[1:]):break
        extra=loss(T)
        if extra<arb(1)/100000:break
        extra=arb(0)
    else:extra=loss(T)
    stack=[(lo,float(T))];n=0;least=arb(1<<50)
    dd=poly.derivative().derivative()
    while stack:
        l,h=stack.pop();m=(l+h)/2;rad=arb(h-l)/2
        d=dd(arb_poly([m,1]));err=sum((abs(c)*rad**i for i,c in enumerate(d)),arb(0))
        err+=sum((abs(c)*(sg(j+2,l)-2*sg(j+1,l)+sg(j,l)) for j,c in gs.items()),arb(0))
        value=min(lower_at(l).lower(),lower_at(h).lower())-rad**2*err/2
        if value>0:least=min(least,value.lower());n+=1;continue
        if h-l<2**-22:raise ArithmeticError((l,h,str(value)))
        stack.extend([(l,m),(m,h)])
    return n,T,extra.upper(),float(least)


def check(record):
    ctx.prec=168
    upper,rows=assemble(record);stats=[]
    for s,k,p,g in rows:
        z=ar(record['q'] if s<2 else record['area'])*arb.pi()*(1+s//2)
        left=int((z*(1<<20)).lower().floor().unique_fmpz())/(1<<20)
        n,t,loss,low=radial(p,g,(s>=2,left));upper+=loss
        stats.append(dict(slot=s,sector=k,leaves=n,T=t,tail_upper=float(loss),least=low))
    return dict(objective=record['objective'],tensor_tests=sum(verify_tensors(p)[1] for p in (1,2)),
                upper=float(np.nextafter(float(upper.upper()),np.inf)),stats=stats)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();z=check(json.loads(a.input.read_text()));a.out.write_text(json.dumps(z,indent=2)+'\n')
    print(z['upper'],z['tensor_tests'],sum(v['leaves'] for v in z['stats']))
