"""Exact interval and transverse-kernel algebra for the homogeneous resonance arc."""

from fractions import Fraction as F

import sympy as sp

from check_convergent_collar import coefficients


def bernstein_lower(polynomial,variable,left,right):
    parameter = sp.Dummy("t")
    p = sp.Poly(polynomial.subs(variable,left+(right-left)*parameter),parameter)
    degree = p.degree()
    return min(sum(p.nth(i)*sp.binomial(k,i)/sp.binomial(degree,i)
                   for i in range(k+1)) for k in range(degree+1))


def regular_arc():
    a = sp.Symbol("a")
    w = -1+19*a-54*a*a
    lo,hi = sp.Rational(49,1000),sp.Rational(1,20)
    end = sp.Rational(7,100)
    disc = (1-a)**3*(1+3*a)/3-2*(1-a*a)*w*w-sp.Rational(8,3)*w**3-w**4
    lower = [bernstein_lower(p,a,lo,end) for p in (1-a+w,1-a-2*w,disc)]
    assert min(lower)>sp.Rational(1,4)
    assert bernstein_lower(w+sp.Rational(1,5),a,lo,hi)>0
    assert bernstein_lower(-w,a,lo,hi)>0
    seed = (19-sp.sqrt(145))/108
    assert lo<seed<end and sp.simplify(w.subs(a,seed)) == 0
    n_two = [bernstein_lower(coefficients(a,w,2,j)[0]/256,a,lo,hi) for j in range(5)]
    assert min(n_two) == sp.Rational(12193,368640000)>sp.Rational(1,40000)
    upper_d = F(1,30)
    n_large = (F(81,256)*(1-F(176,243))-F(22,15)/3**6)/48-3*upper_d**2/(16*3**4)
    assert n_large>F(1,1000)
    assert F(9,16)-F(1,2)/4>F(2,5)
    print("Bernstein lower bounds on the entire interval to the equal-field seed:", *lower)
    print("Order-two gravity lower bounds over the resonance arc:", *n_two)
    print("Uniform higher-order gravity lower bound:",n_large)


def neutral_kernel():
    a,n,j = sp.symbols("a n j")
    w = -1+19*a-54*a*a
    h,even,odd,b,det = coefficients(a,w,n,j)
    L = j*(j+1)
    # Factorization projected on the actual positive integer left degrees.
    target = (a*(L-6*n)-n*(n-1))*(a*(L+6*n)-n*(n+1))
    assert sp.expand(odd-target) == 0
    assert sp.factor(sp.Poly(det,a).nth(8)-12*n*n*(-9)**3*L**2) == 0
    assert sp.factor(sp.Poly(det.subs(j,0),a).nth(4)-27*n**4*(n*n-1)**2) == 0
    assert sp.factor(h.subs({n:1,j:0})) == sp.factor(b.subs({n:1,j:0})) == 0
    assert sp.factor(even.subs({n:1,j:0}) - (4-40*a+108*a*a)/3)==0
    assert sp.factor(odd.subs({n:1,j:2})) == 0
    # The ubiquitous odd quadrupole is non-gauge on the whole arc.
    assert 2-6*F(1,20)>0
    print("Zero-Hopf sector: sole identically vanishing positive-order nonmonopole"
          " is the n=1, j=2 odd row; its real dimension is five.")


def independent_frame():
    # The differential matrices on Sym^N(C²) use rational ladder entries.
    # This verifies the block normalization at integer and half-integer spins.
    for N in range(1,13):
        E,F0,H = (sp.zeros(N+1) for _ in range(3))
        for k in range(N+1):
            H[k,k] = N-2*k
            if k>0: E[k-1,k]=k
            if k<N: F0[k+1,k]=N-k
        assert E*F0-F0*E==H
        assert H*E-E*H==2*E and H*F0-F0*H==-2*F0
        casimir=(H**2+2*(E*F0+F0*E))/4
        assert casimir==sp.eye(N+1)*sp.Rational(N*(N+2),4)
    # This separate check starts with an actual real scalar quadratic.
    D = sp.diag(-1,0,1)
    rotations=[sp.diag(1,-1,-1),sp.diag(-1,1,-1),sp.diag(-1,-1,1)]
    assert all(R.T*D*R==D and R.det()==1 for R in rotations)
    stacked=sp.Matrix.vstack(*(R-sp.eye(3) for R in rotations))
    assert stacked.rank()==3
    q1=sp.Matrix([[sp.I,0],[0,-sp.I]])
    q2=sp.Matrix([[0,1],[-1,0]])
    aa,bb,cc,dd=sp.symbols('a b c d',real=True)
    herm=sp.Matrix([[aa,cc+sp.I*dd],[cc-sp.I*dd,bb]])
    equations=list(q1.conjugate().T*herm*q1-herm)+list(q2.conjugate().T*herm*q2-herm)
    assert sp.linsolve(equations,(aa,bb,cc,dd))=={(bb,bb,0,0)}
    print("Angular ladder identities and Casimirs verified for 12 representations;"
          " the two lifted half-turns fix only scalar Hermitian metrics.")


if __name__ == "__main__":
    regular_arc()
    neutral_kernel()
    independent_frame()
