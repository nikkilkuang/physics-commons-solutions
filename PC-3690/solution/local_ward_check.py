"""Check the Hessian contraction against the split kernels and the existing moment span."""
from fractions import Fraction as Q
from pathlib import Path
import json

import numpy as np
import sympy as sp
from flint import ctx

from polar_heat import Polar
from certify import X2,X4,X5

OUT=Path(__file__).resolve().parent/'data/local_frames'


def span():
    m=Polar('E3',0,1.2,1.21,1.2,3,2,3)
    total=float((3*X2/(2*X4*X5)).mid())
    mats=[]
    for P,ks,K in m.tables:
        mats.extend([P.reshape(-1,P.shape[-1]),K.reshape(-1,K.shape[-1])])
    X=np.vstack(mats)
    X=np.vstack([X,np.r_[m.rhs_float[:-3],np.zeros(3)]])
    Y=X[:,-3:]@np.array([[1.,.8],[1.,.5],[1.,0.]])
    Y[-1]=[total,total/5]
    # Try the small set of heat features through radial order 1 before general fits.
    indices=[k for k,key in enumerate(m.labels) if key=='stationary' or (isinstance(key,tuple) and key[0]<=1 and key[2]<=1)]
    D=X[:,indices];v,_,_,_=np.linalg.lstsq(D,Y,rcond=1.e-13)
    error=np.max(abs(D@v-Y),axis=0)
    z=dict(constant=total,linear_residual=error.tolist(),columns=[m.labels[i] for i in indices],weights=v.tolist())
    print(z,flush=True);(OUT/'ward_span.json').write_text(json.dumps(z,indent=2)+'\n')


def algebra():
    s=sp.symbols('s')
    cases=[]
    for p in (1,2,3):
        traceless=sp.diag(*([1-sp.Rational(p,5)]*p+[-sp.Rational(p,5)]*(5-p)))
        K=s**2*(traceless**2)
        for i in range(p):
            for j in range(p,5):
                K[i,i]-=s/4;K[j,j]-=s/4
        lap=p*(5-p)*s*(s/5-sp.Rational(1,2))
        assert sp.simplify(sp.trace(K)-lap)==0
        coeff=-(5-2*p)*(s/5-sp.Rational(1,4))
        assert (K-lap*sp.eye(5)/5+coeff*s*traceless).applyfunc(sp.factor)==sp.zeros(5)
        cases.append(dict(rank=p,coefficient=str(coeff),laplace=str(lap)))
    print(cases,flush=True)


if __name__=='__main__':
    ctx.prec=160
    OUT.mkdir(exist_ok=True)
    algebra();span()
