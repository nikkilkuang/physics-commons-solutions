"""Select the radial second-derivative multiplier on the remaining D annuli."""
from argparse import ArgumentParser
from fractions import Fraction as F
from math import factorial
from time import perf_counter

from flint import ctx
import numpy as np

from local_radial_six import geometry, polynomials


def trial(centers):
    at=perf_counter()
    model=geometry()
    for ob in centers:
        mat=np.array([[float(x.mid()) for x in row] for row in polynomials(ob)])
        for r in np.arange(.5,.851,.05):
            vals=[]
            for eta in [0.,1/12,1/10,1/8,1/6,1/5,.25,1/3,.4,.5,.7]:
                s=np.array([r**k*(1-eta*(k+1))/factorial(k+1) for k in range(5)])@mat
                try:out=model.minimum(s,True)[0]
                except ArithmeticError:out=float('-inf')
                vals.append((round(eta,6),float(out)))
            print(ob,round(r,3),'opt',max(vals,key=lambda t:t[1]),'all',vals,'time',round(perf_counter()-at,1),flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--centers',nargs='+',type=int,default=[0,2]);a=p.parse_args()
    ctx.prec=144;trial(a.centers)
