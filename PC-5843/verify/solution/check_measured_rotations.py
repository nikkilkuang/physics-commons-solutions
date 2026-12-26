"""Exact period direction, rational pole tests and denominator obstruction."""
from fractions import Fraction
from math import gcd

import mpmath as mp
import sympy as sp


def rational_directions():
    s,z,x,y,q=sp.symbols("s z x y q")
    roots=[x,y,z]
    deriv=[sp.prod(r-o for o in roots if o!=r) for r in roots]
    weights=[(r-q)/d for r,d in zip(roots,deriv)]
    assert sp.factor(sum(weights))==0
    ratio=(z-x)*(y-q)/((z-y)*(x-q))
    assert sp.factor(ratio+weights[1]/weights[0])==0
    assert sp.factor(ratio.subs({x:y,y:z,z:x},simultaneous=True)-(ratio-1)/ratio)==0
    assert sp.factor(ratio.subs({x:y,y:x},simultaneous=True)-1/ratio)==0
    # One rational root z, real quadratic pair x and y.
    assert sp.factor((weights[0]-weights[1])*(x-y)*(x-z)*(y-z)
                     +q*(x+y-2*z)-2*x*y+z*(x+y))==0
    for r,h,v,mark,expected in [
            (3,2,-1,3,True),(3,2,-1,2,True),(3,2,-1,1,False),
            (1,2,-1,1,True),(1,2,-1,0,False)]:
        r,h,v,mark=map(sp.Integer,(r,h,v,mark))
        a,b=sp.solve(s*s-h*s+v,s)
        vals={x:a,y:b,z:r,q:mark}
        slope=sp.cancel(ratio.subs(vals)).simplify()
        algebraic=mark==r or (2*r-h)*mark==r*h-2*v
        assert algebraic==expected and bool(slope.is_rational)==expected
    print("Both generators of the cubic-root permutation group and both quadratic-factor exceptions agree exactly.")


def physical_fixture():
    s,z=sp.symbols("s z")
    u=[sp.Rational(1,2),sp.S.One,sp.Integer(2)]
    m,k2,tau=24,12,sp.Rational(1,4)
    H=sp.prod(s+x for x in u)
    P=sp.Poly(H-6*(s+tau)**2-sp.Rational(1,2),s)
    assert 8*P.as_expr()==8*s**3-20*s**2+4*s+1
    residual=sp.Poly(8*P.as_expr(),s,modulus=3)
    assert all(residual.eval(x)!=0 for x in range(3))
    assert [sp.sign(P.eval(t)) for t in [-u[0],0,sp.Rational(1,2),3]]==[-1,1,-1,1]
    assert sp.discriminant(8*P.as_expr(),s)>0
    YY, YT, TT=m-k2,-m*tau,4*(1-P.eval(0))
    assert (YY-k2,2*(YY**2+k2**2),YT)==(0,576,-6)
    gram=sp.Matrix([[ (u[i]*u[j]*YY+(u[i]+u[j])*YT+TT)/(u[i]*u[j])**2
                      for j in range(2)] for i in range(2)])
    assert gram==sp.Matrix([[8,2],[2,sp.Rational(7,2)]])
    # Projective period in the alternative angular system of the unified solution.
    mp.mp.dps=75
    x,y,z=mp.polyroots([8,-20,4,1])
    d=mp.mpf(1)/4
    w=-(y+d)*(x-y)*(x-z)/((x+d)*(y-x)*(y-z))
    a,b=(z-x)/6,(z-y)/6
    k=[mp.mpf(-1)/3,-mp.mpf(1)/12,mp.mpf(5)/12]
    c1=-sum(q*q for q in k)/6
    pstar=1-a-b-a*b+a*a+b*b+c1
    physical=a*(pstar+3*(a-b))/(b*(pstar-3*(a-b)))
    assert abs(physical-w)<mp.mpf("1e-70")
    print("Rational three-species spacetime fixture (0,576,-6); independent primitive-angle direction",
          mp.nstr(physical,18))


def denominator_control():
    # Finite check of the rational-root condition by modular cubics, independent
    # of the valuation proof. A polynomial with a rational root has a zero
    # modulo every prime not dividing its leading coefficient.
    count=0
    primes=list(sp.primerange(5,350))
    for q in range(1,181):
        factors=sp.factorint(q)
        if not any(p>3 and k%3 for p,k in factors.items()):
            continue
        for p in range(1,q):
            t=Fraction(p,q)
            if gcd(p,q)!=1 or not Fraction(1,5)<t<Fraction(2,7):
                continue
            # 2*q^2*Pi(s) for the same data with variable displacement.
            coeff=[2*q*q,-5*q*q,7*q*q-24*p*q,q*q-12*p*p]
            def excludes(prime):
                if coeff[0]%prime==0:
                    return False
                return all((((coeff[0]*x+coeff[1])*x+coeff[2])*x+coeff[3])%prime!=0 for x in range(prime))
            if not any(excludes(prime) for prime in primes):
                X=sp.Symbol('X')
                assert sp.Poly.from_list(coeff,gens=X).is_irreducible
            count+=1
    print("All",count,"small reduced displacements with a denominator obstruction give irreducible cubics.")


if __name__=="__main__":
    rational_directions()
    physical_fixture()
    denominator_control()
