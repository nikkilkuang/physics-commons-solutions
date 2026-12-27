"""Charge comparison on finite covers and the homogeneous STU indicial matrix."""
from itertools import combinations

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_hopf_stu import coupled_determinant, polynomial_matrix
from check_page_area import direct_quadrature


def pair_sum(values):
    return sum(a*b for a, b in combinations(values, 2))


def charge_identity():
    B, E, D, s, m, ell = sp.symbols("B E D s m ell")
    k, b = B-1, B+3
    f = -(k+b*m)*s**2 + 4*E*m*s + k-b*m
    g = D*((1+m)*s**2 + (1-m)) - 2*ell*s
    y = m**2
    angular = ((b*b*y-k*k)*ell**2 - 16*E*D*y*ell
               + D**2*(b*y-k)**2 + 4*(E*D)**2*y*(1-y))
    assert sp.expand(sp.resultant(f,g,s)-4*angular) == 0

    S, P, I, d = sp.symbols("S P I d")
    e2 = S**2 + P
    k, b = 2+2*d*S, 6+2*d*S
    H = 3+4*d*S+d*d*e2
    Z = 1+2*d*S + d*d*e2 + d**3*I
    Z1 = 1+2*S+e2+I
    num, den = (d-1)*k*k, (d-1)*b*b+8*H
    residual = (Z*(b*num-k*den)**2 + 4*H**2*num*(den-num)
                - (b*b*num-k*k*den)*den*((d-1)**2 - d*d*Z1))
    U = (e2*(e2+2*S)*d**4 + 4*((S+1)*P+S*S*(S+3))*d**3
         + (4*e2+26*S)*d**2 + 24*d - 9)
    V = ((e2*(2*P+S*S)+4*S*e2+2*S*S)*d**4
         + (10*P*S+12*P+6*S**3+26*S*S+12*S)*d**3
         + (3*P+8*S*S+48*S+18)*d*d + (18-6*S)*d - 9)
    R = 4*(P*U+I*V)
    assert sp.expand(residual-8*d*d*(d-1)*k*k*R) == 0
    assert sp.expand(b*b*num-k*k*den+8*H*k*k) == 0
    t = sp.Symbol("t")
    for polynomial in (U-e2**2*d**4, V):
        positive = sp.Poly(polynomial.subs(d,1+t), t,S,P)
        assert all(c>0 for c in positive.coeffs())
    print("The unreduced angular resultant, the cleared charge residual and both "
          "positive coefficient certificates agree exactly.")


def indicial_tests():
    """Independent rational operator at conjugate data and its complex symmetrization."""
    worst = mp.mpf(0)
    import numpy as np
    for vlist in [(sp.Rational(6,5),sp.Rational(5,3),sp.Rational(11,7)),
                  (sp.Rational(101),sp.Rational(6,5),sp.Rational(7,4)),
                  (sp.Rational(10),)*3, (sp.Rational(3,2),)*3]:
        a = -1/(2+sum(vlist))
        g = [-a*x for x in vlist]
        S = sum(g)
        c = [(gi-S/3)/2 for gi in g]
        assert a<0 and 0<S<1
        for j,n in ((0,2),(1,1),(2,1),(8,1),(2,3),(7,2),(11,5)):
            L = a*j*(j+1)
            v = L-n*n
            original = coupled_determinant(v,L,0,S,c)
            integer_form = sp.Matrix(polynomial_matrix(g,L,0,S))
            assert sp.factor((v*sp.eye(8)-integer_form).det()-original)==0
            assert original!=0
            if j==0:
                continue
            rates=np.array([float(gi) for gi in g])
            b=np.sqrt(rates)
            B=np.zeros((3,3))
            for i in range(3):
                for h in range(3):
                    if i!=h:
                        B[i,h]=b[3-i-h]
            A=np.zeros((8,8), dtype=complex)
            A[0,0]=-1
            A[1:4,1:4]=np.diag(2*rates-float(S))-np.outer(b,b)
            A[4:7,4:7]=-np.outer(b,b)
            A[7,7]=float(2*a)
            A[0,1:4]=1j*np.sqrt(-float(L))*b
            A[1:4,4:7]=1j*np.sqrt(-float(L))*B
            A[4:7,7]=1j*np.sqrt(-float(L-2*a))*b
            A+=np.triu(A,1).T-np.tril(A,-1)
            matrix=float(v)*np.eye(8)-A
            measured=np.linalg.det(matrix)
            worst=max(worst,abs(measured-float(original))/(1+abs(float(original))))
            reduced=matrix[1:,1:]-np.outer(matrix[1:,0],matrix[0,1:])/matrix[0,0]
            assert np.linalg.eigvalsh((reduced+reduced.conj().T)/2).max()<0
            if n==1:
                expected=np.diag(float(v+S)-2*rates)
                assert np.linalg.norm(reduced[:3,:3]-expected)<1e-12
    print("Twenty-eight exact determinants cover the monopole, dipole and higher "
          "degrees. Complex-matrix determinant cross-check:",mp.nstr(worst,7))


def surface_integrals():
    largest=mp.mpf(0)
    for charges, root, spin, area2 in [
        ((1,1,1),3,lambda t:3*t-4,lambda t:11-6*t),
        ((1,2,3),30,lambda t:2*t-7,lambda t:25-4*t),
        ((-1,4,5),2,lambda t:10*t-9,lambda t:29-20*t)]:
        q=list(map(mp.mpf,charges))
        D=mp.sqrt(mp.fprod(1+x+y for x,y in combinations(q,2)))
        U=[D/(1+sum(q)-x) for x in q]
        a=1/(sum(U)-2)
        k=[3*a*x-1-2*a for x in U]
        assert min(U)>1 and area2(mp.sqrt(root))>0
        vol, flux, _, _=direct_quadrature(a,a,k,32)
        currents=intrinsic_angular_charges(a,a,k,36)
        largest=max(largest,abs(vol**2-area2(mp.sqrt(root))),
                    *(abs(flux[i]-q[i]) for i in range(3)),
                    *(abs(-sum(currents[:,i])-spin(mp.sqrt(root))) for i in range(2)))
    assert largest<mp.mpf("1e-55")
    print("Three five-dimensional electric, angular and area integrations:",
          mp.nstr(largest,9))


if __name__ == "__main__":
    mp.mp.dps=70
    charge_identity()
    indicial_tests()
    surface_integrals()
