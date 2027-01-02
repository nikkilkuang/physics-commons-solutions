"""Bound the distance to D in the upper part of the squared-systole range."""
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path

from flint import arb, ctx
import sympy as sp

OUT = Path(__file__).resolve().parent / 'data/local_d_annuli'


def point(q):
    t = Fraction(q)
    return arb(t.numerator) / t.denominator


def spectra():
    counts = {}
    x = sp.Symbol('x')
    for d in ((5,0,0,0,0),(-sp.Rational(5,3),*(sp.Rational(5,3),)*4)):
        pairs = [(i,j) for i,j in combinations(range(5),2) if d[i]+d[j]>0]
        for sig in product((-1,1),repeat=len(pairs)):
            Q = sp.diag(*d)
            for s,(i,j) in zip(sig,pairs):
                Q[i,j] = Q[j,i] = s*sp.Rational(d[i]+d[j],2)
            pol = sp.Poly(Q.charpoly(x).as_expr(),x)
            coeff = tuple(str(v) for v in pol.all_coeffs())
            counts[coeff] = counts.get(coeff,0) + 1
    result = []
    for c,count in counts.items():
        poly = sp.Poly.from_list(list(map(sp.Rational,c)),gens=x)
        iso = poly.intervals(eps=sp.Rational(1,2**48))
        eig = [point(str(l)).union(point(str(h))) for (l,h),n in iso for _ in range(n)]
        assert len(eig) == 5
        result.append((list(c),count,eig))
    assert sum(z[1] for z in result)==80
    return result


def bound(q, end, spc):
    gamma = arb(8).root(5)
    a = q/gamma
    u = point('4/5')
    assert (-u).exp()+4*(u/4).exp()>5/a
    ratio = (u.exp()-1-u)/((-u).exp()-1+u)
    limit = (1-a + (1/a-1)*ratio).upper()
    assert limit<point('1/8')
    T = point(end)
    assert 0<T<limit
    rad = arb(0)
    mindet = arb(2)
    for _,_,e in spc:
        for t in (T,limit):
            vals = [a+t*z for z in e]
            assert min(y.lower() for y in vals)>0
            prod = arb(1)
            for y in vals:
                prod *= y
            mindet = min(mindet,prod.lower())
        for t in (arb(0),T):
            vals = [a+t*z for z in e]
            assert min(y.lower() for y in vals)>0 and max(y.upper() for y in vals)<arb(1).exp()
            rad = max(rad,sum(y.log()**2 for y in vals).sqrt().upper())
    if not mindet>1:
        return None
    from ambient import bounds
    return dict(t=end, t_upper=bounds(limit)[1], determinant_lower=bounds(mindet)[0],
                log_radius_upper=bounds(rad)[1])


def search():
    from argparse import ArgumentParser
    p=ArgumentParser()
    p.add_argument('--radii',nargs='+',default=['25/64','13/32','27/64','7/16','29/64','15/32','1/2','17/32','9/16','19/32','5/8'])
    args=p.parse_args()
    ctx.prec=180
    spc=spectra()
    from ambient import bounds
    table=[]
    for radius in args.radii:
        R=point(radius)
        for tick in range(14501,14851):
            q=arb(tick)/10000
            a=q/arb(8).root(5)
            # Propose a dyadic T by bisection against the four exact determinant polynomials.
            low,hi=0,850
            for _ in range(11):
                mid=(low+hi)//2
                t=arb(mid)/8192
                ok=all(all(a+t*x>0 for x in e) and (a+t*e[0])*(a+t*e[1])*(a+t*e[2])*(a+t*e[3])*(a+t*e[4])>1
                       for _,_,e in spc)
                if ok:hi=mid
                else:low=mid
            if hi==850:continue
            try:
                out=bound(q,str(Fraction(hi,8192)),spc)
            except AssertionError:
                continue
            if out and arb(out['log_radius_upper'])<R:
                table.append(dict(radius=radius,tick=tick,den=10000,**out))
                break
        else:raise ArithmeticError(('radius',radius))
    doc=dict(spectra=[dict(coeff=c,count=n,eigenvalues=[bounds(v) for v in e]) for c,n,e in spc],
             thresholds=table)
    (OUT/'density_vertices.json').write_text(json.dumps(doc,indent=2)+'\n')
    print(table,flush=True)


if __name__=='__main__':
    search()
