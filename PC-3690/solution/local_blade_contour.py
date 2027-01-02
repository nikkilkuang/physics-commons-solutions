"""Arc mass bounds using the real part of the compressed vector form on each plane."""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
import json

from flint import arb,ctx
import numpy as np
from scipy.optimize import linprog

from ambient import bounds
from radial_contour import DEN,OUT,SCALE,exact,mass_piece,table_mass,quadratic_floor


def pair_bins(n,k):
    for j in range(n):
        lo=F(2*j-n,n);hi=F(2*j+2-n,n)
        s=min(abs(lo),abs(hi)) if lo*hi>0 else F(0)
        for t in range(k):
            a,b=F(t,k),F(t+1,k)
            if s*s+a*a>1:continue
            yield lo,hi,a,b


def plane_mass(angle,a,b,ob,ns,nd):
    re=exact(a)*angle.cos();im=exact(b)*angle.sin()
    bs=(arb(6)/5).sqrt();bd=arb(2).sqrt()
    b1=(arb(4)/5).sqrt();assert im*b1<arb.pi()/2
    ranges=[];features=[];data=[];ids=[]
    for l,h,v,w in pair_bins(ns,nd):
        t=exact(l).union(exact(h));vmax=min(exact(w),(1-t**2).abs_upper().sqrt().upper())
        if l<=0<=h:vmax=exact(w)
        c=((im*bs*t).cos()+(im*bd*vmax).cos())/2
        # The eigenvalues of the vector generator have modulus at most sqrt(4/5).
        c=max(c.lower(),(im*b1).cos().lower()**2)
        indices=[];energy=arb(0)
        for du in (0,1):
            low=(((1-2*du)*re*bs*t).exp()*c).lower()
            idx=int((low*SCALE).floor().unique_fmpz())
            assert idx>=24,(idx,angle,l,h,v,w)
            indices.append(idx);energy+=table_mass(ob,2,idx,bool(du))
        data.append(energy);ids.append(indices)
        ranges.append((exact(l),exact(h),exact(v),exact(w)))
        u=float((l+h)/2);z=float((v+w)/2)
        features.append((1,u,u*u,z*z))
    mat=np.array(features);yy=np.array([float(t.upper()) for t in data])
    sol=linprog([1.,0.,.25,.25],A_ub=-mat,b_ub=-yy,bounds=[(None,None)]*4,method='highs')
    assert sol.success
    bn,cn,dn=map(int,np.rint(sol.x[1:]*DEN))
    B,C,D=map(lambda x:arb(x)/DEN,(bn,cn,dn))
    const=max((m-quadratic_floor(B,C,l,h)-min((D*v*v).lower(),(D*w*w).lower())).upper()
              for m,(l,h,v,w) in zip(data,ranges))
    total=const+(C+D)/4
    return dict(b=bn,c=cn,d=dn,den=DEN,indices=ids,upper=bounds(total)[1])


def build(a,b,bins,ns,nd):
    name=f'blade_contour_{a.numerator}_{a.denominator}_{b.numerator}_{b.denominator}_{bins}_{ns}_{nd}.json'
    dest=OUT/name
    if dest.exists():return json.loads(dest.read_text())
    all_rows=[]
    for j in range(bins):
        th=arb.pi()*arb(j).union(arb(j+1))/(2*bins)
        all_rows.append([[mass_piece(1,th,a,b,ob,ns),plane_mass(th,a,b,ob,ns,nd)] for ob in (0,2)])
        if j%16==15:print(j+1,bins,flush=True)
    doc=dict(a=str(a),b=str(b),bins=bins,phases=ns,diffs=nd,grid=SCALE,rows=all_rows)
    f=dest.with_suffix('.pending');f.write_text(json.dumps(doc,separators=(',',':'))+'\n');f.replace(dest)
    return doc


def simple_tail(doc,r,n):
    # Cauchy majorants for unit-direction symmetric multilinear coefficients.
    from math import factorial
    r=exact(r);a,b=exact(F(doc['a'])),exact(F(doc['b']))
    ans=[]
    for ob in (0,2):
        coeff=[arb(0),arb(0)]
        for j,banks in enumerate(doc['rows']):
            th=arb.pi()*arb(j).union(arb(j+1))/(2*doc['bins'])
            M=sum(arb(z['upper']) for z in banks[ob//2])
            R=(b*b+(a*a-b*b)*th.cos()**2).sqrt()
            speed=(b*b+(a*a-b*b)*th.sin()**2).sqrt()
            x=r/R
            # Sum k and k(k-1) for k>=n+1. The extra 1/R is from dz/z.
            g=x**(n-1)*((n+1)/(1-x)+x/(1-x)**2)
            h=x**(n-1)*(n*(n+1)/(1-x)+2*(n+1)*x/(1-x)**2+2*x**2/(1-x)**3)
            for l,z in enumerate((g,h)):coeff[l]+=M*speed*z/(doc['bins']*R**3)
        ans.append([bounds(v)[1] for v in coeff])
    return ans


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--a',default='2');p.add_argument('--b',default='3/2')
    p.add_argument('--angles',type=int,default=48);p.add_argument('--phases',type=int,default=44)
    p.add_argument('--diffs',type=int,default=14)
    z=p.parse_args();ctx.prec=160
    doc=build(F(z.a),F(z.b),z.angles,z.phases,z.diffs)
    for r in (F(9,16),F(5,8),F(3,4)):
        print(r,simple_tail(doc,r,10),flush=True)
