"""Angular intervals for a simplex of ordered trace-free five-dimensional eigenvalues."""
from functools import lru_cache
from itertools import combinations
from fractions import Fraction as F

import sympy as sp
from flint import arb
from verify_spectral import A


@lru_cache(512)
def vertices(code):
    if not code:
        return tuple(tuple(F(k-5 if i<k else k,5) for i in range(5)) for k in (1,2,3,4))
    par=list(vertices(code[:-1]))
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    _,i,j=min((dot(a,b)**2/(dot(a,a)*dot(b,b)),i,j)
              for i,a in enumerate(par) for j,b in enumerate(par) if i<j)
    half=tuple((x+y)/2 for x,y in zip(par[i],par[j]))
    par[i if code[-1]=='0' else j]=half
    return tuple(par)


@lru_cache(512)
def sector(code):
    if code is None:
        return ((-1,1),)*4
    assert all(c in '01' for c in code)
    V=sp.Matrix(vertices(code))
    G=V*V.T
    pairs=[list(k) for k in combinations(range(5),2)]
    coords=[[0],[4],pairs[0],pairs[-1]]
    candidates=[[] for _ in coords]
    for n in range(1,5):
        for inds in combinations(range(4),n):
            H=G.extract(inds,inds).inv()
            for j,coord in enumerate(coords):
                v=sp.Matrix([sum(V[i,k] for k in coord) for i in inds])
                z=H*v
                b2=F(len(coord)*(5-len(coord)),5)
                value=A(F((v.T*z)[0])/b2).sqrt()
                if min(z)>=0:candidates[j].append(value)
                if max(z)<=0:candidates[j].append(-value)
    den=2**18
    def lower(vals):
        return max(-1, min(int((den*t).lower().floor().unique_fmpz()) for t in vals)/den)
    def upper(vals):
        return min(1, max(int((den*t).upper().ceil().unique_fmpz()) for t in vals)/den)
    result=[]
    for i in (0,2):
        l,h=lower(candidates[i]),upper(candidates[i+1])
        assert -1<=l<0<h<=1
        result.extend([(l,h),(-h,-l)])
    return tuple(result)


def slot_domain(record,s):
    return sector(record.get('spectral_cell'))[s//2*2+(s%2 ^ record['reverse'])]


@lru_cache(64)
def basis_transform(power,l,h):
    from geodesic_shell import indices
    keys=indices(power)
    a,b,c=sp.symbols('h k m')
    mid=(F(l)+F(h))/2;rad=(F(h)-F(l))/2
    x=mid+rad*a;y=mid**2+2*mid*rad*a+rad**2*b
    z=mid**3+3*mid**2*rad*a+3*mid*rad**2*b+rad**3*c
    result=[]
    for i,j,k in keys:
        p=sp.Poly(x**i*y**j*z**k,a,b,c)
        result.append([F(p.coeff_monomial(key)) for key in keys])
    return result


def change_support(power,weights,limits):
    if limits==(-1,1):return weights
    w=[F(str(x)) for x in weights]
    return [sum((a*b for a,b in zip(w,row)),F(0)) for row in zip(*basis_transform(power,*limits))]


if __name__=='__main__':
    import sys
    for code in sys.argv[1:]:print(repr(code),sector(code))
