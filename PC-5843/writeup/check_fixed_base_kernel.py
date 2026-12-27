"""Checks of the additional charge-parallel row in the fixed-base linearization."""
import sympy as sp


def commuting_row():
    x,D,q,L=sp.symbols('x D q L',positive=True)
    S=1+D*x;U=x*S; E=lambda h:x*h.diff(x)
    P=lambda h:-E(S*E(h))+q*q*h/S
    p=sp.Function('p')(x)
    V=lambda h:(U*h.diff(x)).diff(x)-q*q*h/U
    H=lambda h:(U*h.diff(x)-L*h)/x
    Hstar=lambda h:(-E(x*S*h)-x*L*h)/x**2
    lap=lambda h:V(h)+H(h)
    v,h=V(p),H(p)
    # First part is the Hessian of 1/x paired with the divergence-free cofactor.
    geom=(-3*h/x**2+3*S*v/x**2+3*Hstar((v+h)/x)-lap(v/x))
    pencil=P(P(p))+(1-2*L)*P(p)-3*(L*L-q*q)*p
    assert sp.cancel(x**3*geom+pencil)==0
    mu=sp.symbols('mu')
    scalar=mu**2+(1-2*L)*mu-3*(L*L-q*q)
    assert sp.factor(sp.discriminant(scalar,mu)-(1-2*L)**2-12*(L**2-q**2))==0
    # Direct noncommuting angular example in coordinate components of a charged (1,1) Hessian.
    y=sp.symbols('y',real=True); a,b=sp.Rational(5,17),sp.Rational(8,17)
    G=(1-y*y)*(a+b+(a-b)*y)/2;qq=(2*a-b)/2;pp=(-b-2*a)/2
    angular=lambda h:-(G*h.diff(y)).diff(y)+(pp-y*qq)**2/G*h
    rad=lambda h:-E(S*E(h))+qq**2/S*h
    trial=x**3*(1+y)+x*y*y
    vr=-rad(trial)/x; hr=(S*E(trial)-angular(trial))/x
    adj=(-E(S*(vr+hr))-angular(vr+hr))/x**2
    lap2=lambda z:(-rad(z)+S*E(z)-angular(z))/x
    geometric=(-3*hr/x**2+3*S*vr/x**2+3*adj-lap2(vr/x))
    test=rad(rad(trial))+rad(trial)-2*angular(rad(trial))-3*angular(angular(trial))+3*qq**2*trial
    for point in [{x:sp.Rational(3,4),y:sp.Rational(1,7),D:4},
                  {x:sp.Rational(2,5),y:-sp.Rational(1,4),D:4}]:
        assert sp.factor((x**3*geometric+test).subs(point))==0
    print('The linearized double divergence is exactly the commuting charge-parallel '
          'pencil. Two nonconstant charged angular evaluations also agree.')


def small_charge_radial():
    import mpmath as mp
    mp.mp.dps=60
    # Independently solve the separated P equation from the inner end. The ingoing
    # oscillatory solution cannot have zero limiting outer coefficient.
    for q,mu in [(mp.mpf(0),mp.mpf(1)),(mp.mpf(1)/2,mp.mpf(3)/4),
                 (mp.mpf(1)/4,mp.mpf(2))]:
        alpha=mp.sqrt(mp.mpc(q*q-mu)); a=alpha+q;b=alpha-q;c=1+2*alpha
        outer=mp.gamma(c)/(mp.gamma(c-a)*mp.gamma(c-b))
        # Gauss continuation from the convergent power series near z=0.
        z=mp.mpf(1)-mp.mpf('1e-16')
        numeric=z**alpha*mp.hyp2f1(a,b,c,z)
        assert abs(numeric-outer)<mp.mpf('1e-13') and abs(outer)>mp.mpf('.1')
    # A genuinely decaying radial eigenfunction outside the small-charge range
    # checks why the Hardy estimate in the proof is restricted in q.
    x=sp.symbols('x',positive=True);t=x/(1+x);q=sp.Rational(3,2);mu=2*q-1
    mode=t**(q-1)*(1-t);E=lambda h:x*h.diff(x)
    assert sp.factor(-E((1+x)*E(mode))+q*q*mode/(1+x)-mu*mode)==0
    print('Three hypergeometric ingoing waves have nonzero boundary trace. '
          'At q=3/2 a real decaying eigenfunction of P has eigenvalue 2.')


def cone_and_projection():
    u,v=sp.symbols('u v',positive=True); z=sp.Matrix([u,v,-u-v]); a=z[0];b=z[1];c=z[2]
    perp=sp.Matrix([b-c,c-a,a-b]); assert sp.expand(perp.dot(z))==0 and sp.expand(sum(perp))==0
    ev=(perp.T*sp.diag(*z)*perp)[0]/perp.dot(perp)
    assert sp.factor(ev+3*sp.prod(z)/z.dot(z))==0
    assert sp.factor((u+v)/2-ev-(u+v)*(u-v)**2/z.dot(z))==0
    print('On the direction perpendicular to the charge and the singlet, the '
          'projected eigenvalue obeys the sharp half-negative-charge bound.')


if __name__=='__main__':
    commuting_row()
    small_charge_radial()
    cone_and_projection()
