"""Univariate real certificates for the two squared extremal K4,4 radii."""
import json
import sympy as sp
from finite_reference import SEXTIC


def off_diagonal(coeff):
    # Coefficients of the monic sextic and result use descending order.
    n=len(coeff)-1;degree=n*(n-1)//2
    powers=[n]
    for k in range(1,2*degree+1):
        v=sum(coeff[j]*powers[k-j] for j in range(1,min(n,k-1)+1))
        if k<=n:v+=k*coeff[k]
        powers.append(-v)
    sums=[0]
    for k in range(1,degree+1):
        twice=powers[k]**2-powers[2*k]
        assert twice%2==0;sums.append(twice//2)
    co=[1]
    for k in range(1,degree+1):
        v=sum(co[j]*sums[k-j] for j in range(k));assert v%k==0
        co.append(-v//k)
    return co


def signs(sequence,value):
    vals=[p.LC() if value is None else p.eval(value) for p in sequence]
    out=[int(sp.sign(v)) for v in vals if v!=0]
    return ''.join('+' if a>0 else '-' for a in out),sum(a!=b for a,b in zip(out,out[1:]))


def calculate():
    result={};x,t=sp.symbols('x t')
    intervals=[('4.1770927178','4.1770927179'),('3.5837306355','3.5837306356')]
    sextic = sp.Poly.from_list(list(reversed(SEXTIC)), x, domain=sp.ZZ)
    for c,(lo,hi) in enumerate(intervals):
        shifted = list(map(int, reversed(sextic.shift(c).all_coeffs())))
        coeff=off_diagonal(shifted[::-1]);g=sp.Poly.from_list(coeff,t,domain=sp.ZZ)
        f=sum(a*x**i for i,a in enumerate(shifted));rev=sum(a*x**(6-i)*t**i for i,a in enumerate(shifted))
        full=sp.Poly(sp.resultant(f,rev,x),t);diag=sp.Poly(sp.resultant(f,t-x**2,x),t)
        assert (g*g*diag-full).is_zero and g.gcd(g.diff()).degree()==0
        a,b=sp.Rational(lo)**2,sp.Rational(hi)**2
        assert g.eval(a) and g.eval(b)
        seq=g.sturm();ls,lv=signs(seq,a);us,uv=signs(seq,b);inf,iv=signs(seq,None)
        assert lv-uv==1 and uv==iv and g.count_roots(a,b)==1
        result[c]=dict(descending_coefficients=coeff,radius_interval=[lo,hi],
                       sturm_signs=[ls,us,inf],sturm_variations=[lv,uv,iv])
    return result


if __name__=='__main__':print(json.dumps(calculate(),indent=2))
