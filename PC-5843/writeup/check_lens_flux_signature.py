"""Lens determinant character, relative charge shift and spin filling bounds."""

from fractions import Fraction
from itertools import product
from math import gcd
import cmath

import numpy as np
import sympy as sp


def hj(order, weight):
    diag = []
    a, b = order, weight
    while b:
        coeff = (a+b-1)//b
        diag.append(coeff)
        a, b = b, coeff*b-a
    return diag


def solve_chain(diag, rhs):
    # Direct rational elimination of the plumbing matrix with -1 off-diagonals.
    pivots = list(map(Fraction,diag))
    vals = list(map(Fraction,rhs))
    for i in range(1,len(vals)):
        pivots[i] -= 1/pivots[i-1]
        vals[i] += vals[i-1]/pivots[i-1]
    vals[-1] /= pivots[-1]
    for i in range(len(vals)-2, -1, -1):
        vals[i] = (vals[i]+vals[i+1])/pivots[i]
    return vals


def lens_pairs():
    count = 0
    for d in range(2,81):
        for q in range(1,d):
            if gcd(d,q) != 1:
                continue
            b = hj(d,q)
            r = len(b)
            c = [2-n for n in b]
            u = solve_chain(b,c)
            norm = sum(x*y for x,y in zip(c,u))
            generator = (1+q)*pow(q,-1,d)%d
            # Character holonomy paired against the oriented first core. The
            # rational Hopf linking of the two different cores is 1/d.
            assert (q*generator-1-q)%d == 0
            assert (norm-Fraction(q*generator*generator,d)).denominator == 1
            assert (d*norm-(q+pow(q,-1,d)+2))%d == 0
            unit = solve_chain(b, [1]+[0]*(r-1))
            assert unit[0]==Fraction(q,d) and unit[-1]==Fraction(1,d)
            unit2 = solve_chain(b, [0]*(r-1)+[1])
            assert unit2[-1]==Fraction(pow(q,-1,d),d)
            # Change the filling spin-c structure by a relative integral
            # line and verify its square directly, including even-order boundaries.
            z = [(i*11+q-d)%5-2 for i in range(r)]
            kz = [b[i]*z[i]-(z[i-1] if i else 0)-(z[i+1] if i+1<r else 0)
                  for i in range(r)]
            cp = [ci+2*k for ci,k in zip(c,kz)]
            twisted = sum(a*x for a,x in zip(cp,solve_chain(b,cp)))
            assert (twisted-norm)%8==0
            count += 1
    print("Exact chain inverse, independent linking, and mod-eight relative twists:",count,"lens markings.")
    K=sp.Matrix([[3,-1],[-1,2]])
    c=sp.Matrix([-1,0])
    norm=(c.T*K.inv()*c)[0]
    assert norm==sp.Rational(2,5) and 5*(2-norm)==8
    assert solve_chain([4],[-2])==[Fraction(-1,2)]
    print("L(5,2): Chern square on the positive matrix",norm,
          "physical defect",2-norm,"and covered residue",5*(2-norm),"mod 40.")
    print("L(4,1): determinant has order two while the self-linking is zero modulo one.")


def contact_character():
    rng = np.random.default_rng(2729)
    largest = 0.0
    for _ in range(50):
        g,_ = np.linalg.qr(rng.standard_normal((2,2))+1j*rng.standard_normal((2,2)))
        z = rng.standard_normal(2)+1j*rng.standard_normal(2)
        z /= np.linalg.norm(z)
        w = np.array([-np.conj(z[1]),np.conj(z[0])])
        gz,gw=g@z,g@w
        val=gz[0]*gw[1]-gz[1]*gw[0]
        largest=max(largest,abs(val-np.linalg.det(g)))
    assert largest<2e-15
    # Finite SU(2) and non-SU(2) actions with the same lens order.
    for d in (5,8,11,29):
        for q in range(1,d):
            if gcd(d,q)>1:
                continue
            z=cmath.exp(2j*cmath.pi/d)
            order=d//gcd(d,q+1)
            assert abs(((z*z**q)**order)-1)<1.e-12
            assert (order==1)==(q==d-1)
    print("Complex tangency determinant on 50 independently sampled unitaries; maximum error",
          format(largest,'.6g'))


def spin_geography():
    # Ue's inequalities with the boundary in link orientation; Y=-W_C.
    def bounding(r,p,m):
        yp,ym=m,p
        delta=-r
        return ((yp-ym-delta)%16==0 and
                (yp-ym==delta or (yp-9*ym<=delta-8 and 9*yp-ym>=delta+8)))
    examples=((6,6),(7,7),(8,8),(256,32))
    for r,minimum in examples:
        feasible=[(p+m,p-m) for p,m in product(range(r+1),repeat=2) if bounding(r,p,m)]
        assert min(n for n,s in feasible)==minimum
        for n,s in feasible:
            assert s==r or 4*n>=8+abs(5*s-r)
            assert r<=n or r<=9*n-8
        tight=sorted({s for n,s in feasible if n==minimum})
        print("Canonical spin ADE rank",r,"minimum permitted b2",minimum,"signatures there",tight)
    assert all(not bounding(8,p,m) for p,m in product(range(14),repeat=2)
               if p+m<14 and p-m!=8)


if __name__ == "__main__":
    lens_pairs()
    contact_character()
    spin_geography()
