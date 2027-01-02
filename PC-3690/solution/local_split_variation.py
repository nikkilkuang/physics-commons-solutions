"""Test the diagonal and off-diagonal log-coordinate variations on D annuli."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from pathlib import Path
import json

from flint import arb, ctx

from ambient import bounds
from local_angular_eight import angular_coefficients, geometry, residual, witness
from local_eighth_annuli import arc_bound
from radial_contour import exact

DATA = Path(__file__).resolve().parent / 'data/local_d_annuli'
DIR = DATA / 'split_variation'


@lru_cache(None)
def read(path):
    return json.loads(path.read_text())


def power_factor(k,diag,eta):
    # B is the projection of S onto the traceless diagonal space.
    return Q(11-k,10)*(k+2*eta*diag)-eta**2*diag*(diag-1)/10


def coefficients(ob,r,eta):
    raw=angular_coefficients(ob)
    model=geometry()
    result=[arb(0) for _ in model.monomials]
    for j,word in enumerate(model.monomials):
        k=len(word)
        if k<2:continue
        diag=sum(model.coord[i][0]==model.coord[i][1] for i in word)
        result[j]=raw[k-2][j]*exact(r**(k-2)*power_factor(k,diag,eta)/factorial(k))
    return result


def finite_losses(ob,r,eta):
    def eff(k):
        return (1+2*abs(eta))*abs(Q(11-k,10))+eta**2*Q(k-1,10)
    norm=sum(arb(read(DATA/f'operator_{k}.json')['upper'][str(ob)])*
             exact(eff(k)*r**(k-2)/factorial(k-1)) for k in (9,10))
    shells=read(DATA.parent/'radial_tensor_8.json')['omitted_mass']
    omission=min((arb(v[1][ob])*sum(exact(eff(k)*k*r**(k-2)/Q(R)**k) for k in range(4,11))).upper()
                 for R,v in shells.items())
    return (norm+omission).upper()


@lru_cache(None)
def tails(ob,l,h):
    # Absolute coefficient sums for the mixed-direction Cauchy bounds,
    # using the symmetric tensor maximum on a power of one real unit vector.
    ca=read(DATA/'blade_contour_2_1_3_2_48_44_14.json')
    signed=arc_bound(ca,ob,l,h,Q(1,10),4)
    mass=read(DATA/'blade_contour_independent.json')['values'][str(ob)]
    n=10; bins=len(mass)*4; first=arb(0);second=arb(0)
    for j in range(bins):
        t=arb.pi()*arb(j).union(arb(j+1))/(2*bins)
        R=(arb(9)/4+(4-arb(9)/4)*t.cos()**2).sqrt()
        speed=(arb(9)/4+(4-arb(9)/4)*t.sin()**2).sqrt()
        x=exact(h)/R
        assert x<1
        m=arb(mass[j//4])*speed*exact(h)**(n-1)/R**(n+2)
        g0=1/(1-x);g1=x*g0**2;g2=x*(1+x)*g0**3
        first+=m*((n+1)*g1+g2)/n
        second+=m*((n+1)*n*g0+(2*n+1)*g1+g2)/n
    return signed,(first/bins).upper(),(second/bins).upper()


def run(ob,r,eta):
    import gzip
    DIR.mkdir(exist_ok=True)
    c=coefficients(ob,r,eta)
    path=DIR/f'w_{ob}_{r.numerator}_{r.denominator}_{eta.numerator}_{eta.denominator}.json.gz'
    if path.exists():
        with gzip.open(path,'rt') as f:w=json.load(f)['gram']
    else:
        w,_=witness(c)
    low=residual(c,w)
    a,b,d=tails(ob,r,r)
    loss=finite_losses(ob,r,eta)
    net=low-loss-(a+exact(2*abs(eta))*b+exact(eta**2)*d)
    rec=dict(center=ob,radius=str(r),eta=str(eta),angular=bounds(low)[0],
             contour=[bounds(t)[1] for t in (a,b,d)],finite=bounds(loss)[1],net=bounds(net)[0])
    print(rec,flush=True)
    with gzip.open(path,'wt') as f:json.dump(dict(**rec,gram=w),f,separators=(',',':'))


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--radii',nargs='+',type=Q,required=True)
    p.add_argument('--centers',nargs='+',type=int,default=[0,2])
    p.add_argument('--eta',nargs='+',type=Q,default=[Q(-1,4),Q(1,4)])
    opts=p.parse_args();ctx.prec=160
    for radius in opts.radii:
        for center in opts.centers:
            for alpha in opts.eta:run(center,radius,alpha)
