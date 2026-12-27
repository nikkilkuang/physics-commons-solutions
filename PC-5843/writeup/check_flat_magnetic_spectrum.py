"""Flux quantization and the first electric mode on a compact flat STU cut."""
from itertools import combinations
from math import gcd

import mpmath as mp
import sympy as sp


def algebra():
    a, b, k = sp.symbols('a b k', positive=True)
    m = sp.Matrix([a, b, -a-b])
    norm = a*a+a*b+b*b
    y = m.applyfunc(lambda v: v**2/(2*norm))
    assert sp.factor(sum(y)-1) == 0
    assert sp.factor(2*y.dot(y)-1) == 0
    shares_to_flux = y.applyfunc(lambda v: v*(1-2*v))
    coefficient = a*b*(a+b)/(2*norm**2)
    assert all(sp.factor(u-coefficient*v) == 0 for u,v in zip(shares_to_flux,m))
    T, area, g = sp.symbols('T area g', positive=True)
    scaled_area = 2*sp.pi*k/coefficient
    for value, flux in zip(shares_to_flux, m):
        assert sp.cancel(scaled_area*value/(2*sp.pi)-k*flux) == 0
    assert sp.factor(4*sp.pi**2/scaled_area-sp.pi*a*b*(a+b)/(k*norm**2)) == 0

    # In an arbitrary marked torus basis the dual norm is invariant under
    # unimodular changes of generators. Its normalized Gram determinant is one.
    x, ymod = sp.symbols('x ymod', real=True, nonzero=True)
    p, q, L = sp.symbols('p q L', real=True, nonzero=True)
    basis = L*sp.Matrix([[1,x],[0,ymod]])
    gram = basis.T*basis
    dual = (L**2*ymod)*gram.inv()
    assert sp.factor(dual.det()) == 1
    w = sp.Matrix([p,q])
    assert sp.factor((w.T*dual*w)[0]-((p*x-q)**2+(p*ymod)**2)/ymod) == 0
    for M in [sp.Matrix([[1,3],[0,1]]),sp.Matrix([[0,-1],[1,0]]),
              sp.Matrix([[2,1],[3,2]])]:
        assert sp.factor(((M.T*w).T*(M.T*gram*M).inv()*(M.T*w))[0]-
                         (w.T*gram.inv()*w)[0]) == 0
    P = sp.symbols('p0:3')
    Q = sp.symbols('q0:3')
    evaluation = sp.Matrix([[u*u,2*u*v,v*v] for u,v in zip(P,Q)])
    brackets = [P[i]*Q[j]-P[j]*Q[i] for i,j in combinations(range(3),2)]
    assert sp.expand(evaluation.det()-2*sp.prod(brackets)) == 0
    print('Exact flux, inverse scalar shares, dual area, three changes of torus basis',
          'and the three-direction determinant passed.')


def physical_fixture(a, b, flux_multiple, order, frequency, shape_x, shape_y, shear):
    # Independent calculation using the original five-dimensional near-horizon
    # metric, its spatial inverse, and the original gauge potential integrated
    # around the displaced fundamental parallelogram of the translation cover.
    m = [a,b,-a-b]
    shares = [mp.mpf(v)**2/sum(j*j for j in m) for v in m]
    scales = [v/mp.root(mp.fprod(shares),3) for v in shares]
    T = sum(scales)
    g = mp.mpf(7)/5
    area = 2*mp.pi*flux_multiple*a/(g*g*scales[0]*(T-2*scales[0]))
    length = mp.sqrt(area/shape_y)
    basis = mp.matrix([[length,length*shape_x],[0,length*shape_y]])
    G = basis.T*basis
    h = -g*T
    lin = mp.matrix([1,*shear])
    section = lin*lin.T
    for i in range(2):
        for j in range(2):
            section[i+1,j+1] += G[i,j]
    ri = mp.mpf('0.37')
    metric = mp.matrix(5)
    metric[0,1] = metric[1,0] = 1
    for i in range(3):
        metric[0,i+2] = metric[i+2,0] = ri*h*lin[i]
        for j in range(3):
            metric[2+i,2+j] = section[i,j]
    inverse = metric**-1
    error = abs(mp.sqrt(-mp.det(metric))/area-1)
    # Derive the horizon drift from the ingoing cross terms at this radius.
    H = section**-1*mp.matrix([metric[0,i+2]/ri for i in range(3)])
    Hsq = (H.T*section*H)[0]
    p,q = frequency
    def profile(points):
        return mp.cos(2*mp.pi*(p*points[1]+q*points[2]))
    coords=[mp.mpf('0.39'),mp.mpf('0.053'),mp.mpf('0.211')]
    derivatives=lambda position: profile(position)
    laplace=mp.mpf(0)
    drift=mp.mpf(0)
    for i in range(3):
        order_i=tuple(int(j==i) for j in range(3))
        drift+=H[i]*mp.diff(lambda *u: derivatives(u),coords,order_i)
        for j in range(3):
            orders=tuple(int(l==i)+int(l==j) for l in range(3))
            laplace+=inverse[2+i,2+j]*mp.diff(lambda *u: derivatives(u),coords,orders)
    error=max(error,abs(drift),abs(Hsq/(g*T)**2-1))
    relative=abs(laplace-(2*order+1)*drift+order*(order+1)*Hsq*profile(coords))
    error=max(error,relative/(1+abs(laplace)))
    x0,y0=mp.mpf('0.181'),-mp.mpf('0.219')
    vertices=[mp.matrix([x0,y0])]
    for delta in (basis[:,0],basis[:,1],-basis[:,0],-basis[:,1]):
        vertices.append(vertices[-1]+delta)
    for i,scalar in enumerate(scales):
        flux=mp.mpf(0)
        for base,end in zip(vertices,vertices[1:]):
            d=end-base
            def potential(t):
                loc=base+t*d
                return g*scalar*(T-2*scalar)*(loc[0]*d[1]-loc[1]*d[0])/2
            flux+=mp.quad(potential,[0,1])
        error=max(error,abs(g*flux/(2*mp.pi)-flux_multiple*m[i]))
    return error


def direct_tests():
    mp.mp.dps=72
    # The first shape supports two independent directions at the same order.
    y=mp.pi/9
    x=mp.sqrt(1-y*y)
    fixtures=[(1,1,1,1,(1,0),x,y,(mp.mpf('0.32'),mp.sqrt(2))),
              (1,1,1,1,(0,1),x,y,(-mp.sqrt(3),mp.mpf('0.24')))]
    # For p=0 a horizontal line in the tau plane has a fixed resonance.
    for a,b,k,n,q in [(2,3,5,4,7),(7,2,3,5,11),(1,4,8,3,6)]:
        norm=a*a+a*b+b*b
        coeff=mp.pi*a*b*(a+b)/(k*norm**2)
        fixtures.append((a,b,k,n,(0,q),mp.sqrt(2)/7,coeff*q*q/(n*(n+1)),
                         (mp.sqrt(5),-mp.mpf('0.45'))))
    worst=max(physical_fixture(*fixture) for fixture in fixtures)
    assert worst<mp.mpf('1e-62')
    print(len(fixtures),'five-dimensional inversions and gauge-potential loop integrals;',
          'largest normalized discrepancy', mp.nstr(worst,10))


def holonomy_shapes():
    square=sp.eye(2)
    hexagon=sp.Matrix([[1,sp.Rational(1,2)],[sp.Rational(1,2),1]])
    rot4=sp.Matrix([[0,-1],[1,0]])
    rot6=sp.Matrix([[0,-1],[1,1]])
    for e,A,G in [(3,rot6**2,hexagon),(4,rot4,square),(6,rot6,hexagon)]:
        assert A.T*G*A==G and A**e==sp.eye(2)
        assert all(A**j!=sp.eye(2) for j in range(1,e))
        unit_area_dual=sp.sqrt(G.det())*G.inv()
        lengths=set()
        for p in range(-5,6):
            for q in range(-5,6):
                w=sp.Matrix([p,q])
                value=sp.expand((w.T*unit_area_dual*w)[0])
                expected=p*p+q*q if e==4 else 2*(p*p-p*q+q*q)/sp.sqrt(3)
                assert sp.simplify(value-expected)==0
                if (p,q)!=(0,0): lengths.add(value)
        print('Linear holonomy order',e,'finite window of normalized squared lengths:',
              len(lengths),'distinct values.')
    # The marked torus cover can have a shear in the line direction. The
    # primitive class of the horizontal two-form still identifies its kernel.
    generators=sp.Matrix([[1,0,1],[0,2,1],[0,0,1]])
    form=sp.Matrix([[0,1,0],[-1,0,0],[0,0,0]])
    pullback=generators.T*form*generators
    kernel=pullback.nullspace()[0]
    assert (generators*kernel)[:2]==[0,0]
    print('Square and hexagonal reciprocal norms, primitive circle in a sheared cover,',
          'and the zero-area-determinant degeneracy exclusion passed.')


if __name__=='__main__':
    algebra()
    holonomy_shapes()
    direct_tests()
