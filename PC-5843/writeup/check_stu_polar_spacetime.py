"""STU polar inversion and an exact pair sharing all algebraic curvature invariants."""
from itertools import product

import mpmath as mp
import sympy as sp

from check_ambient_ricci_inverse import ambient_tensor, bivectors, coordinate, phi, radial
from check_first_ricci_jet import published_metric, tensor_probe

Q = sp.Rational


def identities():
    h,u,p,e = sp.symbols('h u p e', real=True)
    X = sp.symbols('X1:4', positive=True)
    assert sp.factor(sum((sum(X)-p-2*a)**2 for a in X).expand() -
              (3*h*h-2*h*p+3*p*p-8*u).subs({h:sum(X),u:X[0]*X[1]+X[1]*X[2]+X[2]*X[0]}))==0
    gap = e*(p*p-h*h+4*u)**2
    twin = e*(h*h-p*p+4*u)**2
    assert sp.factor(gap-twin-16*u*e*(p*p-h*h))==0
    v,b = e/2-2*h*p/3,e/2+h*h-4*u+p*p
    assert sp.factor(3*(e/2-v)/2-h*p)==0
    assert sp.factor(b-e/2+4*u-(p*p+h*h))==0
    B = 3*h*h-2*h*p+3*p*p-8*u
    A = -4*u/3-(B-3*e)/6
    assert sp.factor(A.subs({p:0,e:0})+h*h/2)==0
    print('Signed polar product, sum of squares, exchange-sensitive gradient and purely magnetic inverse are exact.')


def cartesian_metric(h,u,p,T):
    """Regular Cartesian two-jet from the original orbit Gram and Gaussian-null data."""
    x,y,r = coordinate,phi,radial
    s = sp.Symbol('s',real=True)
    M=u+T
    c=M-(h-p)**2/4
    d=2*sp.sqrt(c)
    sigma=(1+h*s+u*s*s+s**3)**Q(1,3)
    basis=sp.Matrix([1+(h-p)*s/2,sp.sqrt(c)*s])
    G=sigma*sp.eye(2)-basis*basis.T/sigma**2
    sigma_series=sp.series(sigma,s,0,3).removeO()
    orbit_polynomial=s*(s*s-T*s+p)
    # s=p rho^2 and the collapsing angular coordinate is angle/p.
    radial_first=sp.series(p*s*sigma_series/orbit_polynomial,s,0,2).coeff(s,1)*p
    angular_first=G[0,0].diff(s,2).subs(s,0)/2
    mixed_zero=G[0,1].diff(s).subs(s,0)
    fiber_first=p*G[1,1].diff(s).subs(s,0)
    rho2=x*x+y*y
    metric=sp.zeros(5); metric[0,1]=metric[1,0]=1
    metric[0,0]=-r*r*d*d
    metric[2,2]=1+angular_first*rho2+(radial_first-angular_first)*x*x
    metric[3,3]=1+angular_first*rho2+(radial_first-angular_first)*y*y
    metric[2,3]=metric[3,2]=(radial_first-angular_first)*x*y
    metric[2,4]=metric[4,2]=-mixed_zero*y
    metric[3,4]=metric[4,3]=mixed_zero*x
    metric[4,4]=1+fiber_first*rho2
    original_oneform=G*sp.Matrix([d,-(h-p)])/sigma
    polar_curl=sp.factor(original_oneform[0].diff(s).subs(s,0))
    polar_slope=-2*p*sigma.diff(s).subs(s,0)
    metric[0,2]=metric[2,0]=r*(polar_slope*x-polar_curl*y)
    metric[0,3]=metric[3,0]=r*(polar_slope*y+polar_curl*x)
    metric[0,4]=metric[4,0]=r*original_oneform[1].subs(s,0)
    return metric


def matched_axis_pair():
    u=Q(7,2)
    triples=[[Q(1,2),sp.S.One,sp.Integer(2)],
             [Q(3,4),(33-sp.sqrt(321))/24,(33+sp.sqrt(321))/24]]
    hvals=[sum(1/x for x in offsets).simplify() for offsets in triples]
    assert hvals==[Q(7,2),Q(163,48)]
    assert all(sp.simplify(sum(offsets)-u)==0 and sp.simplify(sp.prod(offsets))==1
               and len(set(offsets))==3 and min(offsets)>0 for offsets in triples)
    T=sp.Integer(5)
    e=4*(u+T)-(hvals[0]-hvals[1])**2
    assert e==Q(78311,2304)
    direct=[]
    jets=[]
    mp.mp.dps=100
    for h,p,offsets in [(hvals[0],hvals[1],triples[0]),(hvals[1],hvals[0],triples[1])]:
        coord_metric=cartesian_metric(h,u,p,T)
        point={radial:0,coordinate:0,phi:0}
        inverse,mixed,curv=ambient_tensor(coord_metric,point,(1,2,3))
        direct.append([curv(i,j,k,l) for (i,j),(k,l) in product(bivectors,repeat=2)])
        assert curv(0,1,0,1)==e+(h-p)**2/4
        assert sp.simplify(curv(0,1,2,3)**2-e*(h+p)**2/4)==0
        assert len(mixed.eigenvals())==3
        def mpval(value):
            return mp.mpf(str(value.evalf(100)))
        roots=[(T-sp.sqrt(T*T-4*p))/2,(T+sp.sqrt(T*T-4*p))/2]
        assert 0<roots[0]<roots[1]
        model=published_metric(mp.mpf(0),*map(mpval,roots),list(map(mpval,offsets)))
        expected=mpval(e*(p*p-h*h+4*u)**2)
        _,jet=tensor_probe(model,1-mp.mpf('1e-22'))
        assert abs(jet-expected)/(1+abs(expected))<mp.mpf('1e-18')
        jets.append(expected)
    assert all(sp.simplify(a-b)==0 for a,b in zip(*direct))
    assert abs(jets[0]-jets[1])>100
    print('All 100 curvature-bivector matrix entries agree exactly at the two regular Cartesian axes with scalar sums',hvals)
    print('The squared cut Ricci derivatives from the primitive metric tend to',*(mp.nstr(j,15) for j in jets))


if __name__=='__main__':
    identities()
    matched_axis_pair()
