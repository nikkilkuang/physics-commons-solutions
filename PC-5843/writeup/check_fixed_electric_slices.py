"""Exact cone operators and the singular finite-dimensional reduction at fixed electric charges."""
from itertools import combinations

import mpmath as mp
import sympy as sp

from check_toric_separation import cone_coefficients, minimal_variation
from check_toric_boundary import real_curvature


def cone_identity():
    """Compare all angular and dilation derivatives with the original Ricci variation."""
    N, g, g1, g2, g3, h, scale = sp.symbols("N g g1 g2 g3 h scale")
    def derivative(f):
        return sp.expand(h*f+g1*sp.diff(f,g)+g2*sp.diff(f,g1)+g3*sp.diff(f,g2))
    def lap(f):
        return -derivative(g*derivative(f))
    def fourth(f):
        return derivative(derivative(g**2*derivative(derivative(f))))
    u=sp.Integer(1)
    terms=[
        N*(N-1)**2*(3*N-4)*u/3,
        4*N*(N-1)*(-(3*N-2)*lap(u)+(N-1)*g2*u)/3,
        2*N*(9*N-5)*lap(lap(u))/3-N*(N-1)*(lap(g2*u)+g2*lap(u))/3
        +N*(N-1)*g1*g3*u,
        -4*N*lap(lap(lap(u)))-8*N*lap(g2*lap(u))/3,
        fourth(fourth(u)),
    ]
    extracted=[sp.Integer(0) for _ in terms]
    for even, coeff in cone_coefficients(minimal_variation()).items():
        for powers, value in coeff.items():
            _,_,g0,g_1,g_2,g_3,angular,hopf,test=powers
            if angular or hopf:
                continue
            extracted[g0+g_1+g_2+g_3]+=sp.Rational(value)*N**(even//2)*g**g0*g1**g_1*g2**g_2*g3**g_3*h**test
    for old,new in zip(extracted,terms):
        assert sp.expand(old-new)==0
    # The independent routine varies the densitized Ricci divergence of a real
    # four-metric in logarithmic complex coordinates. Compare polynomial profiles.
    x,eta=sp.symbols("x y")
    profile=1+2*eta+eta**4
    for n,A,B in [(1,sp.Rational(3,5),sp.Rational(1,8)),
                  (3,sp.Rational(7,8),sp.Rational(-1,4))]:
        G=(1-eta**2)*(A+B*eta)
        mapping={N:n**2, g:G, g1:G.diff(eta), g2:G.diff(eta,2),g3:G.diff(eta,3)}
        coefficients=sp.Poly(sum(terms).subs(mapping),h)
        value=sum(coefficients.nth(k)*profile.diff(eta,k) for k in range(9))
        direct=real_curvature(n,A,B,0,0,0)
        assert sp.cancel(direct-value)==0
    return tuple(len(sp.Poly(term,N,g,g1,g2,g3,h).terms()) for term in terms)


def reduced_determinants():
    x,A,B,N,r,h=sp.symbols("x A B N r h")
    g=(1-x*x)*(A+B*x)
    integrate=lambda f:sp.factor(sp.integrate(f,(x,-1,1)))
    # Raw, unnormalized integrals for the two exceptional angular functions.
    radial=integrate(4*N*(N-1)**2*g.diff(x,2)/3)/48
    mix=integrate(x*4*N*(N-1)*g.diff(x)*g.diff(x,3)/3)/48
    axis=integrate(-4*N*g*g.diff(x,2)**2-8*N*g.diff(x,2)*g.diff(x)**2/3)/48
    assert sp.factor(radial+A*N*(N-1)**2/9)==0
    assert sp.factor(mix-2*A*B*N*(N-1)/9)==0
    assert sp.factor(axis+4*A*N*(A*A+3*B*B)/27)==0
    assert integrate(g.diff(x)*g.diff(x,3))==0
    d=axis/N+2*A*r/3-4*h/3
    beta=2*A/3
    det_b=beta**2-8*r/3
    # hvec^t adj(beta*I-4*S_h) hvec, with h the cubic invariant.
    hadj=beta*r+4*h
    det3=d*det_b-4*B**2*hadj/9
    radial_axis=d+4*A*B**2/9
    det_tail=-A*det_b/9-hadj/9
    v1,v2,v3=sp.symbols("v1 v2 v3")
    V=[v1,v2,v3]
    hvec=[(v-sum(V)/3)/2 for v in V]
    vals={A:sum(V)/2,r:sum(v**2 for v in hvec),h:sum(v**3 for v in hvec)}
    product=sp.prod(V)
    pairs=sum(a*b for a,b in combinations(V,2))
    assert sp.factor(radial_axis.subs(vals)+product/2)==0
    assert sp.factor(det_tail.subs(vals)+product/6)==0
    assert sp.factor(det3.subs(B**2,A**2-1).subs(vals)+2*product*(pairs-1)/3)==0
    # A genuine physical charge triple for which the centered subblock is singular.
    assert sp.factor(det_b.subs(vals).subs({v1:8,v2:2,v3:2}))==0


def legendre_rows(order,x):
    # Derivatives with respect to x are evaluated from exact polynomials, even at low degrees.
    for l in range(order):
        coef=[mp.mpf(c.p)/int(c.q) for c in sp.Poly(sp.legendre(l,poly_variable),poly_variable).all_coeffs()]
        row=[]
        for k in range(5):
            row.append(mp.polyval(coef,x) if coef else mp.mpf(0))
            coef=[c*(len(coef)-1-j) for j,c in enumerate(coef[:-1])]
        yield row


poly_variable=sp.Symbol("eta")


def truncated_reduction(V,n,zeta,order):
    """Direct Galerkin weak forms. Only the analytic proof takes an infinite-dimensional inverse."""
    N=mp.mpf(n*n)
    A=(sum(V)-zeta)/2
    B=mp.sqrt(A*A-1)
    centered=[(v-sum(V)/3)/2 for v in V]
    e=[(1/mp.sqrt(2),-1/mp.sqrt(2),0),(1/mp.sqrt(6),1/mp.sqrt(6),-2/mp.sqrt(6))]
    h=[mp.fdot(centered,vec) for vec in e]
    sh=mp.matrix([[sum(centered[k]*vi[k]*vj[k] for k in range(3)) for vj in e] for vi in e])
    rr=mp.fdot(h,h)
    keys=("mass","l","l2","g2","h0","h1","h2","h3","h4")
    entries={key:mp.matrix(order) for key in keys}
    nodes,weights=mp.gauss_quadrature(2*order+6,"legendre")
    for y,weight in zip(nodes,weights):
        g=(1-y*y)*(A+B*y)
        g1=B-2*A*y-3*B*y*y
        g2=-2*A-6*B*y
        g3=-6*B
        rows=list(legendre_rows(order,y))
        state=[]
        for u,v,w,x,four in rows:
            lu=-g*w-g1*v
            lup=-g*x-2*g1*w-g2*v
            fourth=g*g*four+4*g*g1*x+2*(g1*g1+g*g2)*w
            state.append((u,v,lu,lup,fourth))
        for i,(u,v,lu,lup,fu) in enumerate(state):
            for j,(z,t,lz,lzp,fz) in enumerate(state):
                mass=u*z; lap=g*v*t; lap2=lu*lz
                weak=(
                    mass,lap,lap2,g2*mass,
                    N*(N-1)**2*(3*N-4)*mass/3,
                    4*N*(N-1)*(-(3*N-2)*lap+(N-1)*g2*mass)/3,
                    2*N*(9*N-5)*lap2/3-N*(N-1)*g2*(z*lu+u*lz)/3+N*(N-1)*g1*g3*mass,
                    -4*N*g*lup*lzp-8*N*g2*lap2/3,
                    fu*fz)
                for key,val in zip(keys,weak):
                    entries[key][i,j]+=weight*val
    I,L,L2,G2=[entries[k] for k in keys[:4]]
    G=sum((zeta**j*entries['h'+str(4-j)] for j in range(5)),mp.matrix(order))/48-rr*L2/2
    F=-3*L2+2*N*zeta*L+N*(N-1)*zeta**2*I
    M=L2+zeta*N*(G2/3-2*L)+zeta**2*N*(N-mp.mpf(1)/3)*I
    matrix=mp.matrix(3*order)
    matrix[:order,:order]=G
    for i in range(2):
        a=slice((i+1)*order,(i+2)*order)
        matrix[:order,a]=-h[i]*F/6
        matrix[a,:order]=-h[i]*F/6
        for j in range(2):
            b=slice((j+1)*order,(j+2)*order)
            matrix[a,b]=-(int(i==j)*M+4*N*zeta*sh[i,j]*I)/2
    # Columns put the leading kernel first. For the radial vector use v=0,
    # and for the tilt use v=h*eta. The two constant species complete that kernel.
    basis=[]
    for i in range(order):
        col=mp.matrix(3*order,1);col[i]=1
        if i>0:
            for j in range(2):col[(j+1)*order+i]=h[j]
        basis.append(col)
    for i in range(2*order):
        col=mp.matrix(3*order,1);col[order+i]=1;basis.append(col)
    keep=([0] if n>1 else [])+[1,order,2*order]
    others=[k for k in range(3*order) if k not in keep and (k!=0 or n>1)]
    trans=mp.matrix([[basis[k][i] for k in keep+others] for i in range(3*order)])
    projected=trans.T*matrix*trans
    ecount=len(keep)
    S=projected[:ecount,:ecount]-projected[:ecount,ecount:]*(projected[ecount:,ecount:]**-1)*projected[ecount:,:ecount]
    D=mp.fprod(V)
    if n==1:
        target=-2*D*(sum(a*b for a,b in combinations(V,2))-1)/3
        scaled=mp.det(S)/(zeta**3*N**3)
    else:
        target=D**2/12
        scaled=mp.det(S)/(zeta**6*N**4*(N-1)**2)
    return abs(scaled/target-1)


if __name__=='__main__':
    counts=cone_identity()
    reduced_determinants()
    print("Exact angular/dilation coefficient comparisons, monomial counts by degree:",counts)
    print("Independent real Ricci-divergence variations agree as rational functions at orders one and three.")
    print("Both reduced determinants, the vanishing mean and the singular centered fixture agree exactly.")
    mp.mp.dps=65
    for vals,n,order in [((8,2,2),1,6),(('1.8','1.9','2.0'),2,7),((2,2,2),3,5)]:
        V=list(map(mp.mpf,vals))
        errors=[truncated_reduction(V,n,mp.mpf(v),order) for v in ('1e-4','1e-7')]
        assert errors[1]<mp.mpf('0.003') and errors[1]<errors[0]/500
        print("Pole test",vals,"order",n,"Legendre modes",order,
              "relative determinant errors at 1e-4 and 1e-7:",*(mp.nstr(v,8) for v in errors))
