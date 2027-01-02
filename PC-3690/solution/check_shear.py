"""Independent whole-torus comparisons with direct primitive sections and a Bessel minorant."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path
import json

import numpy as np
from flint import arb, arb_mat, ctx, fmpz_mat

from ambient import bounds, symm, wedge, qbounds
from box_charges import enumerate_box
from certify import CFP, PI, X2, X3, X4, X5, XI2DER, xi, J
from flat_support import DATA
from tail_bounds import split_upper


def af(x):
    v=F(x)
    return arb(v.numerator)/v.denominator


def im(rows):
    return arb_mat([[int(v) for v in r] for r in rows])


def norm(row,H):
    return sum((H[i,i]*x*x+2*x*sum((H[i,j]*row[j] for j in range(i)),arb(0))
                for i,x in enumerate(row)),arb(0))


def lower(x):
    return float(np.nextafter(float(x.lower()),-np.inf))


def levi(M,stretch,twos,hat=False):
    n=M.nrows();s=arb(twos)/2;v=-1/(2*s)+(-CFP if hat else 1/(2*s-n))
    for h,k in [(M,s),(M.inv(),arb(n)/2-s)]:
        for r in product(range(-4,5),repeat=n):
            if next((x for x in r if x),0)<=0:continue
            x=(PI*stretch*norm(r,h)).upper()
            v+=x.gamma_upper(k)/x**k
    return (v/xi(2*s)).lower()


def blocks(B,C,e,obj):
    D=B.det();t=1/D.root(6)
    A=B/D.sqrt();L=C.inv()*D.root(3)
    tlo=t/e.root(3);thi=t*e.root(3);e2=e**2;e3=e**(arb(5)/3)
    a=levi(A,e2,3);b=levi(L.inv(),e3,4)
    assert a>0 and b>0
    E3=tlo**10*levi(L,e3,5)+tlo**(arb(5)/2)*X3/X5*a*b-3*X2*thi.log()/(X4*X5)
    E1=tlo**(arb(15)/2)*levi(A,e2,5)+X3/X5*levi(L,e3,3,True)-thi.log()/X5
    return (E3 if obj==1 else arb(5).zeta()*(E1+PI*E3/15)).lower()


def origin(B,C,e,obj):
    H=arb_mat(5,5)
    for j,m in [(0,B),(2,C.inv())]:
        for k in range(m.nrows()):
            for l in range(m.ncols()):H[k+j,l+j]=m[k,l]
    vc,rc=14,6
    f1=-arb(1)/5-CFP;f3=-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER
    buckets=[arb(0),arb(0)]
    for du,mat in [(0,H),(1,H.inv())]:
        u,charge=enumerate_box(mat,bounds(vc*e)[1],bounds(rc*e)[1])
        u=im(u);m=symm(u.transpose()*mat*u)
        for p,(r,wt) in enumerate(charge,1):
            M=m if p==1 else wedge(m)
            ids=np.triu_indices(M.nrows())
            prods=r[:,ids[0]]*r[:,ids[1]]
            lo,hi=qbounds(M,prods,list(zip(*ids)))
            lo=np.nextafter(lo*bounds(e**(-p))[0],-np.inf)
            hi=np.nextafter(hi*bounds(e**p)[1],np.inf)
            # Tighter intervals are unnecessary for the independent shell sums.
            g=1<<17
            pairs=np.column_stack([np.floor(lo*g),np.ceil(hi*g)]).astype(np.int64)
            uniq,idx=np.unique(pairs,axis=0,return_inverse=True)
            sums=np.zeros(len(uniq),np.int64);np.add.at(sums,idx,wt)
            assert int(max(wt))*len(wt)<2**52 and pairs.min()>0
            for (a,b),mult in zip(uniq,sums):
                l,h=arb(int(a))/g,arb(int(b))/g;w=int(mult);buckets[p-1]+=w/l**3
                if p==1:
                    x,y=PI*l,PI*h
                    f1+=w*J(0 if du else 2.5,x)[0]
                    pos,neg=(1.5,1) if du else (1,1.5)
                    f3+=w*(J(pos,x)[0]-J(neg,y)[0]/4)
                else:
                    area=l.sqrt();j=4 if du else -1
                    f3+=w*2*J(j,2*PI*area)[0]/area
    tv,tp=split_upper(*buckets,vc,rc)
    f1=(f1+tv)/X5;f3=(f3+5*tv/4+tp)/(X5*X4)
    return (f3 if obj==1 else arb(5).zeta()*(f1+PI*f3/15)).upper()


def canon(w):
    w=tuple(map(int,w));return tuple(-v for v in w) if next(v for v in w if v)<0 else w


def parts(w):
    w=np.array(w,int).reshape(2,3)
    j=next(k for k in range(3) if w[:,k].any())
    b=canon(w[:,j]//gcd(*map(int,w[:,j])))
    i=next(i for i,v in enumerate(b) if v)
    ar=w[i]//b[i];c=abs(gcd(*map(int,ar)));a=tuple(map(int,ar//c))
    assert tuple((c*np.outer(b,a)).ravel())==tuple(w.ravel()) and c>0
    return b,a,c


@lru_cache(None)
def primitive_rows(count):
    return np.array([(i,j) for i in range(count+1) for j in range(-count,count+1)
                     if (i or j>0) and gcd(i,j)==1],np.int64)


def plane_basis(a):
    # Direct Euclidean Bezout construction: the two rows have cross product ±a.
    from sympy import gcdex
    x,y,z=a;g=gcd(x,y)
    if not g:return ((1,0,0),(0,1,0))
    p,q,h=map(int,gcdex(x,y))
    assert h==g and p*x+q*y==g
    R=((y//g,-x//g,0),(p*z,q*z,-g))
    assert tuple(np.cross(*R)) in (a,tuple(-t for t in a))
    return R


def direct_sector(a,C,e):
    V=im(plane_basis(a));G=V*C*V.transpose();r=primitive_rows(88)
    # Direct lower sum over distinct primitive rows, with the upper matrix
    # endpoint chosen separately for each signed cross product.
    w=r[:,0]*r[:,1];ng=bounds(G[0,1]);u=np.inf
    q=np.nextafter(np.nextafter(r[:,0]**2*bounds(G[0,0])[1],u)+
                   np.nextafter(2*w*np.where(w>0,ng[1],ng[0]),u),u)
    q=np.nextafter(q+np.nextafter(r[:,1]**2*bounds(G[1,1])[1],u),u)
    assert q.min()>0
    # Sum reciprocal squares down dyadically with integer accumulation.
    v=np.floor(np.nextafter((1<<36)/np.nextafter(q*q,u),-u)).astype(np.int64)
    assert int(max(v))*len(v)<2**62
    return (arb(int(v.sum()))/(1<<36)/e**2).lower()


def characteristic(x,y):
    # Schlaefli's integral for K_1 and the quadratic lower Taylor polynomial
    # for sqrt(1+u). Integrate the resulting lower bound in v=asinh(t).
    n=144;s=arb(0);x=x.upper();y=y.upper()
    for j in range(n):
        left=(arb(2*j)/n).cosh();right=(arb(2*(j+1))/n).cosh()
        def factor(z):
            return max(arb(1),(1+3/(8*z*right)-15/(128*(z*left)**2)).lower())
        s+=(-(x+y)*right).exp()*factor(x)*factor(y)
    return (2*(x*y).sqrt()*s/n).lower()


def scalar_coeffs(B,C,e,record,obj):
    D=B.det();Bi=B.inv();Ci=C.inv();cs={}
    Z=arb(5).zeta();Z4=arb(4).zeta()
    @lru_cache(None)
    def sec(a):return direct_sector(a,C,e)
    for ww in record['w1']:
        w=canon(ww);b,a,c=parts(w);u=norm(b,Bi);v=norm(a,Ci);z=2*PI*c*(u*v).sqrt()*e
        base=8*PI**2*(-z).exp()*(1+1/z)/(3*Z*D.sqrt()*e)
        dk=[d for d in range(1,c+1) if c%d==0]
        z1=base*(u/e).sqrt()/(v*e)*sum(arb(c)/d**3 for d in dk)
        z3=base*(v/e).sqrt()/(u*e)*sec(a)*sum(arb(c)/d**3 for d in dk)
        z3+=8*PI**3*arb(2).zeta()/(3*Z*Z4)*(-z).exp()*sum(arb(1)/d for d in dk)
        cs[w]=(z3 if obj==1 else Z*(z1+PI*z3/15)).lower()
    for ww in record['w2']:
        w=canon(ww);R=im(np.array(w).reshape(2,3));m=tuple(map(int,np.cross(w[:3],w[3:])))
        h=gcd(*map(abs,m));c=gcd(*map(abs,w));d=h//c
        prod=norm(m,C).sqrt()/D
        eig=Bi*R*Ci*R.transpose();tr=eig[0,0]+eig[1,1]
        delta=tr**2-4*prod**2
        da=max(arb(0),delta.lower()).sqrt().union(max(arb(0),delta.upper()).sqrt())
        s=(2*PI)*(abs((tr+da)/2)).sqrt()
        y=4*PI**2*prod/s
        arithmetic=sum(af(F(1,(i*j)**2)) for i in range(1,c+1) if c%i==0
                       for j in range(1,d+1) if d%j==0 for k in range(i) if (k*(d//j))%i==0)
        co=8*PI**3*arithmetic/(3*Z*Z4)*characteristic(e*s,e*y)
        cs[w]=(co if obj==1 else Z*PI*co/15).lower()
    return cs


def group_minimum(rows,N):
    d=len(rows[0][0]);den=1<<26
    ws=[round(v*den) for _,v in rows]
    loss=sum((abs(w-F(k,den)) for (v,w),k in zip(rows,ws)),F())
    cos=[]
    for i in range(N):
        z=(2*PI*i/N).cos()*den
        cos.append((int(z.lower().floor().unique_fmpz()),int(z.upper().ceil().unique_fmpz())))
    C=np.array(cos,dtype=int)
    assert sum(map(abs,ws))*(den+1)<2**62
    t=np.indices([N]*d,sparse=True)
    vals=np.zeros([N]*d,np.int64)
    for (v,w),k in zip(rows,ws):
        if k:vals+=C[sum(x*a for x,a in zip(v,t))%N,int(k<0)]*k
    cost=sum(abs(w)*sum(x*x for x in v) for v,w in rows)
    return max(-sum(af(abs(w)) for v,w in rows),
               (arb(int(vals.min()))/den**2-af(loss)-PI**2*af(cost)/(2*N*N)).lower())


def test(certificate,grid):
    z=json.loads(certificate.read_text());r=json.loads((DATA/z['proposal']).read_text());den=z['denominator']
    B=im(z['B_numerator'])/den;C=im(z['C_input_numerator'])/den;C=C*(B.det()/C.det()).root(3)
    e=af(z['log_radius']).exp();obj=1 if r['objective']=='E3' else 2
    CT=blocks(B,C,e,obj);zero=origin(B,C,e,obj)
    co=scalar_coeffs(B,C,e,r,obj)
    # Use the smaller of the two separately computed coefficients.
    keys=[canon(w) for w in r['w1']+r['w2']]
    u=z['unit'];kc={k:min(F(w,u),F(int((co[k]*(1<<42)).lower().floor().unique_fmpz()),1<<42))
                    for k,w in zip(keys,z['weights1']+z['weights2'],strict=True)}
    assert min(kc.values())>=0
    base=sum(kc.values(),F());p=kc.copy();ex=r['exponents']
    for vector,weight in zip(r['vectors'],r['coeff'],strict=True):
        mu=F(max(0,round(weight*(1<<22))),1<<22)
        vv={tuple(k):F(round(x*512),512) for x,k in zip(vector,ex) if round(x*512)}
        for a,x in vv.items():
            for b,y in vv.items():
                if a==b:base-=mu*x*y
                else:p[canon([i-j for i,j in zip(a,b)])]-=mu*x*y
    groups=defaultdict(list)
    for ww,h in zip(r['w1'],r['weights'],strict=True):
        w=canon(ww);b,a,c=parts(w);h=F(round(h*u),u)
        groups[0,a].append((tuple(c*y for y in b),h))
        groups[1,b].append((tuple(c*y for y in a),p.pop(w)-h))
    ans=2*CT-zero+af(base-sum(map(abs,p.values())))+sum((group_minimum(g,grid) for g in groups.values()),arb(0))
    return dict(source=certificate.name,mesh=grid,constant=lower(CT),origin=bounds(zero)[1],
                lower=lower(ans),groups=len(groups),rank1=len(r['w1']),rank2=len(r['w2']))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('certificate',type=Path);p.add_argument('--mesh',type=int,default=104);p.add_argument('--out',type=Path)
    a=p.parse_args();ctx.prec=136;z=test(a.certificate,a.mesh)
    if a.out:a.out.write_text(json.dumps(z,indent=2)+'\n')
    print(z)
