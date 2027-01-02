"""Cross-check one complete shear torus with a directed periodic grid and interpolation."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx, fmpz_mat

from ambient import bounds
from certify import PI, X2, X3, X4, X5
from check_shear import af, canon, im, norm, origin, parts, scalar_coeffs
from shear_certificate import constant, epstein_lower
from shear_grid import CG, WG, box_grid, cosine_table


def bessel_low(order,z):
    """Global lower sums from the Laplace representation, Taylor-expanded under the gamma density."""
    product=arb(1); polynomial=arb(1); best=arb(0)
    for j in range(9):
        if j:
            product *= (arb(order)-arb(1)/2-j+1)*(arb(order)+arb(1)/2+j-1)/(2*j*z)
            polynomial += product
        # The sign of the next binomial coefficient is the global Taylor-remainder sign.
        term=Fraction(1)
        for k in range(j+1): term*=Fraction(order)-Fraction(1,2)-k
        if term>0: best=max(best,polynomial.lower())
    return ((PI/(2*z)).sqrt()*(-z).exp()*best).lower()


def reciprocal(B,C,keys,obj):
    D=B.det(); invb=B.inv(); invc=C.inv(); Z5=arb(5).zeta(); Z4=arb(4).zeta()
    @lru_cache(None)
    def section(a):
        h,u=fmpz_mat([[x] for x in a]).hnf(transform=True)
        assert list(h.entries())==[1,0,0] and abs(u.det())==1
        V=im(u.tolist()[1:]); M=V*C*V.transpose(); v=M.det().sqrt()
        return (epstein_lower(M/v,1.5)/v**(arb(3)/2)).lower()
    out={}
    for w in keys:
        cross=tuple(map(int,np.cross(w[:3],w[3:])))
        content=gcd(*map(abs,w)); dsum=lambda e:sum(arb(1)/i**e for i in range(1,content+1) if content%i==0)
        v1=arb(0)
        if not any(cross):
            b,a,c=parts(w); u=norm(b,invb);v=norm(a,invc); z=2*PI*c*(u*v).sqrt()
            k1=bessel_low(1,z); k2=bessel_low(2,z); common=16*PI**2/(3*Z5*D.sqrt());sec=section(a)
            assert sec>0
            v1=common*(v/u).sqrt()*k1*c*dsum(2)
            v3=(common/(D**2*u*v)*k2*c*c*dsum(4)
                +4*PI**2*arb(3).zeta()*D.sqrt()/(3*Z5*Z4)*sec*z*k1*dsum(2))
        else:
            line=gcd(*map(abs,cross)); d=line//content; R=im([w[:3],w[3:]])
            M=invb*R*invc*R.transpose();rec=M.det().sqrt();s=2*PI*(M[0,0]+M[1,1]+2*rec).sqrt()
            ni=[x//line for x in cross];sq=norm(ni,C)
            weight=sum(af(Fraction(1,(i*j)**3)) for i in range(1,content+1) if content%i==0
                       for j in range(1,d+1) if d%j==0 for k in range(i) if (k*(d//j))%i==0)
            v3=4*PI**2*D.sqrt()*weight/(3*Z5*Z4*sq*sq.sqrt())*(s*bessel_low(1,s)+4*PI**2*rec*bessel_low(0,s))
        out[w]=(v3 if obj==1 else Z5*(v1+PI*v3/15)).lower()
    return out


def reciprocal_ct(B,C,obj):
    D=B.det(); h=D.root(6)
    H=C/D.root(3); K=B.inv()*D.sqrt()
    ep=lambda M,s,hat=False:epstein_lower(M,s,arb(1),hat)
    a,b=ep(H.inv(),2),ep(K,2)
    assert a>0 and b>0
    c3=h**-15+X4*a*b/(X5*h**5)+X3*X2*ep(H,1.5,True)/(X5*X4)+2*X2*h.log()/(X5*X4)
    c1=ep(H,2.5)/h**5+X2*ep(K,1,True)/X5+3*h.log()/(2*X5)
    return (c3 if obj==1 else arb(5).zeta()*(c1+PI*c3/15)).lower()


def audit(z,N,cap):
    ctx.prec=160;start=perf_counter();obj=1+int(z['objective']=='Wilson');den=z['denominator']
    B=im(z['B_numerator'])/den;C=im(z['C_input_numerator'])/den;C=C*(B.det()/C.det()).root(3)
    keys=[canon(f) for f in z['frequencies']];assert len(set(keys))==len(keys) and all(max(map(abs,k))<=2 for k in keys)
    if z['dual']:
        co=reciprocal(B,C,keys,obj);ct=reciprocal_ct(B,C,obj);f0=origin(B.inv(),C.inv(),arb(1),obj)
    else:
        record={'w1':[],'w2':[]}
        for k in keys:record['w2' if any(np.cross(k[:3],k[3:])) else 'w1'].append(k)
        co=scalar_coeffs(B,C,arb(1),record,obj);ct=constant(B,C,arb(0))[obj];f0=origin(B,C,arb(1),obj)
    load=np.array([max(0,int((co[k]*WG).lower().floor().unique_fmpz())) for k in keys],np.int64)
    threshold=int(((af(z['goal'])+f0-2*ct)*WG).upper().ceil().unique_fmpz())-sum(map(int,load))
    freq=np.asarray(keys,dtype=np.int64)
    total=sum(int(w)*(1+5*sum(v*v for v in k)) for w,k in zip(load,keys))
    assert total*(CG+1)<2**61 and abs(threshold*CG)<2**61
    build=perf_counter()-start;at=perf_counter()
    n,g,b,vertices,depth,low,*_=box_grid(freq,load,cosine_table(N),2,threshold*CG,cap)
    return dict(id=z['id'],objective=z['objective'],goal=z['goal'],N=N,lower_ct=bounds(ct)[0],origin_upper=bounds(f0)[1],
                nodes=n,leaves=g,open=b,vertices=vertices,grid_depth=depth,slack=(low-threshold*CG)/(WG*CG),
                build=build,grid=perf_counter()-at)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--N',type=int,default=256)
    p.add_argument('--cap',type=int,default=18000000);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();z=audit(json.loads(a.file.read_text()),a.N,a.cap);a.out.write_text(json.dumps(z)+'\n');print(z)
