"""Heat identities resolved by projection on a binary section in rank five."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb

import numpy as np
import sympy as sp
from flint import arb

from check_axis_functional import Radial, combination
from polar_heat import Polar
from spectral_bound import sj
from verify_spectral import A


@lru_cache(maxsize=16)
def circle_moment(k):
    # Average of (lambda_1 cos^2 theta + lambda_2 sin^2 theta)^k,
    # expressed in the trace and determinant of the two eigenvalues.
    out = {}
    for j in range(k//2+1):
        h = F(comb(k,2*j)*comb(2*j,j),2**k*4**j)
        for i in range(j+1):
            tag = (k-2*i,i)
            out[tag] = out.get(tag,0) + h*comb(j,i)*(-4)**i
    return out


@lru_cache(maxsize=32)
def block_operator(p,k):
    # L is the Euler derivative in squared exterior norm, including the weight.
    L = sp.symbols('L')
    out = {}
    for b in range(k//2+1):
        if p==1 and b:
            continue
        for a in range(k-2*b+1):
            n = a+2*b
            if k==0 and n:
                continue
            poly = comb(a+b,b)*sp.prod(L-j for j in range(a+b))/sp.factorial(a+b)
            poly *= sum((-1)**(n-i)*comb(n,i)*(i-sp.Rational(2*p,5)*L)**k for i in range(n+1))
            r = sp.Poly(poly,L)
            out[a,b] = tuple(F(r.nth(j)) for j in range(k+1))
    return out


def block_feature(r,p,k,sigma,factor):
    deriv = [r]
    for _ in range(k):
        deriv.append(deriv[-1].dilation(p).scale(A(F(1,p))))
    out = {}
    for tag, co in block_operator(p,k).items():
        v = Radial()
        for c,f in zip(co,deriv):
            if c:
                v = v.plus(f.scale(A(c*factor*sigma**k)))
        out[tag] = v
    return out


def scalar_weights(order):
    return [(a,b) for b in range(order//2+1) for a in range(order-2*b+1)]


# The four existing Hessian functionals in the basis of orthogonal
# block traces (relative scale, binary traceless, ternary traceless, mixed).
BLOCK_TRACE_ROWS = (
    (F(3, 8), F(5, 16), 0, 0),
    (0, F(1, 2), 0, F(1, 2)),
    (F(5, 8), F(3, 16), 1, F(1, 2)),
    (F(3, 10), 0, 0, 0),
)


class PlaneHeat:
    def __init__(self,objective,heat,order,mixed,block=True,trace_order=-1):
        m = Polar(objective,0,1.,1.,1.,heat,order,mixed)
        self.base = m.base
        self.physical = m.physical
        self.degree = heat
        self.order = max(2,order)
        self.angles = scalar_weights(self.order)
        self.labels = m.labels.copy()
        self.hessian = [len(self.labels)-3,len(self.labels)-2,len(self.labels)-1]
        extra = []
        if block:
            extra = [(k,t,j) for k in range(2,order+1) for t in (0,1)
                     for j in range(max(0,mixed-k+1)+1)]
            self.labels += [('block',*key) for key in extra] + ['block_Hessian']
            self.hessian.append(len(self.labels)-1)
        trace_ids = [(kind, j, i) for kind in (0,1) for j in range(trace_order+1)
                     for i in range(3)]
        self.labels += [('plane_trace', *key) for key in trace_ids]
        self.rhs = np.r_[m.rhs_float,np.zeros(len(self.labels)-len(m.labels))]
        self.raw = []
        self.tables = []
        for s in range(4):
            p = 1+s//2
            features = []
            for old in m.features[s]:
                f = {}
                for k,v in enumerate(old):
                    for tag,c in circle_moment(k).items():
                        if tag[1] and p==1:
                            continue
                        f[tag] = f.get(tag,Radial()).plus(v.scale(A(c)))
                features.append(f)
            if block:
                for k,t,j in extra:
                    row = [F(0)]*j+[F(1)]
                    r = combination(s,[F(0)] if t else row,row if t else [F(0)],(0,0))
                    features.append(block_feature(r,p,k,1-2*(s%2),F(1,(k+j+1)**k)))
                features.append(block_feature(self.physical[s],p,2,1,F(1,4)))
            if trace_ids:
                from check_section_functional import trace_coeffs
                tr, uu = trace_coeffs(p)
                for kind, j, subspace in trace_ids:
                    selector = [F(0)] * j + [F(1)]
                    f = combination(s, selector if kind == 0 else [F(0)],
                                    selector if kind == 1 else [F(0)], (0,0))
                    df = f.dilation(p)
                    ddf = df.dilation(p)
                    g = {}
                    for k in range(3):
                        r = ddf.scale(A(tr[subspace][k] / p**2)).plus(
                            df.scale(A(uu[subspace][k] / p)))
                        for tag, c in circle_moment(k).items():
                            if p == 2 or tag[1] == 0:
                                g[tag] = g.get(tag, Radial()).plus(r.scale(A(c / (4+j)**2)))
                    features.append(g)
            self.raw.append(features)
            degree = max(len(r.p) for g in features for r in g.values())
            keys = sorted({h for g in features for r in g.values() for h in r.k})
            P = np.zeros((degree,len(self.angles),len(features)))
            K = np.zeros((len(keys),len(self.angles),len(features)))
            for j,g in enumerate(features):
                for tag,r in g.items():
                    i = self.angles.index(tag)
                    for h,c in enumerate(r.p):
                        P[h,i,j] = float(c.mid())
                    for h,c in r.k.items():
                        K[keys.index(h),i,j] = float(c.mid())
            self.tables.append((P,keys,K))

    def radial(self,s,x):
        x = np.atleast_1d(np.array(x,float))
        P,keys,K = self.tables[s]
        R = (np.vander(x,len(P),increasing=True)@P.reshape(len(P),-1)).reshape(len(x),*P.shape[1:])
        if keys:
            R += (np.column_stack([sj(k,x) for k in keys])@K.reshape(len(keys),-1)).reshape(R.shape)
        f = sum(float(v.mid())*sj(k,x) for k,v in self.physical[s].k.items())
        return R,f

    def moments(self,M,N):
        M,N = np.broadcast_arrays(M,N)
        return np.stack([M**a*N**b for a,b in self.angles],axis=-1)
