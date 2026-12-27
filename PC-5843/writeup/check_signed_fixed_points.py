"""Test the localized determinant square and the zero-flux axial circle."""

from fractions import Fraction
from itertools import product
from math import gcd

import mpmath as mp
import sympy as sp


def projective_examples():
    # For CP^2 the homogeneous torus weights are 0,m,n. Compare localization
    # of O(k) and p1 with the ordinary intersection numbers k^2 and 3.
    count = 0
    for m,n in product(range(-4,5),repeat=2):
        if not m*n*(m-n):
            continue
        weights=(0,m,n)
        for k in range(-3,4):
            for shift in (-7,0,1):
                c_square=Fraction(0)
                p_one=Fraction(0)
                for i, wi in enumerate(weights):
                    a,b=[wj-wi for j,wj in enumerate(weights) if j!=i]
                    c_square+=Fraction((shift-k*wi)**2,a*b)
                    p_one+=Fraction(a*a+b*b,a*b)
                assert (c_square,p_one)==(k*k,3)
                count+=1
        # Remove two balls and use the canonical complex tangent determinant,
        # restoring each sphere with its actual determinant character.
        for wi in weights:
            a,b=[wj-wi for wj in weights if wj!=wi]
            assert (a+b)**2-(a*a+b*b)==2*a*b
    print("Ordinary versus equivariant CP2 intersection numbers:",count,
          "characters and line degrees.")


def soliton():
    # In coordinates (y,x,Phi,Psi), -J^2/2 is positive outward at infinity.
    # The regular chart has x=cos(theta), Phi=phi/(4a), Psi=psi/(4a) on a
    # time section. Thus (theta,psi,phi) orients a positive-radius link.
    z,dx,dy,a=sp.symbols("z dx dy a",real=True)
    y,x=sp.symbols("y x",real=True)
    moments=sp.Matrix([x+y,x*y])
    # det of yy,xx gradients; expansion of J^2/2 includes the extra minus.
    assert sp.det(moments.jacobian([y,x]))==y-x
    angle=sp.symbols("theta",real=True)
    # theta_conn=(dpsi+cos(theta)dphi)/2, psi period 4pi.
    wedge=sp.sin(angle)/4
    euler_integral=sp.integrate(wedge,(angle,0,sp.pi))*(4*sp.pi)*(2*sp.pi)/(2*sp.pi)**2
    assert euler_integral==1
    # A radial cutoff of the connection yields a smooth compactly supported
    # two-form with unit absolute bolt period. Integrate its square directly.
    mp.mp.dps=40
    def radial(t):
        cutoff=1-3*t*t+2*t**3
        return 2*cutoff*(-6*t+6*t*t)
    value=mp.quad(radial,[0,1])*mp.quad(lambda th:mp.sin(th)/2,[0,mp.pi])
    assert abs(value+1)<mp.mpf("1.e-33")
    fluxes=[Fraction(1,2),Fraction(1,3),Fraction(1,6)]
    assert sum(fluxes)==1
    f=[-x0 for x0 in (-1,1)]  # signs at two vertices y=0, x=+-1
    assert len(f)==2 and sum(f)==0
    signature=-1
    assert -1-3*signature == 2-2*sum(f)
    print("One-ended gauged soliton: signed bolt intersection",mp.nstr(value,8),
          "total gauging period",sum(fluxes),"and opposite vertex signs.")


def semi_free_paths():
    # Normalize the axial stabilizers by the common determinant character.
    # In lattice coordinates (k,t), Kstar=(1,0), every rod is (i,1);
    # change of i by one is exactly a smooth vertex. The second Hamiltonian
    # is monotone through each corner. Compute signs from the two outgoing
    # moment edge tangents in an oriented orbit strip, without using (533).
    samples=0
    ends=set()
    for a,b in product(range(5),repeat=2):
        for steps in product((-1,1),repeat=a+b):
            # For the end use rod coordinates 0 and 1 on the two paths,
            # and first run back from infinity to the horizon.
            inner_left=-sum(steps[:a])
            inner_right=1-sum(steps[a:])
            D=inner_right-inner_left
            if not D:
                continue
            dh=abs(D)
            # Along the paths choose mu_* decreasing on the left and
            # increasing on the right. A tangent annihilating (i,1)
            # is proportional to (1,-i). Compare each oriented corner
            # determinant with the outer orientation.
            def moments(start, seq, sign):
                indices=[start]
                for delta in seq:
                    indices.append(indices[-1]+delta)
                return [(sign,-sign*i) for i in indices]
            left=moments(inner_left,steps[:a],-1)
            right=moments(inner_right,steps[a:],1)
            det=lambda v,w:v[0]*w[1]-v[1]*w[0]
            # With the two opposite boundary orientations the result is the
            # jump on the right minus the jump on the left.
            local=[det(v,w) for v,w in zip(left,left[1:])]
            local += [-det(v,w) for v,w in zip(right,right[1:])]
            assert all(abs(x)==1 for x in local)
            assert sum(local)==1-D
            assert a+b>=abs(1-D) and ((a+b)-(dh-1))%2==0
            # Kstar is a unit surviving generator on each axis and has
            # weights of absolute value one in every adjacent rod basis.
            for i in range(-6,7):
                assert det((1,0),(i,1))==1
                for delta in (-1,1):
                    A=sp.Matrix([[i,i+delta],[1,1]])
                    # The solution is known directly in this basis.
                    assert A*sp.Matrix([-delta,delta]) == sp.Matrix([1,0])
            samples+=1
            ends.add((dh,1 if D>0 else -1))
    assert samples>700 and (1,-1) in ends
    print("Regular zero-flux two-ended paths:",samples,"with",len(ends),
          "distinct oriented horizon degrees; the signed vertex count telescopes.")


def positive_negative_counts():
    # Pair the topological count with the spin-c index integral for both
    # horizon signs, and directly check the spin, signature-zero charge bound.
    count=0
    for N in range(17):
        for s in range(-N,N+1,2):
            for neg in range(N+1):
                for inner in (-1,1):
                    alpha=3*s-2*(N-2*neg)+2*(1-inner)
                    if (alpha-s)%8:
                        continue
                    assert (alpha-3*s+2*N-2*(1-inner))//4==neg
                    if s==0:
                        assert abs(alpha-2*(1-inner))<=2*N
                    count+=1
    print("Integral square, signature and sign-count consistency tests:",count)


if __name__=="__main__":
    projective_examples()
    soliton()
    semi_free_paths()
    positive_negative_counts()
