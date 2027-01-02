"""Certified radial monotonicity in full-dimensional balls around both D orbits."""
import argparse
import json
from functools import lru_cache
from math import factorial

import numpy as np
import sympy as sp
from flint import arb

from ambient import am,bounds
from box_charges import enumerate_box
from certify import PI,X4,X5,lattices,integer_multiple,ceil_upper
from ewald import compound
from lines import DATA


def tangents():
    a=np.diag([4,-1,-1,-1,-1])
    b=np.diag([1,0,-1,0,0]);b[0,1]=b[1,0]=1
    c=np.zeros((5,5),dtype=np.int64)
    c[0,1]=c[1,0]=c[1,2]=c[2,1]=c[2,0]=c[0,2]=1
    return [a,b,c]


def induced(a,p):
    if p==1:return a
    ident=np.eye(5,dtype=np.int64)
    diff=compound(ident+a)-compound(ident-a)
    assert np.all(diff%2==0)
    return diff//2


def moment_rows(b,vc,rc):
    c=b.T*b
    scale=1/arb(int(c.det())).root(5)
    u,packet=enumerate_box(am(c)*scale,vc+1,rc+1)
    raw=np.array(b,dtype=np.int64)
    assert 5*int(abs(raw).max())*int(abs(u).max())<2**28
    physical=raw@u
    result=[]
    for p,(rows,wt) in enumerate(packet,1):
        transform=physical if p==1 else compound(physical)
        assert transform.shape[1]*int(abs(rows).max())*int(abs(transform).max())<2**22
        mat=rows@transform.T
        norm=(mat*mat).sum(axis=1)
        assert 10*int(abs(mat).max())**2<2**48
        # Take complete integer norm shells through an upward-rounded cutoff.
        cut=ceil_upper((arb(vc) if p==1 else arb(rc)**2)/scale**p)
        assert cut*scale**p < (arb(vc+1) if p==1 else arb(rc+1)**2)
        keep=norm<=cut
        mat,norm,wt=mat[keep],norm[keep],wt[keep]
        keys,idx=np.unique(norm,return_inverse=True)
        assert len(wt)*int(wt.max())<2**52
        masses=np.zeros(len(keys),dtype=np.int64);np.add.at(masses,idx,wt)
        moment=[]
        for direction in tangents():
            A=induced(direction,p)
            m=mat.shape[1]
            assert m**4*int(abs(mat).max())**2*max(1,int(abs(A).max()))**3<2**61
            xy=mat@A
            first=(mat*xy).sum(axis=1)
            second=(xy*xy).sum(axis=1)
            third=((xy@A)*xy).sum(axis=1)
            summed=[]
            # Signed moment aggregation uses Python integers.
            for vals in [first.astype(object)**3,first.astype(object)*second,third]:
                zz=np.zeros(len(keys),dtype=object)
                np.add.at(zz,idx,wt.astype(object)*vals)
                summed.append(zz)
            moment.append(summed)
        result.append((scale**p,keys,masses,moment))
    return result


@lru_cache(None)
def radial_coeff(n):
    a=[1]
    for j in range(n):
        b=[0]*(j+2)
        for h,w in enumerate(a):
            b[h]+=(2*j+1-h)*w
            b[h+1]+=w
        a=b
    return a


def kernels(q, m, p, order):
    # Absolute values (-1)^k f^(k), k=0,...,order, for a positive kernel.
    x=PI*q if p==1 else 2*PI*q.sqrt()
    start=.5 if m%1 else min(m,0) if m<0 else 1
    if m==0:start=0
    if start==.5:
        j=(PI/x).sqrt()*x.sqrt().erfc()
    elif start==-1:
        j=(-x).exp()+x*(-x).ei()
    elif start==0:
        j=-(-x).ei()
    else:
        j=(-x).exp()/x
    js={start:j};ex=(-x).exp();k=start
    while k<m+order:
        js[k+1]=(ex+arb(k)*js[k])/x;k+=1
    if p==1:return [PI**k*js[m+k] for k in range(order+1)]
    return [2*q.sqrt()**(-2*k-1)*sum(t*x**h*js[m+h] for h,t in enumerate(radial_coeff(k)))/2**k
            for k in range(order+1)]


def radial_tail(r,delta,n,ell,p,b,vc,rc):
    positive=(-(r+delta)*b).exp()*(delta*b).cos()
    assert positive>0
    if p==1:
        z=PI*positive;t=arb(vc)
        N=(1+2*(t+1).sqrt()/ell)**5
        ratio=(-z).exp()*((t+2)/(t+1))**arb('2.5')
        assert z*t-3>1
    else:
        z=2*PI*positive.sqrt();t=arb(rc)
        N=(1+4*(t+1).sqrt()/ell)**5*(1+2*(t+1)/ell**2+2*(t+1).sqrt()/ell)**5
        ratio=(-z).exp()*((t+2)/(t+1))**arb('7.5')
        assert (z*t-3)*positive.sqrt()*t>2
    assert ratio<1
    return factorial(n)*N*(-z*t).exp()/((1-ratio)*delta**n)


def finite(shells,dual,r,vc,rc,cubics=True):
    # Target kernels sum at a fixed rank/metric, with output in physical units.
    three=[[arb(0) for _ in range(3)] for o in range(2)]
    fourth=[arb(0),arb(0)]
    ell=(shells[0][0]*int(shells[0][1][0])).sqrt()
    for p,(scale,keys,masses,moment) in enumerate(shells,1):
        b=(arb(p*(5-p))/5).sqrt();h=arb(p*(5-p))/20
        expand=(b*r).exp()
        kernel_types=[(4 if dual else -1,0,1)] if p==2 else [
            (0 if dual else 2.5,1,0),(1,0,-.25 if dual else 1),(1.5,0,1 if dual else -.25)]
        for m,e1,e3 in kernel_types:
            c3=arb(e3)/(X4*X5)
            weights=[c3,arb(5).zeta()*(arb(e1)/X5+PI*c3/15)]
            jets=[arb(0) for _ in range(3)]
            rem=arb(0)
            for idx,key in enumerate(keys):
                q=int(key)*scale
                if cubics:
                    vals=kernels(q,m,p,3)
                    for t in range(3):
                        a,bb,c=[int(z[idx]) for z in moment[t]]
                        jets[t]+=-a*scale**3*vals[3]+3*bb*scale**2*vals[2]-c*scale*vals[1]
                vals=kernels(q/expand,m,p,4)
                rem+=int(masses[idx])*sum(s*(q*expand)**k*vals[k]
                                           for k,s in enumerate([0,1,7,6,1]) if k)
            rem*=h*b**2
            rem+=radial_tail(r,arb('.25'),4,ell,p,b,vc,rc)
            if cubics:
                tail=radial_tail(arb(0),arb('.25'),3,ell,p,b,vc,rc)
                for t,dr in enumerate(tangents()):
                    jets[t]+=arb(0,tail*arb(int((dr*dr).sum()))**arb('1.5'))
            for ob,weight in enumerate(weights):
                fourth[ob]+=abs(weight)*rem
                if cubics:
                    for t in range(3):
                        three[ob][t]+=(-1 if dual else 1)*weight*jets[t]
    return three,fourth


def margin(hess,coef,quartic,r):
    # trace-free diagonal and off-diagonal Frobenius norms d,o with d^2+o^2=1.
    low=[]
    a,b,c=[abs(x) for x in coef]
    for i in range(512):
        u=(arb(i)/512).union(arb(i+1)/512)
        d=(arb(i)/512).sqrt().union((arb(i+1)/512).sqrt())
        o=(1-arb(i+1)/512).sqrt().union((1-arb(i)/512).sqrt())
        cubic=3/arb(20).sqrt()*(a*d**3+c*o**3)+(arb(3)/10).sqrt()*b*d*o**2
        val=hess[0]*u+hess[1]*(1-u)-r*cubic/2-r*r*quartic/6
        low.append(val.lower())
    return min(low)


def run(vc,rc):
    bases=[lattices()[name] for name in ['D5','D5dual']]
    sh=[moment_rows(b,vc,rc) for b in bases]
    certs=json.loads((DATA/'certificates.json').read_text())['forms']
    out=[]
    for dual_base,name in enumerate(['D5','D5dual']):
        # Obtain cubic coefficients once at the undeformed metric.
        sums=[finite(sh[d^dual_base],d,arb(0),vc,rc)[0] for d in (0,1)]
        coeff=[[sum(v[o][j] for v in sums)/a for j,a in enumerate((60,1,6))] for o in range(2)]
        h=[[arb(v) for v in certs[name][obj][1:]] for obj in ['E3','Wilson']]
        best=[None,None]
        for n in range(1,33):
            r=arb(n)/128
            qs=[finite(sh[d^dual_base],d,r,vc,rc,False)[1] for d in (0,1)]
            fourth=[sum(v[o] for v in qs) for o in (0,1)]
            lo=[margin(h[o],coeff[o],fourth[o],r) for o in (0,1)]
            for o in (0,1):
                if lo[o]>0:
                    best[o]=dict(radius=f'{n}/128',margin=bounds(lo[o])[0],
                                 fourth=bounds(fourth[o])[1])
            if max(lo)<=0:break
        assert all(best)
        print(name,[[str(v) for v in c] for c in coeff],best,flush=True)
        out.append(dict(lattice=name,cubics=[[str(v) for v in w] for w in coeff],certificates=best))
    return dict(vector=vc,area=rc,results=out)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--vector',type=int,default=20);ap.add_argument('--area',type=int,default=10)
    a=ap.parse_args()
    (DATA/'d_balls.json').write_text(json.dumps(run(a.vector,a.area),indent=2)+'\n')
