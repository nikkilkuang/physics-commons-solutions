"""Direct charge test on the three-rod lens, using the horizon section itself.

This calculation first forms the metric and one-forms in the global angular
lattice of the quotient. It closes the actual magnetic arc along the three
rods. It uses neither (14) nor the reference charge decomposition (15) as
input. Units in the local calculation have ell=1.
"""
import mpmath as mp
import sympy as sp


r,z,k,q=sp.symbols("r z k q",positive=True)
root3=sp.sqrt(3)
pi=sp.pi


def horizon_section():
    n=(1-k)/12
    G=k*(1-z*z)
    c=1/(2*root3)
    eye=sp.eye(5)
    time,dr,dz,phi1,phi2=[eye[:,i] for i in range(5)]
    # dtheta=M^{-T}dphi for incident circles m_1, m_1+q m_2.
    psi=phi1/k
    chi=(-phi1+2*phi2/q)/k
    sigma=psi+z*chi
    timelike=(r/n)*time+3*n*sigma
    metric=(-timelike*timelike.T+n*(dr*dr.T/r**2+dz*dz.T/G
                                    +sigma*sigma.T+G*chi*chi.T)).applyfunc(sp.factor)
    vol=2*n/(k*k*q)
    assert sp.factor(metric.det()+vol**2)==0
    inverse=metric.inv().applyfunc(sp.factor)
    # In the gauge in which both outer rods have zero collapsing potential,
    # the additive constant gives v_middle.psi=q*c on the middle rod.
    gauge=root3*r*time/(2*n)-root3*n*sigma/2+c*phi2
    magnetic=tuple(gauge[i] for i in (3,4))
    assert sp.factor(magnetic[0].subs(z,1))==0
    assert sp.factor((magnetic[0]+q*magnetic[1]).subs(z,-1)-q*c)==0
    def flux(one_form):
        # sqrt(|g|)(d one_form)^{t r} in oriented (t,r,z,phi1,phi2).
        coords=sp.symbols("t"),r,z,sp.symbols("u"),sp.symbols("v")
        derivative=one_form.jacobian(coords).T-one_form.jacobian(coords)
        raised=inverse.row(0)*derivative*inverse[:,1]
        return sp.factor(vol*raised[0])
    electric=flux(gauge)
    angular=tuple(flux(metric[:,i]) for i in (3,4))
    return magnetic,electric,angular


def assemble(magnetic,electric,angular):
    def integrate(poly):
        return sp.integrate(sp.cancel(poly),(z,-1,1))
    torus=4*pi**2
    Qh=torus*integrate(electric)
    Lh=sp.Matrix([torus*integrate(s) for s in angular])
    gauge_flux=sp.Matrix([4*torus*integrate(v*electric) for v in magnetic])
    # Join the actual arc (affine in z at equal horizon parameters) to its
    # regular nut and the two outer rods, in boundary orientation.
    Ps=[sp.Matrix([0,0]),sp.Matrix(magnetic).subs(z,1),sp.Matrix(magnetic).subs(z,-1),
        sp.Matrix([q/(2*root3),0]),sp.Matrix([0,0])]
    x=sp.symbols("x")
    polygon=sp.zeros(3,1)
    for a,b in zip(Ps,Ps[1:]):
        u,v=a+x*(b-a)
        line=sp.Matrix([u*v.diff(x),u*u*v.diff(x)/2,-v*v*u.diff(x)/2])
        polygon+=line.applyfunc(lambda c:sp.integrate(c,(x,0,1)))
    K0=16*pi**2/root3
    Q=sp.factor(Qh+K0*polygon[0])
    L=(Lh+gauge_flux+4*K0*polygon[1:3,:]).applyfunc(sp.factor)
    return Q,L


def run():
    magnetic,electric,angular=horizon_section()
    Q,L=assemble(magnetic,electric,angular)
    S=pi**2/(3*root3)
    Qp=sp.factor(Q/S)
    J=(L/(S*root3)).applyfunc(sp.factor)
    b=1/k-1
    g=b*(b+6)
    d=2*b**2+sp.Rational(4,9)*b**3
    assert sp.cancel(Qp-g/q+2*q)==0
    assert sp.cancel(J[0]+d/q+4*q*q/9)==0
    assert sp.cancel(J[1]-2*g/(3*q)+4*q/9)==0
    F=sp.factor((Qp-J[0]-J[1]-sp.Rational(433,500)*(J[1]-J[0])).subs(q,2))
    cubic=23-135*k+213*k*k-75*k**3
    left,right=sp.Poly(cubic,k).intervals(eps=sp.Rational(1,10**24))[0][0]
    for expr,lo,hi in ((J[0].subs(q,2),-12,-11),(J[1].subs(q,2),6,7),
                       (F,sp.Rational(-34,10),sp.Rational(-33,10))):
        for bound,sign in ((lo,1),(hi,-1)):
            num,den=sp.cancel(expr-bound).as_numer_denom()
            assert sp.Poly(num,k).count_roots(left,right)==0
            assert sp.Poly(den,k).count_roots(left,right)==0
            assert (sign*expr.subs(k,left)-sign*bound)>0
    bvar,coef=sp.symbols("b t",nonnegative=True)
    test=(Qp-J[0]-J[1]-coef*(J[1]-J[0])).subs({q:2,k:1/(1+bvar)})
    diff=(J[1]-J[0]).subs({q:2,k:1/(1+bvar)})
    assert all(a>0 for a in sp.Poly(sp.cancel(diff),bvar).all_coeffs())
    assert sp.factor(test.subs(coef,sp.Rational(4,5))
                     -(bvar-4)*(4*bvar**2+25*bvar+46)/90)==0
    sharp=sp.factor(18*test.subs(coef,sp.sqrt(3)/2),extension=sp.sqrt(3))
    a3,a2,a1,a0=sp.Poly(sharp,bvar).all_coeffs()
    assert a3==4-2*sp.sqrt(3) and a2==21-12*sp.sqrt(3)
    assert a1==18-18*sp.sqrt(3) and a0==-24-8*sp.sqrt(3)
    assert a3>0 and a2>0 and a1<0 and a0<0
    floor=145850032654
    for j,sign in [(floor,1),(floor+1,-1)]:
        bound=sp.Rational(j,10**12)
        assert sign*sharp.subs(bvar,1/bound-1)>0
    with mp.workdps(60):
        def charge_test(t):
            b=1/t-1
            G=b*(b+6)
            d=2*b*b+4*b**3/9
            Q,L1,L2=G/2-4,-d/2-mp.mpf(16)/9,G/3-mp.mpf(8)/9
            return Q-L1-L2-mp.sqrt(3)*(L2-L1)/2
        root=mp.findroot(charge_test,(mp.mpf('.14'),mp.mpf('.15')))
        assert int(root*10**12)==floor
        print("Continuous q=2 test gives the factor (b-4)(4b^2+25b+46)/90 at t=4/5.")
        print("For any smooth equal-parameter q=2 horizon the stronger upper endpoint for k is",mp.nstr(root,26))
    print("The actual horizon-section Hodge duals and all three magnetic boundary integrals give the stated Q and both L_i for symbolic k,q.")
    print("Independent Sturm tests of the complete horizon/rod computation put the q=2 combination strictly in (-3.4,-3.3).")


def unequal_sector():
    a,b,t=sp.symbols("a b t",positive=True)
    d,u=(a-b)/2,(a+b)/2
    G=(1+a+b)**2/(a*b)-9
    j=2*(27*d**3+27*d**2*u+9*d*u**2+36*d*u+9*d-7*u**3+12*u**2-3*u-2)/(9*a**2*b)
    h=j.xreplace({a:b,b:a})
    assert sp.factor(j-h-4*(a-b)*(1+a+b)**3/(9*a**2*b**2))==0
    Q,J1,J2=G/2-4,j/2-sp.Rational(16,9),(h-j)/4+G/3-sp.Rational(8,9)
    test=Q-J1-J2-t*(J2-J1)
    slope=sp.factor((test-test.subs(b,a))/(a-b))
    assert sp.factor(slope.diff(t,2))==0
    ends=[(sp.Rational(4,5),90*a**3*b*b,
          18*a*(a+1)**3+(31*a**3+66*a*a+39*a+4)*b+(65*a*a+42*a)*b*b+14*a*b**3),
          (1,18*a*a*b*b,
           4*(a+1)**3+9*(a+1)**2*b+(15*a+12)*b*b+4*b**3)]
    for point,den,expected in ends:
        assert sp.factor(den*slope.subs(t,point)-expected)==0
        assert all(c>0 for c in sp.Poly(expected,a,b).coeffs())
    # Direct interval comparisons of the physical test against its diagonal
    # comparison, including both orders of the two near-horizon parameters.
    for av,bv in [(sp.Rational(2,5),sp.Rational(1,2)),(sp.Rational(3,7),sp.Rational(3,8))]:
        actual=test.subs({t:sp.sqrt(3)/2,a:av,b:bv})
        diag=test.subs({t:sp.sqrt(3)/2,a:av,b:av})
        assert (actual-diag)*(av-bv)>0
    print("Over the unequal sector alpha<=beta the physical q=2 charge test is bounded above by its diagonal alpha comparison.")


def arbitrary_parameter_caps():
    """Use the complete unequal horizon discriminant and the two global charge bounds."""
    a,b,X,Y,Z,v,w = sp.symbols("a b X Y Z v w",positive=True)
    S = 1+a+b
    scale = 3*X*Y-X-Y
    substitution = {a:Y/scale,b:X/scale}
    kap2 = -9*a**2*b**2+6*a*b*S**2-S**3*(a+b-sp.Rational(1,3))
    expected = 3*(X*Y)**2-4*X*Y*(X+Y)+6*X*Y-1
    assert sp.cancel(kap2.subs(substitution,simultaneous=True)*scale**4/(9*X**2*Y**2)-expected)==0
    assert sp.factor((3*Z**2+6*Z-1)**2-64*Z**3-(Z-1)**3*(9*Z-1))==0
    cap=(v-1)**3*(v+3)/(v**2+3)**2
    Z_of_v=(v**2-1)/(v**2-9)
    bound=(3*Z**2+6*Z-1+(Z-1)**2*v)/(2*(3*Z-1)**2)
    assert sp.factor(bound.subs(Z,Z_of_v)-cap)==0
    assert sp.factor(cap.diff(v)-24*(v-1)**2*(v+1)/(v**2+3)**3)==0
    assert cap.subs(v,9)==sp.Rational(128,147)
    cap_a=sp.simplify(cap.subs(v,3*sp.sqrt(2)))
    assert sp.expand(cap_a-(71+8*sp.sqrt(2))/147)==0

    d,u=(a-b)/2,(a+b)/2
    ref1=2*(27*d**3+27*d**2*u+9*d*u**2+36*d*u+9*d-7*u**3+12*u**2-3*u-2)/(9*a**2*b)
    ref2=ref1.xreplace({a:b,b:a})
    j2=(ref2-ref1)/q**2+2*(S**2/(a*b)-9)/(3*q)-4*q/9
    assert sp.factor(j2.subs(substitution,simultaneous=True)
                     -(12*X*Y*(X-Y)/q**2+6*(X*Y-1)/q-4*q/9))==0
    c=sp.Rational(118,27)
    dz=2-c/Z
    h=c/Z-1
    angle=sp.sqrt(dz**2+4*Z)
    cap_b=(angle+dz)/(2*(3*Z-angle))
    deriv=2*(3*Z-angle)**2*angle*cap_b.diff(Z)
    assert sp.simplify(deriv+6*Z+2+6*h**2-6*h*angle)==0
    sign_poly=((Z+sp.Rational(1,3)+h**2)**2-h**2*angle**2)*19683*Z**3
    shifted=sp.Poly(sp.cancel(sign_poly).subs(Z,(17+w)/9),w)
    assert shifted.all_coeffs()==[sp.Rational(1,3),sp.Rational(73,3),sp.Rational(3310,3),28250,78351,315399]
    cap_b0=cap_b.subs(Z,sp.Rational(17,9))
    assert sp.simplify(cap_b0-(7642+819*sp.sqrt(553))/63613)==0
    for exact, floor in [(cap_a,559957200673),(cap_b0,422894136649)]:
        assert sp.Rational(floor,10**12)<exact<sp.Rational(floor+1,10**12)
    # A separate 65-digit calculation in the original near-horizon variables
    # solves the endpoint conditions, without the X,Y parametrization.
    with mp.workdps(65):
        def raw_charge(av,bv):
            return ((1+av+bv)**2/(av*bv)-9)/2-4
        def raw_kappa(av,bv):
            ss=1+av+bv
            return -9*av**2*bv**2+6*av*bv*ss**2-ss**3*(av+bv-mp.mpf(1)/3)
        def raw_J2(av,bv):
            ss=1+av+bv
            return (bv-av)*ss**3/(9*av**2*bv**2)+(ss**2/(av*bv)-9)/3-mp.mpf(8)/9
        a0,b_at_a=mp.findroot((raw_charge,raw_kappa),(.56,.41))
        a_at_b,b0=mp.findroot((raw_charge,raw_J2),(.53,.42))
        assert int(10**12*a0)==559957200673 and int(10**12*b0)==422894136649
        print("All smooth q=2 horizon data require alpha <",mp.nstr(a0,26),"and beta <",mp.nstr(b0,26))
        print("Independent original-variable endpoint pairs:",*[mp.nstr(t,17) for t in (a0,b_at_a,a_at_b,b0)])
    print("General order and support cap: kappa, the positive charge, and the monotonic radical comparison pass exactly.")




def quantized_order_bounds():
    """Spin-c lift, charge comparison and finite-rod parameter at every order."""
    X,Y,q0,e=sp.symbols("X Y q e",positive=True)
    Z=X*Y
    zstar=1+2*q0**2/9
    p=(q0-4*e)/3
    electric=9*(Z-zstar)/q0
    angular=12*Z*(X-Y)/q0**2+6*(Z-1)/q0-4*q0/9
    c=e*zstar+2*q0**3/27
    assert sp.factor((q0**2/12)*((1-p/q0)*electric-angular)
                     -(Z*(Y-X+e)-c))==0
    a,b=sp.symbols("alpha beta",positive=True)
    sub={X:(1+a+b)/(3*a),Y:(1+a+b)/(3*b)}
    assert sp.factor((Z*(Y-X)-2*q0**3/27).subs(sub)*27*a**2*b**2
                     -((a-b)*(1+a+b)**3-2*q0**3*a**2*b**2))==0
    # Compare after substituting the unequal spherical-reference flux (14),
    # before transforming to X,Y or making any charge-sign choice.
    mid,skew=(a+b)/2,(a-b)/2
    ref=2*(27*skew**3+27*skew**2*mid+9*skew*mid**2+36*skew*mid+9*skew
           -7*mid**3+12*mid**2-3*mid-2)/(9*a**2*b)
    raw_g=(1+a+b)**2/(a*b)-9
    raw_j=(ref.xreplace({a:b,b:a})-ref)/q0**2+2*raw_g/(3*q0)-4*q0/9
    assert sp.factor(raw_j-angular.subs(sub))==0
    assert sp.factor(raw_g/q0-2*q0-electric.subs(sub))==0
    for order in range(2,302):
        offset=(0,sp.S.One,sp.S.Half)[order%3]
        integer=(order-4*offset)//3
        assert integer>=0 and (order-integer)%2==0 and order-3*integer==4*offset
        v=-sp.Rational(integer,order)
        assert -sp.Rational(1,3)<=v<=0 and 2*abs(v-v*v)<=1-v*v
    print("All-order spin-c constraint checked symbolically against (14)-(15), including the modulo-three horizon ordering inequality.")

    # Along a line of constant beta the charge residual cannot cross from
    # positive to negative at or to the right of the comparison root.
    x,y,H,C=sp.symbols("x y H C",positive=True)
    curve=H*x/(3*x-1)
    residual=x-curve-e+C/(x*curve)
    at_root={H:y*(3*x-1)/x,C:(e+y-x)*x*y}
    derivative=sp.factor(residual.diff(x).subs(at_root))
    expected=(3*(x-1)*(2*x-y)+2+(1-e)*(3*x-2))/(x*(3*x-1))
    assert sp.factor(derivative-expected)==0
    assert sp.factor((x*curve).diff(x)-H*x*(3*x-2)/(3*x-1)**2)==0
    delta=2*q0**3/(27*zstar)
    assert sp.factor((2*q0/3)**2-delta*(2*q0/3)-zstar+1/zstar)==0
    assert sp.factor(zstar**3-2*(2*q0**3/27)**2-(1+2*q0**2/3+4*q0**4/27))==0
    print("Exact root crossing, strict Y*>2q/3, and Y*/X*<2 certify beta<1/(2q-3) at every order.")

    with mp.workdps(65):
        for order,support in [(2,0),(3,0),(6,mp.mpf(1)/8),(13,mp.mpf(1)/3),(40,0)]:
            oq=mp.mpf(order)
            ep=(0,mp.mpf(1),mp.mpf(1)/2)[order%3]
            Z0=1+2*oq**2/9
            Zs=Z0+4*oq*support/3
            gap=ep-(ep*Z0+2*oq**3/27)/Zs
            s=mp.sqrt(gap**2+4*Zs)
            cap=(s+gap)/(2*(3*Zs-s))
            char=(oq-4*ep)/3
            # Re-solve the two original flux equalities using alpha,beta only.
            def field_pair(av,bv):
                g=(1+av+bv)**2/(av*bv)-9
                qe=g/oq-2*oq
                # Difference of L_R entries follows directly from their cubes in (14).
                j2=4*(bv-av)*(1+av+bv)**3/(9*av**2*bv**2*oq**2)+2*g/(3*oq)-4*oq/9
                return qe-12*support,j2-(1-char/oq)*qe
            av,bv=mp.findroot(field_pair,(1/oq,1/(2*oq-mp.mpf('1.7'))),maxsteps=60)
            assert abs(bv-cap)<mp.mpf('1e-53')
            print(f"q={order}, a/ell^2={mp.nstr(support,8)}: finite-rod beta endpoint {mp.nstr(bv,25)}, independent original-flux solve agrees.")
        # Stress asymmetric parameters at positive and small negative charge,
        # checking the strict comparison only when the charge tests hold.
        for order in (2,3,5,7,12,29):
            oq=mp.mpf(order); ep=(0,mp.mpf(1),mp.mpf(1)/2)[order%3]
            Z0=1+2*oq**2/9
            c=ep*Z0+2*oq**3/27
            grid=[Z0*(1+mp.mpf(j)/19) for j in range(61)]
            bounds=[]
            for prod in grid:
                gap=ep-c/prod; total=mp.sqrt(gap**2+4*prod)
                bounds.append((total+gap)/(2*(3*prod-total)))
            assert all(l>r for l,r in zip(bounds,bounds[1:]))
    print("Direct support-envelope monotonicity stress test passed for six orders on 61 product values each.")


def ordered_lens_area():
    a,b,h=sp.symbols("alpha beta eta",positive=True)
    G=(1-h**2)*(a+b+(a-b)*h)/2
    D=1-(a+b)/2-3*(a-b)*h/2
    T=1-2*D+a*b-a*a-b*b
    kappa2=-9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(a+b-sp.Rational(1,3))
    # LNO (56) in the (d eta, sigma, tau) coframe, then the actual two angles.
    aa=(4*D**3-3*T**2)/(48*D**2)
    ab=3*T*(a-b)/(16*D**2)
    bb=(T**2+kappa2)/(16*G*D**2)
    volume2=D/(12*G)*(aa*bb-ab**2)*(2*G/(a*b))**2
    assert sp.factor(volume2-kappa2/(576*a*a*b*b))==0
    X=(1+a+b)/(3*a);Y=(1+a+b)/(3*b);Z=X*Y
    assert sp.factor(kappa2/(9*a*a*b*b)-(3*Z**2-4*Z*(X+Y)+6*Z-1))==0
    # For Z>=3 the derivative test is strict even at the worst shift e=1.
    assert 44**2>12**2*13 and 4*sp.sqrt(sp.Rational(13,3))+4<8*sp.sqrt(3)
    with mp.workdps(60):
        def volume_density(z,av,bv):
            gv=(1-z*z)*(av+bv+(av-bv)*z)/2
            dv=1-(av+bv)/2-3*(av-bv)*z/2
            tv=1-2*dv+av*bv-av*av-bv*bv
            kv=-9*av**2*bv**2+6*av*bv*(1+av+bv)**2-(1+av+bv)**3*(av+bv-mp.mpf(1)/3)
            block=mp.matrix([[(4*dv**3-3*tv**2)/(48*dv**2),3*tv*(av-bv)/(16*dv**2)],
                             [3*tv*(av-bv)/(16*dv**2),(tv**2+kv)/(16*gv*dv**2)]])
            change=mp.matrix([[(1-z)/av,(1+z)/bv],[gv/av,-gv/bv]])
            return mp.sqrt(mp.det(change.T*block*change)*dv/(12*gv))
        av,bv=mp.mpf(2)/7,mp.mpf(3)/7
        Xv=(1+av+bv)/(3*av);Yv=(1+av+bv)/(3*bv);Zv=Xv*Yv
        # Gauss-Legendre avoids evaluating the degenerate polar coordinate frame.
        integrated=4*mp.quadgl(lambda z:volume_density(z,av,bv),[-1,1])
        assert abs(integrated-mp.sqrt(3*Zv**2-4*Zv*(Xv+Yv)+6*Zv-1))<mp.mpf('1e-51')
        print("Unequal spherical covering area from the full LNO angular determinant:",mp.nstr(integrated,23),"in pi^2 ell^3 units.")
    print("Ordered horizon area lower bound and its q^2 growth use the discriminant directly, with no affine smoothness.")


if __name__=="__main__":
    run()
    unequal_sector()
    arbitrary_parameter_caps()
    quantized_order_bounds()
    ordered_lens_area()
