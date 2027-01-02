"""Exclude local minima on D annuli by the radial gradient and a Hessian direction."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import gzip
import json
from math import comb, factorial
from pathlib import Path

from flint import arb, ctx

from ambient import bounds
from local_radial_six import certificate, polynomials, verify
from radial_contour import norm_floor, exact

OUT=Path(__file__).resolve().parent/'data/local_d_annuli'
DEST=OUT/'curvature'
ELLIPSE=OUT/'paired_contour_2_1_9_8_64_48.json'


def weighted(ob,l,h,j,n):
    data=polynomials(ob)
    coeff=[]
    for k in range(5):
        y=sum(F(comb(j,a)*comb(4-j,k-a),comb(4,k))*h**a*l**(k-a)
              for a in range(max(0,k+j-4),min(k,j)+1))
        coeff.append(exact(y*(n-k-1)/(n*factorial(k+1))))
    return [sum((w*row[i] for w,row in zip(coeff,data)),arb(0)) for i in range(len(data[0]))]


@lru_cache(None)
def ellipse():
    return json.loads(ELLIPSE.read_text())


def contour(ob,l,h,n):
    data=ellipse();a,b=map(lambda q:exact(F(q)),(data['a'],data['b']))
    r=exact(l).union(exact(h));total=arb(0)
    bins=data['bins'];sub=2
    for k in range(bins):
        M=sum(arb(row['upper']) for row in data['rows'][k][ob//2])
        for j in range(sub):
            th=arb.pi()*arb(k*sub+j).union(arb(k*sub+j+1))/(2*bins*sub)
            x=a*th.cos();y=b*th.sin()
            norm=(b*b+(a*a-b*b)*th.cos()**2).sqrt()
            assert norm>r
            speed=(b*b+(a*a-b*b)*th.sin()**2).sqrt()
            for s in (-1,1):
                dx=s*x
                # Sum of (n+1+k)(1-(n+k)/n)g^k at g=r/z.
                # Its modulus is r |z| |(n+2)z-nr|/(n |z-r|^3).
                distance=((dx-r)**2+y**2).sqrt()
                numerator=(((n+2)*dx-n*r)**2+((n+2)*y)**2).sqrt()
                total+=M*speed*exact(h)**n*numerator/(n*norm**(n+1)*distance**3)
    return (total/(2*bins*sub)).upper()


def losses(ob,h,n):
    positive=arb(0)
    for k in range(7,n+1):
        positive+=min(arb(0),norm_floor(k,ob))*exact(h)**(k-2)*(n+1-k)/(n*factorial(k-1))
    masses=json.loads((OUT.parent/'radial_tensor_8.json').read_text())['omitted_mass']
    outer=min((arb(v[1][ob])*sum(k*exact(h)**(k-2)/exact(F(R))**k*(n+1-k)/n for k in range(4,n+1))).upper()
              for R,v in masses.items())
    return positive.lower(),outer


def run(ob,j,den,n):
    l,h=F(j,den),F(j+1,den)
    dst=DEST/f'curvature_{ob}_{j}_{den}_{n}.json.gz'
    if dst.exists():
        with gzip.open(dst,'rt') as f:rec=json.load(f)
        assert (rec['ob'],rec['l'],rec['h'],rec['order'])==(ob,str(l),str(h),n)
        gram=rec['gram']
    else:gram=[certificate(weighted(ob,l,h,k,n)) for k in range(5)]
    poly=[bounds(verify(weighted(ob,l,h,k,n),w))[0] for k,w in enumerate(gram)]
    fin,omitted=losses(ob,h,n);outer=contour(ob,l,h,n)
    lower=bounds(arb(min(poly))+fin-omitted-outer)[0]
    doc=dict(ob=ob,l=str(l),h=str(h),order=n,gram=gram,poly=poly,finite=bounds(fin)[0],
             omitted=bounds(omitted)[1],contour=bounds(outer)[1],lower=lower)
    tmp=dst.with_suffix('.tmp')
    with gzip.open(tmp,'wt') as f:json.dump(doc,f,separators=(',',':'))
    tmp.replace(dst)
    print(ob,l,h,n,lower,min(poly),doc['finite'],doc['omitted'],doc['contour'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--order',type=int,default=9)
    p.add_argument('--centers',type=int,nargs='+',default=[0,2])
    p.add_argument('--start',type=int,default=12);p.add_argument('--stop',type=int,default=22)
    p.add_argument('--den',type=int,default=32);a=p.parse_args()
    assert a.order in (8,9,10);ctx.prec=168;DEST.mkdir(exist_ok=True)
    for ob in a.centers:
        for j in range(a.start,a.stop):run(ob,j,a.den,a.order)
