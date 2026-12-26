"""The variational master equation and the full two-rotation quadratic form.

One check differentiates the local density in each independent affine jet
and compares its Euler derivative with a four-dimensional Christoffel
calculation. A second checks every term of the angular differential square.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial

import numpy as np
import sympy as sp
import mpmath as mp

from tensor_check import Jet, inverse2, tensor_residual


def matmul(a,b):
    return [[sum(a[i][j]*b[j][k] for j in range(2)) for k in range(2)] for i in range(2)]


def matrix(fn):
    return [[fn(i,j) for j in range(2)] for i in range(2)]


def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def make_g(seed):
    # det Hess(0) = 1, including with a non-diagonal positive Hessian.
    skew = Q(seed-2,3)
    coeffs = {(2,0,0):Q(1,2),(1,1,0):skew,(0,2,0):(1+skew**2)/2}
    for degree in range(3,9):
        for x in range(degree+1):
            raw = ((3*x*x+7*degree+seed*(x+1))%17)-8
            if raw:
                coeffs[x,degree-x,0] = Q(raw,2*degree+seed)
    return Jet(coeffs)


def log_unit(a):
    assert a.c[(0,0,0)] == 1
    delta = a-1
    result,power = Jet(),Jet.number(1)
    for j in range(1,Jet.order+Jet.eps_order+1):
        power = power*delta
        result += power*Q((-1)**(j-1),j)
    return result


def check_euler(seed):
    Jet.order,Jet.eps_order = 8,0
    g = make_g(seed)
    H = matrix(lambda i,j:g.derivative(i).derivative(j))
    full_geometry = tensor_residual(H).c.get((0,0,0),0)
    assert full_geometry != 0
    gradients = {}
    for x in range(5):
        for y in range(5-x):
            t = g
            for i in (0,)*x+(1,)*y:
                t=t.derivative(i)
            gradients[x,y]=t
    answer = [Q(0),Q(0)]
    # Each test of a jet is a fibre derivative, before integration by parts.
    for degree in range(2,5):
        for dx in range(degree+1):
            dy=degree-dx
            Jet.order,Jet.eps_order=degree,1
            eps = Jet({(0,0,1):Q(1)})
            def entry(i,j,*more):
                indices=(i,j)+more
                h=indices.count(0)
                key=(h,len(indices)-h)
                base=gradients[key]
                ret=Jet({p:v for p,v in base.c.items() if p[0]+p[1]<=degree})
                return ret+eps if key==(dx,dy) else ret
            angular = inverse2(matrix(entry))
            h1 = [matrix(lambda i,j:entry(i,j,h)) for h in range(2)]
            uh = [matmul(angular,m) for m in h1]
            def u2(h,l):
                lh = matmul(uh[l],uh[h])
                hl = matmul(uh[h],uh[l])
                second = matmul(angular,matrix(lambda i,j:entry(i,j,h,l)))
                return matmul(matrix(lambda i,j:lh[i][j]+hl[i][j]-second[i][j]),angular)
            db = {(i,j):u2(i,j) for i,j in product(range(2),repeat=2)}
            ric = matrix(lambda i,j: -sum(db[h,j][i][h] for h in range(2))*Q(1,2))
            R=2*(ric[0][0]+ric[1][1])
            pieces=[R*R,log_unit(det(angular))*det(ric)]
            for i,piece in enumerate(pieces):
                answer[i] += (-1)**degree*factorial(dx)*factorial(dy)*piece.c.get((dx,dy,1),0)
    assert answer[1] != 0
    assert answer[0]+Q(32,9)*answer[1] == 4*full_geometry
    assert (4*full_geometry-answer[0])/answer[1] == Q(32,9)
    print(f"Affine Euler derivative, seed {seed}: 4 times direct spacetime-base master =",4*full_geometry)


def square_identity():
    # Divide out exp(t z). The jet of an arbitrary cubic G is (G,G',G'',G''').
    g,h,j,c,t,v = sp.symbols("G H J C t v")
    def deriv(f):
        return (h*sp.diff(f,g)+j*sp.diff(f,h)+c*sp.diff(f,j)+t*f).expand()
    def L(f):
        return deriv(g*deriv(f))
    def Y(f):
        return (g*deriv(f)).expand()
    def P(f):
        return (v*f+L(f)).expand()
    def A(f):
        return (v*v*f+v*(2*L(f)-f)+deriv(deriv(g**2*deriv(deriv(f))))).expand()
    def W(f):
        return P(f)-f
    measured=(A(A(sp.S.One))/2-sp.Rational(2,3)*v*W((1-j)*W(sp.S.One))).expand()
    # Independently right-ordered coefficients from the affine divergence
    # calculation (4), (72a). All polynomials P stand to the right of Y.
    powers=[sp.S.One]
    for _ in range(4):
        powers.append(P(powers[-1]))
    target=(powers[4]/2-j*powers[3]+(j*j/2-3*c*h+5*v*(j-1)/3)*powers[2]
            +v*(14*c*h-3*j*j-j+4)*powers[1]/3
            +((j-1)**2/2-c*h)*v*v+2*v*(j-1-c*h)/3
            +c*(-v*Y(powers[0])/3+10*v*Y(powers[1])/3-3*Y(powers[2])))
    assert sp.Poly(target-measured,g,h,j,c,t,v).is_zero
    wrong=(1-j)*W(W(sp.S.One))
    assert sp.Poly(W((1-j)*W(sp.S.One))-wrong,g,h,j,c,t,v).is_zero is False
    terms=len(sp.Poly(measured,g,h,j,c,t,v).terms())
    print(f"Full radial-angular square at independent rotations: all {terms} polynomial coefficients agree.")


def vacuum_and_sharpness():
    r,s = sp.symbols("r s",positive=True)
    lap=lambda f: sp.diff(r**2*(1+s*r)*sp.diff(f,r),r)/r
    assert sp.simplify(lap(1/r)+s/r)==0
    # The sharp radial constant at the equal cone is approached by long
    # Fourier wave packets at small xi and zero angular momentum.
    from indicial import eigenvalue
    u,k,ell=sp.symbols("u k ell",positive=True)
    lam=ell*(ell+1)
    V=1+2*k
    A=(u+k*lam)*(u+k*(lam-2))+V*u
    diag=4*eigenvalue(1+sp.I*sp.sqrt(u),lam,k)
    assert sp.expand(diag-2*A**2-sp.Rational(8,3)*V*u*(u+k*lam+1)**2)==0
    assert sp.factor(sp.limit(diag.subs(ell,0)/u,u,0)-8*V/3)==0
    assert sp.factor(diag.subs({ell:2,u:0})-1152*k**4)==0
    print("Sharp equal-cone angular and radial constants and the Bergmann ground state passed.")


def check_quadratic_pairing():
    # Direct angular matrices in a normalized polynomial basis. Values of
    # v are real negative radial spectral parameters. High extra polynomial
    # degrees keep the intermediate actions untruncated.
    from numpy.polynomial.legendre import Legendre,leggauss
    x,w=leggauss(48)
    for alpha,beta in ((2/7,3/7),(0.58,0.29),(0.16,0.43)):
        a,d=(alpha+beta)/2,(alpha-beta)/2
        G=Legendre([1,0,-1])*Legendre([a,d])*(2/3)
        assert np.min(1-G.deriv(2)(x))>0
        for v in (-0.12,-4.3):
            basis=[Legendre.basis(i)*np.sqrt((2*i+1)/2) for i in range(7)]
            g1,g2,g3=G.deriv(),G.deriv(2),G.deriv(3)
            def L(p):
                return (G*p.deriv()).deriv()
            def A(p):
                return v*v*p+v*(2*L(p)-p)+(G*G*p.deriv(2)).deriv(2)
            def W(p):
                return (v-1)*p+L(p)
            def original(p):
                P=[p]
                for _ in range(4):
                    P.append(v*P[-1]+L(P[-1]))
                return (P[4]/2-g2*P[3]+(g2*g2/2-3*g3*g1+5*v*(g2-1)/3)*P[2]
                        +v*(14*g3*g1-3*g2*g2-g2+4)*P[1]/3
                        +(((g2-1)**2/2-g3*g1)*v*v+2*v*(g2-1-g3*g1)/3)*p
                        +g3*G*(-v*p.deriv()/3+10*v*P[1].deriv()/3-3*P[2].deriv()))
            E=np.array([[np.dot(w,p(x)*original(q)(x)) for q in basis] for p in basis])
            S=np.array([[np.dot(w,A(p)(x)*A(q)(x)/2
                                -2*v/3*(1-g2(x))*W(p)(x)*W(q)(x)) for q in basis] for p in basis])
            assert np.linalg.norm(E-S) < 2e-11*np.linalg.norm(S)
            assert np.min(np.linalg.eigvalsh((E+E.T)/2))>0
    print("Six positive finite-dimensional forms agree with independent Legendre quadrature.")


def rough_horizon_end():
    from indicial import eigenvalue
    v=sp.symbols("v")
    k=sp.Rational(2,5)
    j=19
    # v is the radial Casimir parameter, not the angular eigenvalue.
    quartic=sp.Poly(eigenvalue(1+sp.sqrt(v),j*(j+1),k).expand(),v).monic()
    boxes=quartic.intervals(eps=sp.Rational(1,10**70))
    assert len(boxes)==4 and all(m==1 and a>8**2 for (a,b),m in boxes)
    def moment(poly):
        return sp.Poly(poly,v).rem(quartic).nth(3)
    assert [moment(sp.prod(v-i*i for i in range(h)))/(sp.factorial(h-1)*sp.factorial(h))
            for h in range(1,4)] == [0,0,sp.Rational(1,12)]
    assert moment(1)==0
    mp.mp.dps=90
    def real(rat):
        return mp.mpf(int(rat.p))/int(rat.q)
    roots=[real((a+b)/2) for (a,b),_ in boxes]
    weights=[1/mp.fprod(x-y for l,y in enumerate(roots) if l!=i) for i,x in enumerate(roots)]
    def continued(u):
        value=mp.mpc(0)
        for root,weight in zip(roots,weights):
            nu=mp.sqrt(root)
            H=u**(-nu)*mp.hyp2f1(nu,nu+1,2*nu+1,-1/u)
            value+=weight*H*mp.gamma(nu+1)**2/mp.gamma(2*nu+1)
        return value
    for power in (4,7,10):
        h=mp.mpf(10)**(-power)
        u=mp.mpc(-h,h**7)
        logcoef=mp.im(continued(u))/(mp.pi*(-h)**3)
        assert abs(logcoef-mp.mpf(1)/12)<10*h
    print("Fractional horizon powers at j=19 exceed eight; opposite analytic continuations recover log coefficient",
          mp.nstr(logcoef,15),"(exactly 1/12 in the limit).")


if __name__=='__main__':
    for case in (1,2,3):
        check_euler(case)
    square_identity()
    vacuum_and_sharpness()
    check_quadratic_pairing()
    rough_horizon_end()
