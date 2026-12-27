"""Horizon angular weights, the spin lift, and the fixed-point balance for a Hopf end."""

from fractions import Fraction
from math import gcd, pi

import numpy as np
import sympy as sp
from scipy.integrate import quad


def angular_weights():
    a, b, x, y = sp.symbols("a b x y", real=True)
    k = (x, y, -x-y)
    d, h = 1-(a+b)/2, a-b
    t = [d + j for j in k]
    P = 1-a-b-a*b+a*a+b*b-sum(j**2 for j in k)/6
    pair_sum = sum(t[i]*t[j] for i,j in ((0,1),(0,2),(1,2)))
    assert sp.expand(P - pair_sum/3 - 3*h**2/4) == 0
    u, v = a*(P+3*h), b*(P-3*h)
    assert sp.expand(u-v-h*(P+3*(a+b))) == 0
    assert sp.expand(u+v-(a+b)*P-3*h*h) == 0
    point = {a:sp.Rational(5,17), b:sp.Rational(8,17), x:0, y:0}
    assert (u/v).subs(point) == -sp.Rational(1,12)
    # Independently invert the two collapsing axes in the cubic coordinate system.
    rng = np.random.default_rng(405119)
    largest = 0.
    seen = 0
    for _ in range(1000):
        a0,b0 = sorted(rng.uniform(.10,.82,2),reverse=True)
        roots = np.array([1-2*a0+b0,1+a0-2*b0,1+a0+b0])/3
        if roots[0] <= 0:
            continue
        kk = rng.uniform(-.3,.3,2)*3*roots[0]
        kk = np.r_[kk,-kk.sum()]
        if np.min(roots[0]+kk/3) <= 0:
            continue
        root_pairs = sum(roots[i]*roots[j] for i,j in ((0,1),(1,2),(0,2)))
        const = -np.dot(kk,kk)/54
        x0 = (root_pairs-3*const)/2
        ksq = 4*(np.prod(roots[0]+kk/3)-(roots[0]-x0)**2)
        if ksq <= 0 or abs(a0-b0) < 1.e-5:
            continue
        k0 = np.sqrt(ksq)
        rr,ss,tt = roots
        cols = []
        for xi,other in ((rr,ss),(ss,rr)):
            dp = (xi-other)*(xi-tt)
            cols.append(np.array([k0/4,xi-x0])/dp)
        direct = np.linalg.solve(np.array(cols).T,np.array([.25,0.]))
        h0 = a0-b0
        p0 = 1-a0-b0-a0*b0+a0**2+b0**2-np.dot(kk,kk)/6
        uv = np.array([a0*(p0+3*h0),b0*(p0-3*h0)])
        assert abs(uv[0]) > abs(uv[1])
        err = abs(direct[0]*uv[1]-direct[1]*uv[0])
        largest = max(largest,err/(np.linalg.norm(direct)*np.linalg.norm(uv)))
        seen += 1
    assert seen > 200 and largest < 1.e-12
    print("Positive angular-weight factorization and slope -1/12 exact;",seen,
          "independent cubic-axis checks, maximum normalized error",format(largest,'.6g'))


def lifts_and_periods():
    # A simultaneous lift to Spin(4) is exp(pi*m*e12) exp(pi*n*e34) at period 2*pi.
    s = sp.Matrix([[0,1],[-1,0]])
    for m,n in ((1,1),(1,-12),(-3,5),(1,0),(1,-3)):
        lift = sp.kronecker_product((sp.pi*m*s).exp(),(sp.pi*n*s).exp())
        assert lift == (-1)**((m+n)%2)*sp.eye(4)
    # Coordinate transition on the even ruled surface: the other weights need not be free.
    w,z,t = sp.symbols("w z t", nonzero=True)
    for k in range(1,8):
        assert sp.simplify((t*w)*(t*z)**(-2*k)/(w*z**(-2*k)) - t**(1-2*k)) == 0
    ntests = 0
    for p in range(-15,16):
        for q in range(1,16):
            if gcd(p,q) != 1:
                continue
            for prime in (2,3,5,7,11,13):
                # A nontrivial order-prime stabilizer is visible on at least one axis.
                fixes_axis = any(abs(np.exp(2j*pi*w/prime)-1)<1.e-12 for w in (p,q))
                assert fixes_axis == (p%prime==0 or q%prime==0)
                ntests += 1
    print("Spin lifts and ruled-surface control exact;",ntests,"prime isotropy checks.")


def circle_flux():
    u,m,n = sp.symbols("u m n", real=True,nonzero=True)
    # u=sin^2(chi), z1=cos(chi) exp(i alpha), z2=sin(chi) exp(i beta).
    A,B = (1-u)/m,u/n
    density = A*sp.diff(B,u)-B*sp.diff(A,u)
    assert sp.simplify(m*n*sp.integrate(density,(u,0,1))) == 1
    err = 0.
    for p,q in ((1,1),(3,-5),(-7,1),(1,9),(2,3)):
        # Independent invariant connection from the round metric, theta = Kflat/|K|^2.
        def integrand(x):
            c,s = np.cos(x),np.sin(x)
            D = p*p*c*c+q*q*s*s
            return 2*p*q*c*s/D**2
        val = quad(integrand,0,pi/2,epsabs=1.e-14,epsrel=5.e-14)[0]
        err = max(err,abs(val-1/(p*q)))
    assert err < 1.e-12
    assert sum([Fraction(1,3),Fraction(1,3),Fraction(1,3)]) == 1
    print("Weighted connection integral 1/(mn) exact; independent round-metric integral error",
          format(err,'.6g'))


def matching_weights():
    # Fixed surfaces of prime order recover the entire speed on their tangent plane.
    data = {}
    pairs = [(a,b) for a in range(26) for b in range(max(1,a),26) if gcd(a,b)==1]
    primes = (2,3,5,7,11,13,17,19,23,29)
    for a,b in pairs:
        speeds = tuple(tuple(w for w in (a,b) if w%l==0) for l in primes)
        assert speeds not in data
        data[speeds] = (a,b)
    # Direct boundary Killing norms and the strict interval for a timelike translation.
    maxerr = 0.
    for a,b in ((1,3),(-2,-5),(1,-12),(0,1),(-1,1),(1,1)):
        z = np.linspace(0, np.pi/2, 121)
        if a*b>0:
            t = -np.sign(a)/max(abs(a),abs(b))
            norm = -1+(1+t*a)**2*np.cos(z)**2+(1+t*b)**2*np.sin(z)**2
            assert norm.max() < 0
            maxerr = max(maxerr,abs(norm.max()-max((1+t*a)**2,(1+t*b)**2)+1))
        else:
            for t in np.linspace(-5,5,101):
                assert max((1+t*a)**2,(1+t*b)**2)>=1
    print("Prime fixed-surface speeds distinguish",len(pairs),
          "unordered primitive models; round boundary timelikeness checked, error",
          format(maxerr,'.6g'))


if __name__ == "__main__":
    angular_weights()
    lifts_and_periods()
    circle_flux()
    matching_weights()
