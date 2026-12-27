"""Intrinsic Ricci isotropy at a single horizon event and its sharp axis exceptions."""
import mpmath as mp
import sympy as sp

from check_berger_metric_fiber import ricci_at_point

R = sp.Rational


def foliated_ricci():
    # A general torus metric and its independent first and second jets, with
    # the radial coefficient fixed by the unit-volume coordinate. A constant
    # angular change at this event diagonalizes the zero jet only.
    s,y,z=sp.symbols("s y z")
    a,b,c,d,e,f=sp.symbols("a b c d e f")
    p,q=sp.symbols("p q",positive=True)
    G=sp.diag(p,q)+s*sp.Matrix([[a,b],[b,c]])+s*s*sp.Matrix([[d,e],[e,f]])/2
    E=G.det()
    metric=sp.diag(1/E,1,1); metric[1:,1:]=G
    _,ric=ricci_at_point(metric,[s,y,z],{s:0})
    K=-(a*c-b*b)/4
    target=2*K*sp.diag(p,q)-p*q*sp.Matrix([[d,e],[e,f]])/2
    assert (ric[1:,1:]-target).applyfunc(sp.factor).is_zero_matrix
    assert ric[0,1]==ric[0,2]==0
    assert sp.factor(ric[0,0]*p*q-2*K-((sp.diag(1/p,1/q)*(target-2*K*sp.diag(p,q))).trace()))==0
    print("The full three-dimensional Ricci tensor yields the two orbit identities at arbitrary metric jets.")


def axis_equations():
    h,U,B,c=sp.symbols("h U B c",positive=True)
    s=sp.Symbol("s",real=True)
    H=1+h*s+U*s*s+s**3
    sigma=H**R(1,3)
    w=sp.Matrix([1+B*s,sp.sqrt(c)*s])
    G=sigma*sp.eye(2)-(w*w.T)/sigma**2
    G1=G.diff(s).subs(s,0)
    G2=G.diff(s,2).subs(s,0)
    assert (G1-sp.Matrix([[h-2*B,-sp.sqrt(c)],[-sp.sqrt(c),h/3]])).applyfunc(sp.factor).is_zero_matrix
    assert sp.factor(G2[0,0]-2*(U-2*h*h/3-B*B+4*B*h/3))==0
    assert sp.factor(G2[0,1]+2*sp.sqrt(c)*(B-2*h/3))==0
    K=c-h*(h-2*B)/3
    assert sp.factor(K+G1.det())==0
    Eobs=4*K
    div=-4*h*(h-2*B)/3
    ambient=6*K-8*c-6*B*B+2*div
    fake_x_squared=-(2*ambient+Eobs)/3
    b=sp.Symbol("b")
    F=4*b*b+R(32,9)*(1-2*b)
    assert sp.factor(fake_x_squared.subs(B,h*b)-h*h*F)==0
    assert sp.factor((ambient+10*K).subs(B,2*h/3)-8*c)==0
    assert sp.factor(Eobs.subs(B,2*h/3)-4*c-4*h*h/9)==0
    assert sp.factor(fake_x_squared.subs(B,2*h/3)-16*h*h/27)==0
    pair=b*b-4*b/3+R(2,3)
    assert sp.factor(G2[0,0].subs({B:b*h,U:h*h*pair}))==0
    # Repeated round scalar at the end of its allowed interval.
    trial=sp.Rational(1,6)**3-R(1,6)**2+pair/6-F**R(3,2)/54
    assert trial.subs(b,R(1,2))==0
    assert trial.diff(b).subs(b,R(1,2))==R(5,162)
    print("Axis isotropy, its first derivative, the sharp curvature inequality and the repeated endpoint derivative are exact.")


def formal_fixture():
    # All quantities at the second endpoint have sigma=1. Use zeta^3=840
    # throughout the exact identities. These inputs have G'' n = 0.
    v=sp.real_root(840,3)
    X=[sp.Integer(k)/v for k in (5,28,6)]
    h=sum(X); us=[1/x for x in X]; U=sum(us)
    L=15/v**2; S=728/v**2; M=1051/v**2; c=375/v**2
    B=2*h/3
    s=sp.Symbol("s")
    H=sp.prod(s+x for x in us)
    orbit=H-M*(s+B/M)**2-c/M
    assert sp.simplify(sp.expand(orbit-(s+L)*s*(s-S)))==0
    assert sp.simplify(M-c-B*B)==0 and sp.simplify(U-2*h*h/9)==0
    K=c+h*h/9
    curvature=6*K-8*c-6*B*B+8*h*h/9
    assert sp.simplify(K-544/v**2)==0 and sp.simplify(curvature+2440/v**2)==0
    spins=((S+L)/M,S/M); charges=[(3*x-U)/M for x in us]
    assert tuple(map(sp.simplify,spins))==(R(743,1051),R(728,1051))
    assert [sp.simplify(x*1051) for x in charges]==[166,-248,82]
    assert min(1-2*spins[0]+spins[1]+k for k in charges)>0
    print("Three-distinct regular KLR fixture: squared spins 743/1051 and 728/1051; both traceless Ricci and its first derivative vanish at the outer axis.")


def independent_polar_check():
    # Recompute five-dimensional curvature from the analytic primitive
    # fields at a sequence approaching the outer axis. The stress trace uses
    # the original full metric and classification's coordinate potentials.
    mp.mp.dps=85
    zeta=mp.root(840,3)
    X=[mp.mpf(k)/zeta for k in (5,28,6)]
    us=[1/x for x in X]
    h=sum(X); M=mp.mpf(1051)/zeta**2; c=mp.mpf(375)/zeta**2
    B=2*h/3; k=2*mp.sqrt(c); m=4*M
    def matrix(s):
        sig=mp.root(mp.fprod(s+u for u in us),3)
        w=s+B/M
        return mp.matrix([[m*sig-k*k/sig**2,-k*w/sig**2],
                          [-k*w/sig**2,sig/M-w*w/sig**2]])
    def data(s):
        sig=mp.root(mp.fprod(s+u for u in us),3)
        mat=matrix(s); grad=mp.det(mat)
        first=mp.matrix([[mp.diff(lambda a:matrix(a)[i,j],s) for j in range(2)] for i in range(2)])
        second=mp.matrix([[mp.diff(lambda a:matrix(a)[i,j],s,2) for j in range(2)] for i in range(2)])
        k_tor=-mp.det(first)/4
        qorb=-grad*mat**-1*second/2
        eigs=list(mp.eig(qorb,left=False,right=False))
        eigs.append(sum(eigs))
        avg=sum(eigs)/3
        tf=mp.sqrt(sum((mp.re(y)-mp.re(avg))**2 for y in eigs))
        # Independent physical trace. The scalar derivatives and the spatial
        # Maxwell vectors are contracted in the horizon metric, not using h.
        scalar=lambda a,i:mp.root(mp.fprod(a+u for u in us),3)/(a+us[i])
        stress=mp.mpf(0)
        for i,u in enumerate(us):
            xi=scalar(s,i)
            dx=mp.diff(lambda a:scalar(a,i),s)
            mag=mp.matrix([(u-B/M)/(s+u)**2,k/(s+u)**2])
            mag2=(mag.T*mat*mag)[0]
            electric=k*xi/sig**2
            stress+=(grad*dx*dx/2+(mag2-electric**2)/6)/xi**2-20/(3*xi)
        return tf,k_tor,stress
    vals=[data(-mp.mpf(10)**(-j)) for j in (8,12,16,20)]
    for i in range(1,len(vals)):
        assert abs(vals[i][0]/vals[i-1][0]*10000-1)<mp.mpf("3e-6")
    assert abs(vals[-1][1]-544/zeta**2)<mp.mpf("1e-17")
    assert abs(vals[-1][2]+2440/zeta**2)<mp.mpf("1e-17")
    print("Direct field trace and torus-plane curvature at distance-coordinate 1e-20:",
          mp.nstr(vals[-1][2],15),mp.nstr(vals[-1][1],15),
          "; norm of traceless Ricci divided by coordinate gap",mp.nstr(vals[-1][0]*10**20,12))


def physical_mimics():
    mp.mp.dps=75
    for E0,p0,bval,first_order in [(1,60,mp.mpf("0.500001"),False),
                                   (1,54,mp.mpf("0.500001"),False),
                                   (20,60,mp.mpf(2)/3,True)]:
        Z=mp.root(mp.mpf(p0)**2,3)
        b=bval
        H=mp.sqrt(Z/(4*b*b+mp.mpf(32)/9*(1-2*b)))
        pair=b*b-4*b/3+mp.mpf(2)/3
        ys=mp.polyroots([1,-1,pair,-1/H**3],maxsteps=150)
        assert min(ys)>0 and max(abs(mp.im(x)) for x in ys)==0
        xs=[H*t for t in ys]; B=b*H
        c=mp.mpf(E0)/4+H*(H-2*B)/3; M=c+B*B
        U=sum(1/x for x in xs)
        d1=H-2*B; d2=U-M
        remaining=mp.polyroots([1,d2,d1])
        assert -min(1/x for x in xs)<remaining[0]<0<remaining[1] and c>0
        K=c-H*d1/3; div=-4*H*d1/3
        ambient=6*K-8*c-6*B*B+2*div
        err=max(abs(4*K-E0),abs(ambient+(E0+3*Z)/2),
                abs(U-2*H*H/3-B*B+4*B*H/3))
        assert err<mp.mpf('1e-68')
        if first_order: assert abs(B-2*H/3)<mp.mpf('1e-68')
    print("Independent cubic reconstruction matched the two point curvatures at E=1,p=60 and at the repeated endpoint p=54, and the first derivative also at E=20,p=60.")


if __name__=="__main__":
    foliated_ricci()
    axis_equations()
    formal_fixture()
    independent_polar_check()
    physical_mimics()
