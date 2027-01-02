"""Independent incomplete-gamma, moment, contour, and annular-join certificate."""
from argparse import ArgumentParser
from functools import lru_cache
from fractions import Fraction
from math import comb, factorial, inf, nextafter
import json
from pathlib import Path

from flint import arb, acb, ctx

DATA = Path(__file__).resolve().parent / 'data'
DIR = DATA / 'local_d_annuli'


def read(path):
    return json.loads(path.read_text())


def exact(value):
    v = Fraction(value)
    return arb(v.numerator) / v.denominator


def upper(value):
    return nextafter(float(value.upper()), inf)


def lower(value):
    return nextafter(float(value.lower()), -inf)


@lru_cache(None)
def mass(center, p, side, index, scale):
    # Explicit Gamma(u,x)/x^u evaluation. For the infinite tail use
    # the bin population with the actual separation of the two D references.
    c = arb(index)/scale
    name = ('D5', 'D5dual')[side ^ (center//2)]
    shells = read(DATA/'radial_mass.json')[name]
    det = arb(shells['det'])
    gram_scale = det**(-arb(p)/5)
    vector_scale = det**(-arb(1)/5)
    ell = (vector_scale*min(b for b,w in shells['table'][0])).sqrt().lower()
    area = ((vector_scale**2)*min(b for b,w in shells['table'][1])).sqrt().lower()
    assert ell > 1 and area > 1
    pi = arb.pi()
    xfactor = p*pi*(c if p==1 else c.sqrt())
    first = 30 if p==1 else 14

    def count(y):
        if p==1:
            return (1+2*arb(y).sqrt()/ell)**5/2
        return ((1+2*(2*y/arb(3).sqrt()).sqrt()/ell)**5 *
                (1+2*y/area)**4/4)

    # The decreasing bound on j(1+2y/(j A_min))^4
    # only needs j <= 6y/A_min throughout the tail.
    assert ((2*first/arb(3).sqrt()).sqrt()/ell)*area < 6*first
    cut = first+20
    coarse = arb(cut+2)/(cut+1)
    ratio = coarse**(arb(5 if p==1 else 13)/2)*(-xfactor).exp()
    assert ratio < 1
    tail = sum((count(y+1)*(-xfactor*y).exp() for y in range(first,cut)),arb(0))
    tail += count(cut+1)*(-xfactor*cut).exp()/(1-ratio)
    assert xfactor*first-1>1 if p==1 else (xfactor*first-3)*c.sqrt()*first>2
    if p==1:
        types = ((1, 1 if not side else exact('1/4')),
                 (exact('3/2'), exact('1/4') if not side else 1))
    else:
        types = ((4 if side else -1,1),)
    total = sum(w for _,w in types)*tail
    for key, mult in shells['table'][p-1]:
        q = key*c*gram_scale
        arg = pi*q if p==1 else 2*pi*q.sqrt()
        for u,w in types:
            t = arg.gamma_upper(u)/arg**u
            if p==2:
                t *= 2/q.sqrt()
            total += w*mult*t
    def xi(j):
        return pi**(-arb(j)/2)*(arb(j)/2).gamma()*arb(j).zeta()
    return (total/(xi(4)*xi(5))).upper()


def quadratic_min(b,c,lo,hi):
    # Bernstein hull after splitting the phase into four parts.
    # Insert an interior critical point for an exact tight bound as well.
    lo,hi,b,c = map(Fraction,(lo,hi,b,c))
    x = [lo,hi]
    if c>0 and lo< -b/(2*c) <hi:
        x.append(-b/(2*c))
    return exact(min((b*y+c*y*y for y in x)))


def angular(doc):
    a,b=map(exact,(doc['a'],doc['b']))
    pi=arb.pi(); grid=doc['grid']; n=doc['bins']; m=doc['phases']
    assert len(doc['rows'])==n and grid>0 and m>0
    ans = {}
    for k,slot in enumerate(doc['rows']):
        angles=[pi*j/(2*n) for j in (k,k+1)]
        box=angles[0].union(angles[1])
        for ob in (0,2):
            val=arb(0)
            for p,w in enumerate(slot[ob//2],1):
                bp=(arb(p*(5-p))/5).sqrt()
                bn,cn=Fraction(w['b'],w['den']),Fraction(w['c'],w['den'])
                assert len(w['indices'])==m
                constants=[]
                for j,indices in enumerate(w['indices']):
                    assert len(indices)==2
                    lo,hi=Fraction(2*j-m,m),Fraction(2*j+2-m,m)
                    ends=[bp*exact(t) for t in (lo,hi)]
                    angle_cos=(b*angles[1].sin()*max(abs(t).upper() for t in ends)).cos()
                    v=arb(0)
                    for side,idx in enumerate(indices):
                        products=[(1-2*side)*a*y.cos()*t for y in angles for t in ends]
                        raw=min(t.lower() for t in products).exp()*angle_cos
                        # Endpoints with zero sine or zero spectral phase may attain equality.
                        if not raw>=arb(idx)/grid:
                            assert idx==grid and (all(t>=0 for t in products) and angle_cos==1)
                        v+=mass(ob,p,side,idx,grid)
                    constants.append((v-quadratic_min(bn,cn,lo,hi)).upper())
                v=max(constants)+exact(cn)/4
                assert v<arb(w['upper']),(ob,p,k,v,w['upper'])
                val+=v
            ans[ob,k]=val.upper()
    return ans


@lru_cache(None)
def tensor_bound(k,ob):
    if k<=8:
        record=read(DATA/f'radial_flatten_{k}.json')
        assert record['degree']==k and record['cutoffs']==[12,5.]
        return arb(record['global_min'][ob])
    from collections import Counter
    from itertools import combinations_with_replacement
    coords=list(combinations_with_replacement(range(5),2))
    rec=read(DATA/f'radial_high_polynomial_{k}.json')
    assert rec['degree']==k and rec['cutoffs']==[12,5.]
    norm=arb(0)
    for z in rec['orbits']:
        w=z['key'];assert len(w)==k
        num=1
        for c in Counter(w).values():num*=factorial(c)
        for_mult=factorial(k)//num
        denom=for_mult*2**sum(coords[i][0]!=coords[i][1] for i in w)
        a,b=z['coeff'][ob]
        norm+=z['multiplicity']*arb(a).union(arb(b))**2/denom
    return -norm.abs_upper().sqrt().upper()


def radius_error(data,ob,lo,hi,n):
    losses=[]
    for v,z in data['omitted_mass'].items():
        R=exact(v)
        losses.append((arb(z[1][ob])*sum(j*hi**(j-2)/R**j for j in range(4,n+1))).upper())
    finite=sum(min(arb(0),tensor_bound(j,ob))*hi**(j-2)/factorial(j-1) for j in range(7,n+1))
    return finite.lower(),min(losses)


def integral(doc,masses,ob,l,h,n,d,m,sub=2):
    # T(z)=(1+d z^2)^m leaves degrees through n-2m unaltered.
    # Compute the complex inverse Cauchy kernel directly on smaller arcs.
    assert n>=6+2*m and d>=0
    a,b=map(exact,(doc['a'],doc['b']))
    num=doc['bins'];pi=arb.pi();d=exact(d)
    lo,hi=map(exact,(l,h))
    s=d*lo.union(hi)**2
    # For every changed low coefficient k>=7, 0<=H+(2s/k)H'<=1,
    # since H is a binomial probability, H'>=-mH/(1+s).
    assert 2*m*s/(1+s)<7
    best=arb(0)
    for quarter in range(2):
        sg=1-2*quarter
        for k in range(sub*num):
            t=(pi*arb(k).union(arb(k+1)))/(2*num*sub)
            re=sg*a*t.cos();im=b*t.sin()
            z=acb(re,im)
            # Square modulus of 1+d z^2, preserving its cancellation when
            # the arc is near the imaginary axis.
            mul=abs(1+d*z**2)**m
            speed=abs(acb(a*t.sin(), b*t.cos()))
            contributions=[]
            for j in range(2):
                endpoints=[lo+(hi-lo)*v/2 for v in (j,j+1)]
                r=endpoints[0].union(endpoints[1])
                T=(1+d*r**2)**m
                delta=2*m*d*r**2/(1+d*r**2)
                g=r/z
                inv=abs((n+1-delta-(n-delta)*g)/(1-g)**2)
                contributions.append((r**(n-1)*inv/(T*abs(z)**(n+2))).upper())
            best+=speed*masses[ob,k//sub]*mul*max(contributions)
    return (best/(2*num*sub)).upper()


def run(docpath,orders,stop):
    doc=read(docpath); masses=angular(doc)
    angular_rows=read(DIR/'angular_checked_12_30_64.json')
    polys={(z['ob'],Fraction(z['l']),Fraction(z['h'])):min(z['proposed'],z['polynomial_lower']) for z in angular_rows}
    radial=read(DATA/'radial_tensor_8.json')
    out=[]
    for ob in (0,2):
        for k in range(12,stop):
            l,h=Fraction(k,64),Fraction(k+1,64);poly=polys[ob,l,h]
            tests=[]
            for n in orders:
                finite,loss=radius_error(radial,ob,exact(l),exact(h),n)
                for m,d in [(0,Fraction(0))]+[(j,Fraction(v,8)) for j in range(1,(n-6)//2+1) for v in (2,4,6,8)]:
                    tail=integral(doc,masses,ob,l,h,n,d,m)
                    result=arb(poly)+finite-loss-tail
                    tests.append(dict(n=n,m=m,d=str(d),lower=lower(result),contour=upper(tail),omitted=upper(loss),finite=lower(finite)))
            winning=max(tests,key=lambda v:v['lower'])
            out.append(dict(ob=ob,l=str(l),h=str(h),poly=poly,**winning))
            print(ob,l,h,winning,flush=True)
    path=DIR/('independent_contour_'+'_'.join(map(str,orders))+f'_{stop}.json')
    path.write_text(json.dumps(dict(contour=docpath.name,angular_bins=len(masses),checked_mass_knots=mass.cache_info().currsize,bands=out),indent=1)+'\n')


if __name__=='__main__':
    pa=ArgumentParser();pa.add_argument('--orders',type=int,nargs='+',default=[8,9,10]);pa.add_argument('--stop',type=int,default=30)
    pa.add_argument('--source',type=Path,default=DIR/'paired_contour_2_1_9_8_64_48.json')
    opts=pa.parse_args();ctx.prec=192;run(opts.source,opts.orders,opts.stop)
