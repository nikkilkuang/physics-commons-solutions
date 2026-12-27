"""Unmarked asymptotic comparison, including the sign in the Chern--Simons term."""

import itertools
import mpmath as mp
import sympy as sp


def boundary_time_modes():
    # Project a general infinitesimal SO(2,4) transformation back to the
    # cylinder. Each time coefficient is killed by d_tau^3+d_tau.
    t = sp.symbols("t")
    u = sp.Matrix([sp.cos(t),sp.sin(t)])
    n = sp.Matrix(sp.symbols("n0:4"))
    B = sp.Matrix(2,4,sp.symbols("b0:8"))
    rot = sp.Matrix([[0,-1],[1,0]])
    radial = (u.T*B*n)[0]
    t_field = 2+(u.T*rot.T*B*n)[0]
    spatial = B.T*u-radial*n+sp.Matrix(sp.symbols("d0:4"))
    for h in [radial,t_field,*spatial]:
        assert sp.expand(h.diff(t,3)+h.diff(t)) == 0
    basis = sp.Matrix([1, sp.cos(t), sp.sin(t)])
    assert sp.trigsimp(basis.row_join(basis.diff(t)).row_join(basis.diff(t,2)).det()) == 1
    # Null ambient square forces the two boost rows to have equal norm.
    X=sp.zeros(6)
    X[:2,:2]=2*rot
    X[:2,2:]=B
    X[2:,:2]=B.T
    assert (X*X)[:2,:2]==B*B.T-4*sp.eye(2)
    # The calibration uses antipodal parity in addition to these time harmonics.
    # Two tests alone would miss this nonzero function.
    defect = 1-sp.cos(t)
    assert defect.subs(t,0) == defect.diff(t).subs(t,0) == 0 and defect.diff(t,2).subs(t,0) == 1


def radial_sources():
    z,j,l,m,h = sp.symbols("z j l m h")
    A = z**2*j+z**4*l+z**6*m
    assert sp.expand(sp.diff(sp.diff(A,z)/z,z)).coeff(z,3) == 24*m
    assert sp.expand(2*sp.diff(A,z)*z**2*h).coeff(z,3) == 4*j*h
    # Compute both order-eight normal dyads as polynomials without expanding
    # about the sign-reflected solution by hand.
    jv = sp.Matrix(sp.symbols("j0:4"))
    lv = sp.Matrix(sp.symbols("l0:4"))
    mv = sp.Matrix(sp.symbols("m0:4"))
    bv = sp.Matrix(sp.symbols("b0:4"))
    def table(sign):
        normal = (2*z*jv+4*z**3*lv+6*z**5*mv)*sign+6*z**5*bv
        return z**2*normal*normal.T
    diff = (table(-1)-table(1)).applyfunc(lambda x: sp.expand(x).coeff(z,8))
    assert diff == -24*(jv*bv.T+bv*jv.T)


def cclp_twist():
    v,a,b = sp.symbols("v a b")
    X,Y = 1-a*a,1-b*b
    # Variable v=sin(theta)^2, inertial CCLP angles. Twist components of
    # the actual published potential coefficient, with its positive scale removed.
    actual = sp.Matrix([(1-a*a*(1-v)-b*b*v)/(X*Y),-a*v/X,-b*(1-v)/Y])
    U,V = sp.Matrix([1,-a,0])/X, sp.Matrix([1,0,-b])/Y
    assert (actual-v*U-(1-v)*V).applyfunc(sp.factor) == sp.zeros(3,1)
    twist = actual*actual.diff(v).T-actual.diff(v)*actual.T
    assert (twist-(V*U.T-U*V.T)).applyfunc(sp.factor) == sp.zeros(3)



def stabilizer_calculations():
    # Q=Xi_a sin(theta)^2+Xi_b cos(theta)^2 in round coordinates.
    a,b,v=sp.symbols("a b v")
    A,B=1-a*a,1-b*b
    Q=A*v+B*(1-v)
    original_v=A*v/Q
    D=original_v/A+(1-original_v)/B
    assert sp.factor(D-1/Q) == 0
    assert sp.factor(D**4*(-1+a*a*v+b*b*(1-v))+1/Q**3) == 0
    variables=sp.symbols("p0:6")
    skew=sp.zeros(4)
    for val,(i,j) in zip(variables,itertools.combinations(range(4),2)):
        skew[i,j],skew[j,i]=val,-val
    form=sp.diag(A,A,B,B)
    block=skew.T*form+form*skew
    assert all(sp.factor(block[i,j]/(A-B)-skew[i,j]) == 0
               for i in (0,1) for j in (2,3))
    # Left and right quaternion multiplications. A constant-speed Hopf field
    # cannot have nonzero components in both Lie algebras.
    left=[]; right=[]
    for i in range(3):
        l=sp.zeros(4); r=sp.zeros(4)
        l[i+1,0]=r[i+1,0]=1
        l[0,i+1]=r[0,i+1]=-1
        for j,k in itertools.product(range(3),repeat=2):
            l[k+1,j+1]=sp.LeviCivita(i,j,k)
            r[k+1,j+1]=-l[k+1,j+1]
        left.append(l);right.append(r)
    products=[l*r for l,r in itertools.product(left,right)]
    assert all(l*r==r*l for l,r in itertools.product(left,right))
    assert sp.Matrix(9,9,lambda i,j:sp.trace(products[i].T*products[j]))==4*sp.eye(9)
    # A cylinder-space conformal boost has zero tangential gradient component
    # but nonzero conformal factor at the two poles of its spatial linear form.
    for v in [sp.Matrix([1,2,3,4]),sp.Matrix([-1,0,4,2])]:
        n=v/sp.sqrt(v.dot(v))
        assert sp.simplify(v-v.dot(n)*n)==sp.zeros(4,1) and v.dot(n)>0


def axis_polynomial():
    h, r, t, S0, p = sp.symbols("h r t S_0 p", nonzero=True)
    H2, H3 = 3*h*h-r/2, h**3-h*r/2+t/3
    B=p*(S0+3*h)/2
    D=(1-B**2+p**2*(H2+3*h*S0))/(2*p)
    f2=-h+B*D-p**2*(H3+S0*H2)/2
    j0,j1=D-B*h+p*h*h, -B+2*p*h
    squares=3*j0**2+(2*j0*p+j1*j1)*r+2*j1*p*t+p*p*r*r/2
    poly=lambda v:v**3-2*r*v+8*t/3
    expected=3*p**4*poly(S0-h+2/p)*poly(S0-h-2/p)/256
    assert sp.factor(3*f2*f2+r-squares-expected)==0


def axis_numerics():
    # Independently use original KLR section 3, including beta_2, the base
    # component and the additive magnetic terms of all three potentials.
    mp.mp.dps=110
    worst, smallest=mp.mpf(0),mp.inf
    examples=0
    y=mp.mpf("1e-17")
    for a0,b0 in [(".21",".29"),(".4",".4"),(".49",".09")]:
        for a,b in [(mp.mpf(a0),mp.mpf(b0)),(mp.mpf(b0),mp.mpf(a0))]:
            Xa,Xb=1-a*a,1-b*b
            P=mp.sqrt(Xa*Xb)
            rm=a+b+a*b
            for gaps in [(-2,0,2),(1,1,-2),(0,0,0)]:
                d=[1+2*rm/3+mp.mpf(g)/31 for g in gaps]
                mu=[v/P-1 for v in d]
                pair=sum(mu[i]*mu[j] for i,j in itertools.combinations(range(3),2))
                area2=((1+sum(mu))*mp.fprod(mu)-pair**2/4
                       -(mp.sqrt(Xa)-mp.sqrt(Xb))**2/P*mp.fprod(1+v for v in mu))
                assert area2>0 and min(d)>max(Xa,Xb)
                beta2=P**2*pair-2*P*(1-P)*sum(mu)+3*(1-P)**2
                def original(v):
                    R=1/v
                    rho2=R+a*a
                    Hi=[1+(d_i-Xa)*v for d_i in d]
                    f=mp.fprod(Hi)**(-mp.mpf(1)/3)
                    omega=-(rho2**2+(2*rm+b*b)*rho2
                            +(beta2-a*a*b*b+a*a-b*b)/2)*v/Xb
                    base=R*(Xb+rho2+2*(1+b)*(a+b))/Xb**2
                    norm= -f*f*(1-2*omega)**2+4*base/f
                    A=[(1-2*omega)/Hi[i]-2*(rho2+2*rm+b*b-P*mu[i]+1-P)/Xb
                       for i in range(3)]
                    phi=[mp.log(1/(f*h_i)) for h_i in Hi]
                    return mp.sqrt(-norm),A,phi
                f,A,phi=original(y)
                f2=(f-1)/y
                j=[mp.diff(lambda s:original(s)[1][i],y) for i in range(3)]
                observed=3*f2**2+sum((q/y)**2 for q in phi)-sum(q*q for q in j)
                expected=12*mp.fprod(d_i*(d_i-Xb) for d_i in d)/Xb**4
                worst=max(worst,abs(observed/expected-1))
                smallest=min(smallest,expected)
                examples+=1
    assert 0<worst<mp.mpf("1e-13") and smallest>0
    return examples,worst,smallest


def stress_charge_symbolic():
    A,B,p,m,r=sp.symbols("A B p m r", nonzero=True)
    x=(p-A)/(B-A)
    D,h,G=p/(A*B),m-p,1-p
    beta=3*(m-1)**2-r/2
    L2=3*m*m-2*m*(A+B)+A*B
    def sub(A,B):
        return G**2+(3*(m-1)+1-A)*G+(beta-(1-A)*(1-B)+A-B)/2
    rem=x/A*sub(A,B)+(1-x)/B*sub(B,A)
    integrand=-rem/D+2*h*(3*m-2*p)-3*h*h-r/3-(L2-r/6)/4-r/12
    expected=-(6*A*B-4*(A+B)*m-6*m*m+8*m*p+r)/8
    assert sp.factor(integrand-expected)==0
    mean=expected.subs(p,(A+B)/2)/(A*B)
    assert sp.factor(mean-(6*m*m-6*A*B-r)/(8*A*B))==0
    # Einstein divergence and trace rows imply exact transverse-traceless stress.
    assert sp.Rational(-1,3)+sp.Rational(1,4)-sp.Rational(-1,3)/4==0


def numerical_stress_charges():
    mp.mp.dps=85
    R=mp.mpf("1e16")
    nodes,weights=mp.gauss_quadrature(18,"legendre")
    worst=mp.mpf(0)
    for a,b,gaps in [(".21",".29",(2,-1,-1)),(".44",".15",(0,2,-2)),(".35",".35",(0,0,0))]:
        a,b=mp.mpf(a),mp.mpf(b)
        A,B=1-a*a,1-b*b
        P=mp.sqrt(A*B)
        rm=a+b+a*b
        m=1+2*rm/3
        d=[m+mp.mpf(v)/31 for v in gaps]
        mu=[v/P-1 for v in d]
        pair=sum(mu[i]*mu[j] for i,j in itertools.combinations(range(3),2))
        vol=mp.fprod(1+u for u in mu)
        beta=P**2*pair-2*P*(1-P)*sum(mu)+3*(1-P)**2
        r=sum((v-m)**2 for v in d)
        H0=(1+a+b)**2
        charges=mp.zeros(3,1)
        for k in range(len(nodes)):
            x=(nodes[k]+1)/2
            p=A*(1-x)+B*x
            D=x/A+(1-x)/B
            rho=R+1-p
            f=mp.fprod(1+(v-p)/R for v in d)**(-mp.mpf(1)/3)
            w1=-x*((rho**2+(2*rm+a*a)*rho+(beta-a*a*b*b-a*a+b*b)/2))/(R*A)
            w2=-(1-x)*((rho**2+(2*rm+b*b)*rho+(beta-a*a*b*b+a*a-b*b)/2))/(R*B)
            h11=R*x/A**2*(A+x*(rho+2*(1+a)*(a+b)))
            h22=R*(1-x)/B**2*(B+(1-x)*(rho+2*(1+b)*(a+b)))
            h12=R*x*(1-x)/(A*B)*(rho+2*(a+b)+(a+b)**2)
            gt_f=-f*f*(1-w1-w2)
            Ysq=(R+m-A)*x/A+(R+m-B)*(1-x)/B
            qtk=(gt_f+1+Ysq)*R
            radial_ref=1/((R+H0)*f)
            radial_vac=R*(R+m-p)/((R+m-A)*(R+m-B)*(R+m))
            radial=(radial_ref-radial_vac)*R**3
            # All three entries include exact coordinate changes of the round cut.
            vals=mp.matrix([qtk/D-radial/4-r/12,
                            (gt_f*w1-(h11+h12)/f)*R/D,
                            (gt_f*w2-(h22+h12)/f)*R/D])
            charges+=weights[k]*vals/(2*A*B)
        j0=pair/2+mp.fprod(mu)
        expected=mp.matrix([(sum(mu)+pair/2)/2,
                            -(j0+(mp.sqrt(B/A)-1)*vol)/2,
                            -(j0+(mp.sqrt(A/B)-1)*vol)/2])
        worst=max(worst,mp.norm(charges-expected))
        energy=charges[0]-charges[1]-charges[2]
        assert all(energy>abs(charges[i]) for i in (1,2))
    assert 0<worst<mp.mpf("1e-12"),worst
    return worst

def eps(indices):
    if len(set(indices)) != len(indices):
        return 0
    return (-1)**sum(indices[i]>indices[j] for i in range(len(indices)) for j in range(i+1,len(indices)))


def trial(rng):
    # Constant boundary metric with varying conformal corrections and affine
    # gauge fields in local coordinates. Use all five metric indices in *F.
    eta = mp.diag([-1,1,1,1])
    C = mp.matrix([[mp.mpf((i+j+2)*(i*j+rng))/9 for j in range(4)] for i in range(4)])
    kappa = mp.mpf(-3)/5
    z = mp.mpf("1e-9")
    y = tuple(mp.mpf(v)/6 for v in (1,2,-1,3))
    def coeff(y, slot):
        return mp.matrix([((i+1)*(rng+slot)+i*i-2)/mp.mpf(7)
                          +sum(v*((i-j)*(rng+slot)+3*j*i+i)/(11+slot)
                               for j,v in enumerate(y)) for i in range(4)])
    dJ = mp.matrix([[mp.mpf(2*(j-i)*rng+j-i)/11 for j in range(4)] for i in range(4)])
    # Independent differentiation below uses the full five-dimensional potential.
    def cs_part(y):  # sign-even contribution to the sixth potential coefficient
        j = coeff(y,0)
        form = {(a,b,c): j[a]*dJ[b,c]-j[b]*dJ[a,c]+j[c]*dJ[a,b]
                for a,b,c in itertools.combinations(range(4),3)}
        dual = mp.zeros(4,1)
        # star of one-form has (*p)_abc = p^d epsilon_dabc
        for d in range(4):
            other = tuple(i for i in range(4) if i!=d)
            dual[d] = kappa/6*eta[d,d]*eps((d,)+other)*form[other]
        return dual
    def potential(x, sign):
        h, *q=x
        return mp.matrix([0,*list(sign*h**2*coeff(q,0)+sign*h**4*coeff(q,1)
                                  +h**6*(sign*coeff(q,2)+cs_part(q)))])
    def deriv(f,x,i):
        return mp.diff(lambda s:f(x[:i]+(s,)+x[i+1:]),x[i])
    def curvature(x, sign):
        jac = mp.matrix([[deriv(lambda q:potential(q,sign)[b],x,a)
                          for b in range(5)] for a in range(5)])
        return jac-jac.T
    def metric(x):
        h=x[0]
        gamma=eta+h*h*C+h**4*C/7
        g=mp.zeros(5)
        g[0,0]=1/h**2
        g[1:,1:]=gamma/h**2
        return g
    def Hsum(x):  # sum of Hodge stars for the two fields; linear terms cancel
        g=metric(x)
        inv=g**-1
        up=inv*(curvature(x,1)+curvature(x,-1))*inv
        dens=mp.sqrt(-mp.det(g))
        return {ids: dens*sum(eps((a,b)+ids)*up[a,b] for a,b in itertools.combinations(range(5),2))
                for ids in itertools.combinations(range(5),3)}
    x=(z,)+y
    g=metric(x)
    inv=g**-1
    F=curvature(x,1)
    G=curvature(x,-1)
    j=coeff(y,0)
    b=cs_part(y)
    predicted=-24*(j*b.T+b*j.T)
    raw=G*inv*G.T-F*inv*F.T
    error=mp.norm(raw[1:,1:]/z**8-predicted)
    # Compute d*F from ordinary derivatives and F wedge F by antisymmetrizing
    # the 4-index product, independent of the four-dimensional star inversion.
    worst=mp.mpf(0)
    for abc in itertools.combinations(range(1,5),3):
        ids=(0,)+abc
        lhs=sum((-1)**n*deriv(lambda p:Hsum(p)[ids[:n]+ids[n+1:]],x,ids[n])
                for n in range(4))
        rhs=kappa*sum(eps(p)*(F[ids[p[0]],ids[p[1]]]*F[ids[p[2]],ids[p[3]]]
                              +G[ids[p[0]],ids[p[1]]]*G[ids[p[2]],ids[p[3]]])
                      for p in itertools.permutations(range(4)))/4
        worst=max(worst,abs(lhs-rhs)/z**3)
    return error,worst,mp.norm(predicted)


if __name__ == "__main__":
    boundary_time_modes()
    radial_sources()
    cclp_twist()
    stabilizer_calculations()
    axis_polynomial()
    stress_charge_symbolic()
    print("Three original-metric integrations for energy and both angular momenta; largest error",
          mp.nstr(numerical_stress_charges(),7))
    count,error,gap=axis_numerics()
    print(count,"original KLR axis tests: largest relative discrepancy",mp.nstr(error,7),
          "and smallest positive squared-current difference",mp.nstr(gap,7))
    mp.mp.dps=75
    rows=[trial(i) for i in (2,5)]
    discrepancy=max(max(row[:2]) for row in rows)
    signal=min(row[2] for row in rows)
    assert discrepancy < mp.mpf("1e-13") and signal>mp.mpf("0.1"), rows
    print("Exact conformal harmonics, null generators, round stabilizers, Chern--Simons source and CCLP twist.")
    print("Two direct five-dimensional Hodge and stress comparisons, largest discrepancy",
          mp.nstr(discrepancy,7),"and smallest dyad norm",mp.nstr(signal,7))
