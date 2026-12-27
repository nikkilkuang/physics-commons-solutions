"""Intrinsic horizon variations in the full two-end linear problem."""
import mpmath as mp
import sympy as sp
from check_toric_separation import (RING,one,zero,n,q,k,h,G,angular,
                                     minimal_variation,cone_coefficients)


def neutral_angular():
    raw=cone_coefficients(minimal_variation())[0]
    def neutral(f):
        ids=[RING.index(i) for i in (q,k)]
        return RING.from_dict({e:c for e,c in f.items() if not any(e[i] for i in ids)})
    def fourth(f):
        return angular(angular(G*G*angular(angular(f,h),h),h),h)
    assert neutral(raw-fourth(fourth(one)))==zero
    print('The zero-order, zero-character gravitational cone operator equals the square of d_eta^2 G^2 d_eta^2 for arbitrary angular cubic jets.')


def moment_checks():
    x,y=sp.symbols('x y',positive=True)
    a,b,aa,bb=sp.symbols('a b aa bb',positive=True)
    A=(a+b)/2; B=(a-b)/2
    g=(1-y*y)*(A+B*y)
    # The cone holomorphic logarithms in (280), at fixed *primitive* moments.
    # |Z_1|^2 is proportional to x^a (1-y)/(A+B*y), and |Z_2|^2 has 1+y.
    # Check the factors in the primitive moment connection and in Legendre variation.
    mu1=x*(1-y)/a
    mu2=x*(1+y)/b
    jac=sp.Matrix([mu1,mu2]).jacobian([x,y])
    Z=sp.Matrix([(a*sp.log(x)+sp.log((1-y)/(A+B*y)))/2,
                 (b*sp.log(x)+sp.log((1+y)/(A+B*y)))/2])
    h=(Z.jacobian([x,y])*jac.inv()).applyfunc(sp.factor)
    assert h==h.T
    assert (h*sp.Matrix([mu1,mu2])-sp.Matrix([a,b])/2).applyfunc(sp.factor)==sp.zeros(2,1)
    assert sp.factor(jac.det()-2*x/(a*b))==0
    affine=sp.expand((aa*mu1+bb*mu2)/(2*x))
    coords=sp.Matrix([affine.subs(y,0),affine.diff(y)]).jacobian([aa,bb])
    assert sp.factor(coords.det()-1/(2*a*b))==0
    # Shift the x and eta moments by the single fixed-complex potential p:
    # d g(moment) = -p in the Legendre-dual potential. Verify on a mixed p.
    S=1+4*x; Q=x*S
    potential=x**2*(1-y*y)**2+x*(1+y**3)
    HH=x*sp.Matrix([[S,y*S],[y*S,y*y*S+g]])
    def dmu(f,i):
        return f.diff(x)-y*f.diff(y)/x if i==0 else f.diff(y)/x
    Hess=sp.Matrix(2,2,lambda i,j:dmu(dmu(potential,i),j))
    dHH=HH*Hess*HH
    v=sp.Matrix([1,y]);z=sp.Matrix([0,1])
    E=lambda f:x*f.diff(x)
    expected=(S**2*(v*v.T)*E(E(potential)-potential)
              +S*g*(v*z.T+z*v.T)*(E(potential.diff(y))-potential.diff(y))
              +g**2*(z*z.T)*potential.diff(y,2))
    assert (dHH-expected).applyfunc(sp.factor)==sp.zeros(2)
    # For a linear moment v*x, its real holomorphic gradient changes the centered
    # potential log(x/S) by v on the entire model.
    for val in [x,x*y]:
        shift=HH*sp.Matrix([dmu(val,i) for i in range(2)])
        assert sp.factor(shift[0]*sp.diff(sp.log(x/S),x)-val/x)==0
    print('The primitive moment Hessian recovers (a,b)/2 and the two log-coefficient spin variations have determinant 1/(2ab). Mixed symplectic Hessian and real holomorphic gauge identities pass.')


def full_model_parameter_test():
    # Primitive moment coordinates and their Legendre potential throughout the base.
    mu, mv, a, b, D = sp.symbols('mu mv a b D', positive=True)
    x = (a*mu+b*mv)/2
    S = 1+D*x
    tau = D*x/S
    entropy = (mu*sp.log(mu/(mu+mv))+mv*sp.log(mv/(mu+mv)))/2
    g = entropy+x*sp.log(D*x)-S*sp.log(S)/D
    u = [(sp.log(m/(mu+mv))+c*sp.log(tau))/2 for m,c in ((mu,a),(mv,b))]
    for moment, ui in zip((mu,mv),u):
        assert sp.simplify(sp.expand_log(g.diff(moment)-ui,force=True))==0
    assert sp.simplify(sp.expand_log(mu*u[0]+mv*u[1]-g-sp.log(S)/D,force=True))==0
    for spin,moment in ((a,mu),(b,mv)):
        assert sp.simplify(sp.expand_log(g.diff(spin)-moment*sp.log(tau)/2,force=True))==0

    # Independent finite differences in the ball: solve the implicit radius anew
    # at each spin, keeping |Z_i|^2 and the primitive angles physically fixed.
    mp.mp.dps=66
    R=mp.mpf
    a0,b0=R('0.3'),R('0.2')
    da,db=R('0.17'),R('-0.23')
    c=[R('0.01'),-R(1)/300,-R(1)/150]
    dc=[R('0.07'),R('-0.11'),R('0.04')]
    error=R(0)
    for t0,d1 in [(R('0.014'),R('0.13')),(R('0.42'),R('0.61')),(R('0.985'),R('0.24'))]:
        r1,r2=d1*t0**a0,(1-d1)*t0**b0
        x0=t0/(4*(1-t0))
        v=-((d1*da+(1-d1)*db)/(d1*a0+(1-d1)*b0))*mp.log(t0)
        analytic=[x0*v]+[ci*v+di*mp.log(t0) for ci,di in zip(c,dc)]
        def potentials(eps):
            ac,bc=a0+eps*da,b0+eps*db
            lo,hi=R(0),R(1)
            for _ in range(212):
                mid=(lo+hi)/2
                if r1*mid**(-ac)+r2*mid**(-bc)>1:
                    lo=mid
                else:
                    hi=mid
            t=(lo+hi)/2
            return [-mp.log(1-t)/4]+[(ci+eps*di)*mp.log(t) for ci,di in zip(c,dc)]
        step=R('1e-14')
        forward,back=potentials(step),potentials(-step)
        error=max(error,max(abs((f-bk)/(2*step)-pred)/(1+abs(pred))
                            for f,bk,pred in zip(forward,back,analytic)))
    assert error<R('1e-24')
    print('The full Legendre potential and all four parameter variations agree identically; independent finite differences at three fixed ball radii have maximum scaled error',mp.nstr(error,4))


def thresholds():
    r=sp.symbols('r')
    for q in (1,2,4,7):
        poly=sum(sp.rf(q,j)*sp.rf(-q,j)*r**j/sp.factorial(j)**2 for j in range(q+1))
        assert poly.subs(r,0)==1 and poly.subs(r,1)==0
        assert sp.expand(r*(1-r)*(r*poly.diff(r)).diff(r)+q*q*r*poly)==0
        assert poly.diff(r).subs(r,1)==(-1)**q*q
    mp.mp.dps=50
    for q,beta in [(mp.mpf('1.3'),mp.mpf('0.4')),(mp.mpf('1.75'),mp.mpf(0))]:
        s=1j*beta
        A=mp.gamma(1+2*s)/(mp.gamma(1+s+q)*mp.gamma(1+s-q))
        z=1-mp.mpf('1e-22')
        v=z**s*mp.hyp2f1(s+q,s-q,1+2*s,z)
        assert abs(A)>mp.mpf('0.1') and abs(A-v)<mp.mpf('1e-18')
    print('Four integer threshold solutions vanish simply at the outer sphere. Both off-threshold one-sided horizon solutions have independently checked nonzero outer values.')


def unit_momentum_bounds():
    # At q=1, p=1 and z=0. Use G\'\' < 1 for the terms linear in G\'\'.
    a2=sp.Rational(2,3)*(140-36-74-15)-4
    a1=sp.Rational(4,3)*(62-12-21-5)-4*(4+2)
    assert (a1,a2)==(8,6)
    print('The two stress-corrected first-derivative and second-derivative coefficient lower bounds at q=1 are',a1,'and',a2)


if __name__=='__main__':
    neutral_angular()
    moment_checks()
    full_model_parameter_test()
    thresholds()
    unit_momentum_bounds()
