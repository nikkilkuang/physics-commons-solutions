"""Sharp area at a fixed electric peak and direct controls in published spin coordinates."""

import mpmath as mp
import sympy as sp

from check_rotation_electric_inverse import published_horizon


def symbolic():
    S,s,h,u,x,y=sp.symbols("S s h u x y", positive=True)
    w=S*S-s-h
    F=4*u+8*S-4*s/S-w**2
    assert sp.factor(F.diff(S)-(8+4*s/S**2-4*S*w))==0
    assert sp.factor(F.diff(S,2)+8*s/S**3+4*(2*S*S+w))==0
    ss=S**2*(S**3-h*S-2)/(S**3+1)
    wc=(3*S*S-h)/(S**3+1)
    L=S*(h*S+3)/(S**3+1)
    assert sp.factor(w.subs(s,ss)-wc)==0
    assert sp.factor(S*(S-L)-ss)==0
    assert sp.factor(F.diff(S).subs(s,ss))==0
    assert sp.factor(F.diff(s).subs(s,ss)-2*ss/S**3)==0
    e=sp.factor(F.subs(s,ss))
    e_num=4*S**7+4*u*S**6+4*h*S**5+11*S**4+8*u*S**3+10*h*S**2+16*S+4*u-h*h
    assert sp.factor(e-e_num/(S**3+1)**2)==0
    M=u+L+S
    R=sp.factor((S-2*M*(h+wc)/wc)/(S-L))
    assert sp.degree(sp.fraction(R)[0],S)==6 and sp.degree(sp.fraction(R)[1],S)==5
    assert sp.factor(R.subs({h:3,u:3})+
                     (2*S**3+S**2+3*S+1)/((S-2)*(S-1))) == 0
    B=s+h
    wx=x*x-B
    wy=y*y-B
    def df(Z):
        wz=Z*Z-B
        return -3*Z**2-2*u*Z+2*s-4*h-2*h*(u*Z+s+2*h)/wz
    measured=(S-2*(u+2*S-s/S)*(S*S-s)/w)/(s/S)
    assert sp.factor(df(S)-measured*s)==0
    diff=sp.factor((df(y)-df(x))/(y-x))
    target=-3*(x+y)-2*u+2*h*(u*(x*y+B)+(s+2*h)*(x+y))/(wx*wy)
    assert sp.factor(diff-target)==0
    assert sp.factor((F.subs(S,y)-F.subs(S,x))/(y-x)
                     -8-4*s/(x*y)+(x+y)*(wx+wy))==0
    print("Envelope, sharp fold parametrization, degree-six direction and minimal cubic "
          "direction map, and both divided-difference identities verified symbolically.")


def finite_field_certificate(poly,prime):
    # Explicit Frobenius certificate of irreducibility, with the remainder calculated
    # by repeated squaring in the finite polynomial ring.
    T=poly.gens[0]
    f=sp.Poly(poly.as_expr(),T,modulus=prime).monic()
    t=sp.Poly(T,T,modulus=prime)
    def powmod(exponent):
        base=t
        ans=sp.Poly(1,T,modulus=prime)
        while exponent:
            if exponent%2:
                ans=(ans*base)%f
            base=(base*base)%f
            exponent//=2
        return ans
    d=int(f.degree())
    for q in sp.factorint(d):
        assert sp.gcd(powmod(prime**(d//q))-t,f).degree()==0
    assert powmod(prime**d)==t
    assert f.is_irreducible


def rational_examples():
    T=sp.Symbol('T')
    eq0=4*T**4-20*T**3+36*T**2-41*T+25
    eq1=16*T**7-72*T**6+56*T**5+44*T**4-144*T**3+140*T**2+64*T-121
    pol0,pol1=(sp.Poly(q,T) for q in (eq0,eq1))
    finite_field_certificate(pol0,13)
    finite_field_certificate(pol1,7)
    for h,u,e,p in ((3,3,28,eq0),(sp.Rational(7,2),sp.Rational(7,2),32,eq1)):
        raw=4*T**7+(4*u-e)*T**6+4*h*T**5+11*T**4+(8*u-2*e)*T**3+10*h*T**2+16*T+4*u-h*h-e
        assert sp.factor(raw/p - ((T-1)*(T+1)**2 if h==3 else sp.Rational(1,4))) == 0
        lo=sp.Rational(2) if h==3 else sp.Rational(11,5)
        assert p.subs(T,lo)<0 and p.subs(T,4)>0
        assert sp.Poly(p,T).count_roots(lo,sp.oo)==1
        if h!=3:
            assert lo**3-h*lo-2>0
    # Two roots of one specified area and electric peak, both on the R < -1 branch.
    F=lambda t: 12+8*t-4/t-(t*t-4)**2
    Q=sp.Rational
    vals=[F(s)-27 for s in (Q(2),Q(9,4),Q(5,2))]
    assert vals[0]<0<vals[1] and vals[2]<0
    print("Two-reference sign certificate at e=27 and scaled area 3 sqrt(3):",vals)
    print("Irreducible quartic modulo 13 and septic modulo 7 certify irrational "
          "directions at the sharp minimal e=28 and nonminimal e=32 bounds.")


def direct_geometry(a,b,U,eta=mp.mpf('0.19')):
    # Transcribe the intrinsic horizon metric of arXiv:2311.06124, sec. 2.3.
    # At the peak, fixing X^i is equivalent to keeping Delta2(1)+k_i proportional to U_i.
    c=1-2*a+b
    k=[c*(3*x/sum(U)-1) for x in U]
    d,_,_=published_horizon(a,b,k,mp.mpf(1))
    def density(eta):
        d1=(a+b+(a-b)*eta)/2
        d2=1-(a+b+3*(a-b)*eta)/2
        c1=(k[0]*k[1]+k[0]*k[2]+k[1]*k[2])/3
        d3=1-2*d2+a*b-a*a-b*b-c1
        H=mp.fprod(d2+z for z in k)
        root=mp.cbrt(H)
        kap_sq=(d*mp.cbrt(mp.fprod(c+z for z in k))**2/3)**2
        G=(1-eta**2)*d1
        # In the published coframe sigma,tau the coframe determinant in the
        # two primitive angle coordinates has absolute value 2G/(ab).
        ss=(4*H-3*d3*d3)/(48*root**2)
        tt=(d3*d3+kap_sq)/(16*G*root**2)
        cross=3*d3*(a-b)/(16*root**2)
        return mp.sqrt(root/(12*G)*(ss*tt-cross*cross))*2*G/(a*b)
    return d*d,8*density(eta),k


def physical_examples():
    mp.mp.dps=85
    Q=mp.mpf
    worst=Q(0)
    for U,e0,guess,radius in (([Q(1)]*3,Q(28),Q(3),Q('0.0001')),
                              ([Q('0.5'),Q(1),Q(2)],Q(32),Q(3),Q('0.0001'))):
        h=sum(1/v for v in U);u=sum(U)
        def peak(S):
            w=(3*S*S-h)/(S**3+1)
            L=(h+w)/S
            return 4*(u+S+L)-w*w
        S=mp.findroot(lambda t:peak(t)-e0,(guess,guess*Q('1.2')))
        w=(3*S*S-h)/(S**3+1)
        L=(h+w)/S
        M=u+S+L
        a,b=S/M,(S-L)/M
        expected=mp.sqrt(e0)/(S*(S-L))
        def E(x,y): return direct_geometry(x,y,U)[0]
        def V(x,y): return direct_geometry(x,y,U)[1]
        def system(x,y):
            ed=mp.diff(E,(x,y),(1,0)),mp.diff(E,(x,y),(0,1))
            vd=mp.diff(V,(x,y),(1,0)),mp.diff(V,(x,y),(0,1))
            return E(x,y)-e0,ed[0]*vd[1]-ed[1]*vd[0]
        ar,br=mp.findroot(system,(a+radius,b+radius/2),tol=Q('1e-66'))
        offsets=[]
        for offset in (-radius,radius):
            bb=br+offset
            aa=mp.findroot(lambda xx:E(xx,bb)-e0,(ar-radius/10,ar+radius/10))
            offsets.append(expected-V(aa,bb))
        assert min(offsets)>0
        k=direct_geometry(ar,br,U)[2]
        _,_,drift=published_horizon(ar,br,k,Q('-0.271'))
        repeat=direct_geometry(ar,br,U,Q('-0.613'))[1]
        measured=drift[0]/drift[1]
        exact=(S-2*M*(h+w)/w)/(S-L)
        errors=(abs(ar-a),abs(br-b),abs(repeat-expected),abs(V(ar,br)-expected),
                abs(measured-exact),abs(E(ar,br)-e0))
        worst=max(worst,*errors)
        print("Direct stationary-area solve at e",mp.nstr(e0,6),"S",mp.nstr(S,17),
              "scaled area",mp.nstr(expected,18),"R",mp.nstr(exact,18),
              "one-sided area deficits",[mp.nstr(v,7) for v in offsets])
    e0=Q(27);sigma=Q(1);h=u=Q(3)
    def F(S):
        return 4*u+8*S-4*sigma/S-(S*S-sigma-h)**2
    for interval in ((2,Q('2.24')),(Q('2.25'),Q('2.5'))):
        S=mp.findroot(lambda t:F(t)-e0,interval,solver='bisect',tol=Q('1e-68'),maxsteps=350)
        L=S-sigma/S;M=u+L+S
        aa,bb=S/M,(S-L)/M
        E,Vol,k=direct_geometry(aa,bb,[Q(1)]*3)
        _,_,drift=published_horizon(aa,bb,k,Q('0.451'))
        worst=max(worst,abs(E-27),abs(Vol-3*mp.sqrt(3)))
        print("Equal area and peak, distinct value of S =",mp.nstr(S,15),
              "measured R =",mp.nstr(drift[0]/drift[1],16))
    assert worst<Q('1e-60')
    print("Maximum absolute discrepancy of the independent physical controls:",mp.nstr(worst,6))


def number_of_model_exteriors():
    """Count the physical roots directly with Sturm intervals, including the fold endpoint."""
    root = sp.Symbol("root")
    fixtures = (
        (27, sp.Integer(3), sp.Integer(3), (5, 6, 7)),
        (36, sp.Integer(3), sp.Integer(3), (8, 9)),
        (36, sp.Rational(23, 6), sp.Rational(25, 6), (8, 9)),
    )
    physical_counts = []
    for electric, h, u, axes in fixtures:
        dividing_axis = (electric + h**2 - 4*u)/4
        row_counts = []
        for axis in axes:
            sigma = axis**2
            equation = sp.Poly(root*(root**2-h-sigma)**2 + (electric-4*u)*root
                               - 8*root**2 + 4*sigma, root)
            # The endpoint is homogeneous and is excluded from the strict root interval.
            if equation.eval(axis) == 0:
                equation = equation.exquo(sp.Poly(root-axis, root))
            count = equation.count_roots(axis, sp.oo)
            assert count == (2 if axis < dividing_axis else 1)
            row_counts.append(count)
        physical_counts.append(row_counts)
    assert physical_counts == [[2, 1, 1], [2, 1], [2, 1]]
    print("Sturm counts of strict physical roots across the homogeneous area, "
          "including the exact critical endpoint:", physical_counts)


if __name__=="__main__":
    symbolic()
    rational_examples()
    physical_examples()
    number_of_model_exteriors()
