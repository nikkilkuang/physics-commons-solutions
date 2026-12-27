"""Coercivity of the physical equal-momentum resonance at arbitrary STU spins."""
import numpy as np
import sympy as sp
from scipy.integrate import quad
from check_toric_separation import (RING,one,zero,n,h,G,G1,G2,G3,k,q,invG,angular,
                                     angular_L,minimal_variation,cone_coefficients)


def coefficients(f, var):
    index=RING.index(var)
    groups={}
    for powers,c in f.items():
        j=powers[index]
        powers=powers[:index]+(0,)+powers[index+1:]
        groups.setdefault(j,{})[powers]=c
    return {j:RING.from_dict(entries) for j,entries in groups.items()}


def squares(F):
    """Conjugate by W'/W=k/G, then recover all integration-by-parts squares."""
    raw=coefficients(F,h)
    order=max(raw)
    shifted=zero
    jet=one
    for j in range(order+1):
        shifted+=raw.get(j,zero)*jet
        jet=angular(jet,h)+k*invG*jet
    result={}
    for j in range(order//2,-1,-1):
        A=(-1)**j*coefficients(shifted,h).get(2*j,zero)
        result[j]=A
        term=A*h**j
        for _ in range(j):
            term=-angular(term,h)-2*k*invG*term
        shifted-=term
    assert not shifted
    return result


def exact():
    # n here denotes the nonnegative distance P-(2q-1) from the first radial state.
    z=n
    P=z+2*q-1
    F=sum(co*(q*q-P)**(i//2) for i,co in cone_coefficients(minimal_variation()).items())
    A=squares(F)
    target=[
        z*P*(4*G1*G3-4*G2*z-18*G2*q+2*G3*k+3*z*z+30*z*q+z+72*q*q)/3,
        4*P*(4*G1*G3+G2*G2-5*G2*z-23*G2*q+2*G2+2*G3*k
             +3*z*z+30*z*q-z+72*q*q-10*q)/3,
        2*(12*G1*G3+9*G2*G2-20*G2*z-94*G2*q+20*G2+6*G3*k
           +9*z*z+90*z*q-13*z+216*q*q-80*q+4)/3,
        4*(-2*G2+z+6*q-1),one]
    assert all(A[i]==G**i*target[i] for i in range(5))
    assert squares(angular_L(angular_L(one))-q*q)=={2:G**2,1:G*(4*q-G2),0:zero}
    # Every coefficient of these lower bounds must be nonnegative after q=2+w.
    # The magnetic stress reduction has size <4; use the closed endpoint 4.
    w,Z=sp.symbols('w Z')
    Q=w+2
    vals=[3*Z**2+(30*Q-7)*Z+72*Q**2-41*Q-12,
          4*(Z+2*Q-1)*(3*Z**2+(30*Q-11)*Z+72*Q**2-61*Q-16)-12*(4*Q+2),
          2*(9*Z**2+(90*Q-53)*Z+216*Q**2-283*Q-72)-12]
    mins=[]
    for poly in vals:
        terms=sp.Poly(poly,w,Z)
        assert min(terms.coeffs())>0
        mins.append(terms.eval({w:0,Z:0}))
    assert mins==[194,1680,440]
    print('All five angular squares, the rank-one stress correction, and the all-parameter positivity polynomials agree identically.')
    print('Three bracket lower bounds at q=2,Z=0:',mins)
    return F,A


def integral_test(F,A):
    # A physical zero-drift character in the minimal model. Build W by
    # partial fractions, independently of the angular-square calculation.
    eta=sp.symbols('eta')
    a,b=sp.Rational(5,17),sp.Rational(8,17)
    Gj=(1-eta**2)*((a+b)/2+(a-b)*eta/2)
    freq,lo=sp.Integer(2),-sp.Rational(26,17)
    kap=lo-eta*freq
    parts=sp.apart(kap/Gj,eta)
    # W^2 normalization is irrelevant. Multiplying by the real angular polynomial
    # provides a threshold test with nonzero derivatives in all four rows.
    W=(1-eta)**6*(1+eta)**sp.Rational(1,2)*(13-3*eta)**(-sp.Rational(13,2))
    assert sp.simplify(W.diff(eta)/W-parts)==0
    W=W/W.subs(eta,0)
    trial=1-eta+eta**2+3*eta**4
    w2=W**2
    substitutions={G.as_expr():Gj,G1.as_expr():Gj.diff(eta),G2.as_expr():Gj.diff(eta,2),
                   G3.as_expr():Gj.diff(eta,3),q.as_expr():freq,k.as_expr():kap,n.as_expr():0}
    # The exact original cone equation, acting on W*trial. Evaluate derivatives
    # recursively through the logarithmic derivative of W to avoid endpoint powers.
    assembled=coefficients(F,h)
    yj=trial
    response=sp.Integer(0)
    for j in range(9):
        response+=assembled.get(j,zero).as_expr().subs(substitutions)*yj
        yj=sp.cancel(yj.diff(eta)+(kap/Gj)*yj)
    direct=sp.lambdify(eta,sp.factor(w2*trial*response),'numpy')
    squares_terms=sum(A[j].as_expr().subs(substitutions)*trial.diff(eta,j)**2 for j in range(5))
    rhs=sp.lambdify(eta,sp.factor(w2*squares_terms),'numpy')
    I,err=quad(direct,-1,1,epsabs=1e-7,epsrel=1e-12)
    roots,weights=np.polynomial.legendre.leggauss(160)
    J=weights@rhs(roots)
    assert J>1 and abs(I/J-1)<1e-12
    print(f'Original charged angular operator and square form, adaptive and 160-node integration: relative discrepancy {abs(I/J-1):.3g}.')


def negative_axis(A):
    # Here W diverges instead of vanishing at the first axis, and the relative
    # function has the first-order zero required for a smooth physical scalar.
    y=sp.symbols('y')
    a,b=sp.Rational(10,17),sp.Rational(9,17)
    m1,m2=-1,20
    freq=(a*m1+b*m2)/2
    ell=(b*m2-a*m1)/2
    H=a-b
    P=(1-a)*(1-b)+H**2
    delta1=(a+b+H*y)/2
    gap=1-(a+b)/2
    disc=4*gap**3/3-P**2-9*H**2*(a+b)/2
    assert freq==5 and freq*P==3*H*ell and disc>0 and 1-2*a+b>0
    W2=(1-y)**m1*(1+y)**m2/delta1**(m1+m2)
    G0=(1-y*y)*delta1
    assert sp.cancel(W2.diff(y)*G0-2*(ell-y*freq)*W2)==0
    f=(1-y)*(1+y+y**4)
    sub={G.as_expr():G0,G1.as_expr():G0.diff(y),G2.as_expr():G0.diff(y,2),
         G3.as_expr():G0.diff(y,3),q.as_expr():freq,k.as_expr():ell-y*freq,
         n.as_expr():2*freq-3}
    for j in range(1,5):
        term=sp.cancel(W2*A[j].as_expr().subs(sub)*f.diff(y,j))
        for d in range(j):
            bd=sp.cancel(term*f.diff(y,j-1-d))
            assert bd.subs(y,1)==0 and bd.subs(y,-1)==0
            term=sp.cancel(term.diff(y))
    print('At the physical mixed-sign character (-1,20), q=5 and radial bound-state index 2, every angular boundary term is exactly zero at both axes.')


if __name__=='__main__':
    F,A=exact()
    integral_test(F,A)
    negative_axis(A)
