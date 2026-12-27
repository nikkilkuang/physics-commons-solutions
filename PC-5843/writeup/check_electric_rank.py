"""Algebraic, local-coordinate and five-dimensional checks of the STU electric rank test."""
from itertools import combinations

import mpmath as mp
import sympy as sp

from check_hopf_stu import gravitational_quartic


def trace_and_endpoint():
    n, L, a = sp.symbols("n L A")
    c, b, p = sp.symbols("c b p")
    d = n*(n+1)-L
    d1 = (n+1)*(n+2)-L
    r = 2*(a-1)
    scalar = -(d*d1-r*L)*b
    # Vary the relative magnetic trace in fixed complex coordinates, then
    # shift the level of the unperturbed moment by -(n+1)*x^(n+1)*b*Y.
    fixed = d*p-c*(n+1-L)*b
    marked = fixed+c*(n+1)*b
    assert sp.factor(marked-c*scalar/r - d*(p+c*d1*b/r)) == 0
    hs = sp.Matrix(sp.symbols("h1:4", positive=True))
    unit = sp.ones(3,1)
    H = sum(hs)
    H2 = sum(hs[i]*hs[j] for i,j in combinations(range(3),2))
    H3 = sp.prod(hs)
    center = sp.eye(3)-unit*unit.T/3
    charge = 2*center*hs
    y = unit*2-6*H3/H2*hs.applyfunc(lambda hi: 1/hi)
    assert sp.factor(sum(y)) == 0
    assert (center*sp.diag(*hs)*y-charge).applyfunc(sp.factor) == sp.zeros(3,1)
    S = 3-8*H
    A = 1-4*H
    L0 = n*(n+1)
    mag = (n*n-S*n*n/3)*center+4*n*n*center*sp.diag(*charge)*center
    assert (mag-8*n*n*center*sp.diag(*hs)*center).applyfunc(sp.factor) == sp.zeros(3)
    B = -4*n*n*(n+1)
    grav = gravitational_quartic(n,L0,0,S)
    schur = sp.factor((grav-24*charge.dot(charge)*L0**2
                       -8*B*(n+1)*charge.dot(y)/6)/(n*n*(n+1)**2))
    assert sp.factor(schur+192*(H3-H2**2)/H2) == 0
    det = sp.factor(sp.Matrix.hstack(unit,charge,center*charge.applyfunc(lambda z:z*z)).det())
    assert sp.factor(det-8*(hs[1]-hs[0])*(hs[2]-hs[0])*(hs[2]-hs[1])) == 0
    print("Moment-level trace, centered Vandermonde and complete endpoint "
          "Schur complement -192*(H3-H2^2)/H2 agree exactly.")


def repeated_and_control():
    n,y,H,p = sp.symbols("n y H p")
    L = n*(n+1)+y
    v = n+y
    d1 = 2*(n+1)-y
    c = H*(1-3*p)/3
    S = 3-8*H
    r = -8*H
    F = -y*d1-r*L
    B = v*v+(1-4*L)*v-L
    M = v*v-S*n*n/3
    E = r*B-3*d1*(M-4*n*n*c)
    denom = (2*n+1)*L-n*(n+1)
    H_normal = (2*n+1)*y*d1/(8*denom)
    assert sp.factor(((2*n+1)*F+r*n*(n+1)).subs(H,H_normal)) == 0
    assert sp.factor(E.subs(H,H_normal)
                     +3*n*n*y*d1**2*((2*n+1)*p+2*n-1)/(2*denom)) == 0
    H_aligned = y*d1/(8*L)
    angular_factor = n*d1*(1+p)+2*y
    assert sp.factor(E.subs(H,H_aligned)
                     +3*n*y*d1*angular_factor/(2*L)) == 0
    assert sp.factor(B.subs(y,2*(n+1))+12*(n+1)**3) == 0
    # The rank condition alone has a real physical first-order kernel in the
    # two-equal branch. This is a cone mode, not a standard-end solution.
    sub = {n:1,y:-sp.Rational(4,3),H:sp.Rational(2,9),p:sp.Rational(2,3)}
    C = sp.factor(gravitational_quartic(v,L,0,S)-24*6*c*c*L**2+8*6*c*c*B*d1/r)
    assert [sp.factor(q.subs(sub)) for q in (E,C,B,1-4*H,L)] == [0,0,0,sp.Rational(1,9),sp.Rational(2,3)]
    assert sp.factor(((2*n+1)*F+r*n*(n+1)).subs(sub)) != 0
    h = [sp.Rational(1,27),sp.Rational(1,27),sp.Rational(4,27)]
    H2 = sum(h[i]*h[j] for i,j in combinations(range(3),2))
    assert sp.prod(h)-H2**2 == sp.Rational(1,19683)
    print("Both repeated-charge exclusions verified. At h=(1,1,4)/27, "
          "the rank-one linear control has n=1, L=2/3, A=1/9, "
          "H3-H2^2=1/19683 and nonzero squared-gradient residual.")


def inhomogeneous_exchange():
    # At an unequal-spin embedded minimal cone, an aligned relative trace is
    # proportional to b^(1-n). Shift the rational coordinate to its pole b=0.
    t = sp.symbols("t")
    slope = sp.Rational(1,10)
    a = sp.Rational(3,5)
    eta = (1-a-t)/(3*slope)
    G = (1-eta**2)*(a+slope*eta)
    def L(function):
        return -9*slope*slope*sp.diff(G*function.diff(t),t)
    for n in range(1,9):
        trace = t**(1-n)
        pot = sp.factor(-3*(n*(n-1)*trace-L(trace))/(2*n*n*t))
        residual = sp.expand(n*(n+1)*pot-L(pot)-trace)
        if n == 1:
            assert pot == 0 and residual == -1
        else:
            leading_term = residual.as_leading_term(t)
            assert sp.degree(sp.denom(leading_term),t) == n+4
            predicted = -sp.Rational(3,2)*n*(n-1)*(n+2)*(n+3)*(9*slope*slope*G.subs(t,0))**2/n**2
            assert sp.factor(leading_term*t**(n+4)-predicted) == 0
    # Transverse (0,1) angular form alpha=e^(iq psi+i m phi)*a(deta/G-i dphi).
    # For q>0 the two necessary endpoint inequalities never overlap.
    checks = 0
    for q in range(1,12):
        for m in range(-18,19):
            assert not (m+q<0 and m-q>0)
            checks += 1
    print("Eight exchange-odd radial orders reproduce the exterior-pole "
          "obstruction. The two axis inequalities exclude all",checks,"signed mixed-form controls.")


def physical_tests():
    mp.mp.dps = 70
    largest = mp.mpf(0)
    fields = 0
    # Independent five-dimensional equal-spin solutions from hep-th/0401129
    # in the source's R coordinate, with AdS radius one and mostly-plus norm.
    triples = [("0.21","0.48","0.67"),("0.4","0.4","0.9"),("0.7","0.7","0.7")]
    for raw in triples:
        mu = list(map(mp.mpf,raw))
        a1 = sum(mu)
        a2 = sum(mu[i]*mu[j] for i,j in combinations(range(3),2))
        a3 = mp.fprod(mu)
        a = 1/(1+a1)
        hs = [a*m/4 for m in mu]
        h2 = sum(hs[i]*hs[j] for i,j in combinations(range(3),2))
        h3 = mp.fprod(hs)
        gap = 4*a3*(1+a1)-a2**2
        assert gap>0
        measured = h3-h2*h2
        largest = max(largest,abs(measured-gap*a**4/256))
        for radius in map(mp.mpf,("0.1","0.8","2.1","7")):
            def fields5(b):
                rhs = [1+m/b**2 for m in mu]
                f = mp.fprod(rhs)**(-mp.mpf(1)/3)
                sc = [1/(hi*f) for hi in rhs]
                return f,sc
            f,sc = fields5(radius)
            radial_inv = f*(1+a1+radius**2)
            x = a*radius**2/4
            for i, hi in enumerate(hs):
                def U(b):
                    fb,xb = fields5(b)
                    return fb*xb[i]
                e = U(radius)
                direct = radial_inv*(mp.diff(U,radius)/e)**2
                model = (1-e)**2*(1+(4*hi-1)*e)/(hi*sc[i])
                largest=max(largest,abs(direct-model)/(1+abs(model)),
                            abs(e-x/(hi+x)))
                fields+=1
    # The general KLR electric potential in the co-rotating coordinate
    # system is E_i=r^2/(r^2+C_i(theta)), in the STU solution of hep-th/0601156.
    for a,b in [(mp.mpf("0.31"),mp.mpf("0.17")),(mp.mpf("0.21"),mp.mpf("0.21"))]:
        Xa,Xb = 1-a*a,1-b*b
        product = mp.sqrt(Xa*Xb)
        mean = (2*(a+b+a*b)+3*(1-product))/(3*product)
        mu = [mean+mp.mpf("0.012"),mean-mp.mpf("0.005"),mean-mp.mpf("0.007")]
        area_sq = ((1+sum(mu))*mp.fprod(mu)
                   -sum(mu[i]*mu[j] for i,j in combinations(range(3),2))**2/4
                   -(mp.sqrt(Xa)-mp.sqrt(Xb))**2*mp.fprod([1+m for m in mu])/product)
        assert min(mu)>mp.sqrt(Xb/Xa)-1 and area_sq>0
        for rr,t in [(mp.mpf("0.8"),mp.mpf("0.32")),(mp.mpf("2.3"),mp.mpf("0.81"))]:
            def E(i,u,w):
                C = product*(1+mu[i])-Xa*(1-w)-Xb*w
                return u/(u+C)
            for i,j in combinations(range(3),2):
                dr = lambda k: mp.diff(lambda u:E(k,u,t),rr)
                dt = lambda k: mp.diff(lambda w:E(k,rr,w),t)
                actual = dr(i)*dt(j)-dr(j)*dt(i)
                wanted = (Xa-Xb)*product*(mu[j]-mu[i])*(E(i,rr,t)*E(j,rr,t))**2/rr**3
                largest=max(largest,abs(actual-wanted))
                if a != b:
                    assert abs(actual)>mp.mpf("1e-10")
    assert largest<mp.mpf("1e-63")
    print("Five-dimensional checks:",fields,"radial species comparisons and "
          "12 KLR electric Jacobian minors; largest scaled discrepancy",mp.nstr(largest,12))


if __name__ == "__main__":
    trace_and_endpoint()
    repeated_and_control()
    inhomogeneous_exchange()
    physical_tests()
