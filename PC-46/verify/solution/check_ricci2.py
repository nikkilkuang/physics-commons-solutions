"""A direct second-order 4D Einstein isotropy test in co-rotating coordinates.

Compute the metric's two-jet at two latitudes and form the Ricci tensor. No
Hartle source residual or exterior comparison enters the curvature calculation.
The supplied radial jets solve the radial equations stated in the paper.
"""

from functools import lru_cache
from itertools import product

import sympy as sp


def check():
    r,c,z,t,n,w,e,h,v,mu = sp.symbols("r c z t n w e h v mu")
    # n=N^2; coordinates are (time, log r, cos theta, azimuth).
    b,d,y = 1-2*c,c+z,t+z
    kspin = r**2*b*w**2*e**2/(36*n)
    s2 = 2*r**2*w**2*y/(3*n)
    ssum = 6*kspin+s2
    a = -2*d/b+(y-2*c)/d
    states = (r,c,z,t,n,w,e,h,v)
    dots = (r,t-c,2*z-y*d/b,2*t-y*d/b,2*n*d/b,w*e,
            (4+e)*y/b-e*(3+e),a*h+2*v/d+d/b*ssum+(ssum-12*kspin)/(2*d),
            2*d/b*h-(1+d/b)*ssum)
    # The t derivative uses d rho/dp=1 just to select a local background.
    def radial(expression):
        return sum(sp.diff(expression,q)*value for q,value in zip(states,dots))

    data = [[sp.Rational(k,100) for k in row] for row in [
        (100,20,10,42,75,50,60,9,-2),
        (120,31,5,45,49,70,95,-7,4)]]
    allp = sp.Rational(1,2)*(3*mu**2-1)
    si = 1-mu**2
    # Each entry is (order, i, j, radial factor, angular factor).
    terms = [(0,0,0,-n,1),(0,1,1,r*r/b,1),(0,2,2,r*r,1/si),(0,3,3,r*r,si),
             (1,0,3,r*r*w,si),(2,0,0,-2*n*h,allp),(2,0,0,r*r*w*w,si),
             (2,1,1,2*r*r/b*(ssum-h),allp),
             (2,2,2,-2*r*r*(v+h),allp/si),(2,3,3,-2*r*r*(v+h),allp*si)]

    for row in data:
        vals = dict(zip(states,row))
        @lru_cache(None)
        def radial_jet(f):
            rf = radial(f)
            return [f.subs(vals),rf.subs(vals),radial(rf).subs(vals)]

        angular_residuals = []
        for mval in [sp.Rational(1,4),sp.Rational(2,3)]:
            # Store g, dg and d^2g as differential multi-indices.
            pairs = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
            g = {(p,i,j):sp.zeros(4) for p in range(3) for i,j in pairs}
            for p,i,j,fr,fa in terms:
                fa = sp.sympify(fa)
                for dr,dx in pairs:
                    val = radial_jet(fr)[dr]*sp.diff(fa,mu,dx).subs(mu,mval)
                    g[p,dr,dx][i,j] += val
                    if i!=j:
                        g[p,dr,dx][j,i] += val
            ig = [g[0,0,0].inv()]
            for p in (1,2):
                ig.append(-ig[0]*sum((g[q,0,0]*ig[p-q] for q in range(1,p+1)),sp.zeros(4)))
            def partial(p,i,j,*dirs):
                if any(q in (0,3) for q in dirs):
                    return sp.S.Zero
                return g[p,dirs.count(1),dirs.count(2)][i,j]
            @lru_cache(None)
            def dinv(p,axis):
                if axis in (0,3):
                    return sp.zeros(4)
                return -sum((ig[k]*g[j,int(axis==1),int(axis==2)]*ig[p-k-j]
                             for k in range(p+1) for j in range(p-k+1)),sp.zeros(4))
            @lru_cache(None)
            def low(p,l,i,j,extra=()):
                return (partial(p,l,i,j,*extra)+partial(p,l,j,i,*extra)
                        -partial(p,i,j,l,*extra))/2
            @lru_cache(None)
            def gamma(p,k,i,j):
                return sum(ig[q][k,l]*low(p-q,l,i,j)
                           for q in range(p+1) for l in range(4))
            @lru_cache(None)
            def dgamma(p,k,i,j,axis):
                return sum(dinv(q,axis)[k,l]*low(p-q,l,i,j) +
                           ig[q][k,l]*low(p-q,l,i,j,(axis,))
                           for q in range(p+1) for l in range(4))
            @lru_cache(None)
            def ricci(p,i,j):
                lin = sum(dgamma(p,k,i,j,k)-dgamma(p,k,i,k,j) for k in range(4))
                return lin+sum(gamma(q,k,k,l)*gamma(p-q,l,i,j)
                               -gamma(q,k,j,l)*gamma(p-q,l,i,k)
                               for k,l in product(range(4),repeat=2) for q in range(p+1))
            def mixed(p,i,j):
                return sum(ig[q][i,k]*ricci(p-q,k,j) for q in range(p+1) for k in range(4))
            # The pressure cancels in all diagonal differences. The omitted
            # spherical second-order perturbations only affect a monopole.
            assert mixed(1,3,0)==0
            assert mixed(2,1,2)==0
            assert mixed(2,2,2)-mixed(2,3,3)==0
            angular_residuals.append(mixed(2,1,1)-mixed(2,2,2))
        assert angular_residuals[0] == angular_residuals[1]
    print("direct 4D co-rotating Ricci test: all axial and degree-two isotropy residuals zero")


if __name__ == "__main__":
    check()
