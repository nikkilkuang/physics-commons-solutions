"""Generic transverse spectral obstruction and signed reference fields on Nil and SL(2,R)."""

import mpmath as mp
import sympy as sp

from check_hopf_stu import gravitational_quartic


def signed_reference():
    x,b = sp.symbols("x b", nonzero=True)
    h = sp.symbols("h1:4", positive=True)
    H = sum(h)
    a = 1-4*H
    s2 = sum(h[i]*h[(i+1)%3] for i in range(3))
    u = [hi+b*x for hi in h]
    p = [-2*(H-hi)-2*b*x for hi in h]
    v,w = 1+4*b*x,s2+2*b*H*x+2*b*b*x*x
    euler = lambda f: x*sp.diff(f,x)
    residuals = [euler(v)-2*(a-v-sum(p)),euler(w)-2*w-sum(ui*pi for ui,pi in zip(u,p))
                 -2*sum(u[i]*u[(i+1)%3] for i in range(3))]
    for i in range(3):
        j,k = (i+1)%3,(i+2)%3
        conserved = -h[i]+p[j].subs(x,0)*p[k].subs(x,0)-2*s2
        residuals.extend([euler(p[i])+p[i]+2*(u[j]+u[k]),
                          v*(euler(u[i])-u[i])+p[j]*p[k]-2*w-conserved])
    assert all(sp.expand(r)==0 for r in residuals)
    field = x/u[0]
    lhs = x*v*sp.diff(sp.log(field),x)**2
    rhs = (1-b*field)**2*(1-b*field+4*b*h[0]*field)/(h[0]*field)
    assert sp.factor(lhs-rhs)==0
    print("All eight radial BPS/Maxwell equations and the physical electric gradient identity hold at arbitrary signed radial slope.")


def test_polynomial():
    L,n,a = sp.symbols("L n a")
    A,B = sp.symbols("A B")
    c = [(1-a)*v for v in (A,B,-A-B)]
    r,h = sum(v*v for v in c),sum(v**3 for v in c)
    p = -n*n
    v = L+p
    S = 1+2*a
    Q = gravitational_quartic(v,L,0,S)
    M = v*v+S*p/3
    mix = v*v+(1-4*L)*v-L
    D = ((Q-24*r*L*L)*(M*M-sp.Rational(8,3)*r*p*p)
         +sp.Rational(8,3)*mix**2*(r*M+4*p*h))
    assert sp.Poly(D,L).LC()==1
    assert sp.degree(D,L)==8 and sp.degree(Q,L)==4
    flat = sp.prod((n+1-k)*(n+2-k)-L for k in range(4))
    assert sp.expand(Q.subs(a,1)-flat)==0
    assert sp.factor(D.subs(a,1)-flat*((L-n*(n+1))*(L-n*(n-1)))**2)==0
    # An explicit genuinely unequal charge triple and square-torus certificate.
    X = [sp.Integer(2),sp.Integer(1),sp.Rational(1,2)]
    lam = sum(X)**2-4*sum(1/y for y in X)
    assert lam == -sp.Rational(7,4)
    A0 = -lam+sum(X)**2
    assert A0 == 14
    hi = [1/(A0*y) for y in X]
    assert hi == [sp.Rational(1,28),sp.Rational(1,14),sp.Rational(1,7)]
    centered = [2*(v-sum(hi)/3) for v in hi]
    determinants = D.subs({a:0,A:centered[0],B:centered[1]})
    t = sp.Symbol("t")
    assert sp.Poly(t**9-2,t).is_irreducible
    checks=0
    for nn in (1,2,4,17,45):
        for norm2 in (1,2,4,5,13):
            poly = sp.Poly(determinants.subs({n:nn,L:norm2*t}),t)
            assert poly.degree()==8 and sp.gcd(poly,sp.Poly(t**9-2,t)).degree()==0
            checks += 1
    print("Exact monicity, flat-continuation factorization and degree-nine Nil torus certificate;",
          checks,"sampled polynomial gcds equal 1.")


def numerical_eikonal():
    mp.mp.dps=60
    worst=mp.mpf(0)
    for fields,delta in (([1,1,1],mp.sqrt(3)),([2,1,mp.mpf("0.5")],mp.sqrt(7)/2),
                         ([2,1,mp.mpf("0.5")],mp.mpf("0.8"))):
        A=delta**2+sum(fields)**2
        h=[1/(A*xi) for xi in fields]
        for b in map(mp.mpf,("-1.4","0","1.9")):
            x=mp.mpf("0.0017")
            T=mp.fprod(hi+b*x for hi in h)**(mp.mpf(1)/3)
            f=x/T
            p2=sum(h[i]*h[(i+1)%3] for i in range(3))
            omega=(p2+2*b*sum(h)*x+2*b*b*x*x)/x
            # Invert the original mixed time-fiber metric including a radial
            # time shift. The scalar norm must be independent of this section.
            angle=mp.matrix([1,mp.mpf("0.82"),omega])
            metric=mp.diag([0,1/(f*x*(1+4*b*x)),x*(1+4*b*x)/f])-f*f*angle*angle.T
            inv=metric**-1
            for hi in h:
                U=lambda s:s/(hi+b*s)
                val=U(x)
                norm=inv[1,1]*mp.diff(lambda s:mp.log(U(s)),x)**2
                expected=f*(1-b*val)**2*(1-b*val+4*b*hi*val)/(hi*val)
                worst=max(worst,abs(norm-expected)/(1+abs(expected)))
    assert worst<mp.mpf("1e-54")
    print("Independent inverse-spacetime-metric gradient in nine signed models: maximum scaled discrepancy",
          mp.nstr(worst,5))


if __name__=="__main__":
    signed_reference()
    test_polynomial()
    numerical_eikonal()
