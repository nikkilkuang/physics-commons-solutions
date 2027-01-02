"""Compare paired scalar values and derivatives to direct incomplete-gamma evaluations."""
import json
from fractions import Fraction as F
import mpmath as mp
from flint import arb,ctx
from ambient import bounds
from certify import PI
from check_annular_scalars import functions
from geodesic_verify import normalized_b
from matrix_scalar_bound import setup
from flat_support import DATA


def main():
    ctx.prec=176;mp.mp.dps=52;count=0
    census=json.loads((DATA/'matrix_census.json').read_text())
    for rows in census['D_bands'].values():
        z=json.loads((DATA/rows[-1]['record']).read_text())
        # functions() uses a subtracted heat functional and an angular factor bp.
        zz=dict(z,coefficients=[str(-F(str(t))) for t in z['heat']],derivative=z['derivative']+1)
        definitions=setup(z)[1]
        for s,(f,g) in enumerate(definitions):
            p=1+s//2; b,N=normalized_b('D5',s%2^z['reverse'],p,0)
            v,d=functions(zz,s,0)
            for n in (99,147,173):
                y=arb(n)/128;t=(b*y).root(p);x=p*PI*t;w=N*(-x).exp()/t**(p-1)
                xl,xh=bounds(x)
                A=w*f.range(xl,xh);B=w*g.range(xl,xh)/(p*y)
                fp=w*f.dilation(p).range(xl,xh)/(p*y)
                gp=w*g.dilation(p).plus(g.scale(-p)).range(xl,xh)/(p*p*y*y)
                yy=mp.mpf(n)/128;bp=mp.sqrt(mp.mpf(p*(5-p))/5)
                for inter,true in [(A,v(yy)),(B,d(yy)/bp),(fp,mp.diff(v,yy)),(gp,mp.diff(d,yy)/bp)]:
                    l,h=bounds(inter);assert mp.mpf(float(l))<=true<=mp.mpf(float(h))
                    count+=1
    return count


if __name__=='__main__':print(main(),flush=True)
