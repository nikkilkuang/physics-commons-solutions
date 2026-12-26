"""Check the global AdS normalization, boost algebra and parameter exclusions."""
import sympy as sp

from indicial import eigenvalue


def check_round_boundary():
    from itertools import combinations, product

    # The Lorentzian cylinder is the product of time with a round three-sphere.
    # Compute all Weyl components in an orthonormal frame of a unit sphere.
    metric = sp.diag(-1,1,1,1)
    ricci = sp.diag(0,2,2,2)
    for i,j,k,l in product(range(4),repeat=4):
        product_metric = metric[i,k]*metric[j,l]-metric[i,l]*metric[j,k]
        riemann = product_metric if min(i,j,k,l)>0 else 0
        trace = (metric[i,k]*ricci[j,l]-metric[i,l]*ricci[j,k]
                 -metric[j,k]*ricci[i,l]+metric[j,l]*ricci[i,k])/2
        assert riemann-trace+product_metric==0

    # In a local flat conformal frame commute D_mu zeta = sigma_mu eta.
    # Keep the real Maxwell tensor and all complex derivatives of eta free.
    # SL(2,C) can take any nonzero chiral spinor to zeta=(1,0).
    sigma = [sp.eye(2), sp.Matrix([[0,1],[1,0]]),
             sp.Matrix([[0,-sp.I],[sp.I,0]]), sp.diag(1,-1)]
    zeta = sp.Matrix([1,0])
    field = sp.symbols("F:6",real=True)
    variables = sp.symbols("u:16", real=True)
    jets = [sp.Matrix([variables[4*i]+sp.I*variables[4*i+1],
                       variables[4*i+2]+sp.I*variables[4*i+3]]) for i in range(4)]
    equations=[]
    for (i,j),f in zip(combinations(range(4),2),field):
        pair=sigma[j]*jets[i]-sigma[i]*jets[j]+sp.I*f*zeta
        for v in pair:
            equations.extend([sp.re(v),sp.im(v)])
    matrix = sp.Matrix(equations).jacobian((*field,*variables))
    assert matrix.shape==(24,22) and matrix.rank()==22
    # For comparison, treat F as complex and allow its imaginary part to vary.
    # One full chirality of complex two-forms survives the same commutators.
    extra=sp.symbols("H:6",real=True)
    rows=[]
    for (i,j),f,h in zip(combinations(range(4),2),field,extra):
        pair=sigma[j]*jets[i]-sigma[i]*jets[j]+(sp.I*f-h)*zeta
        for v in pair:
            rows.extend([sp.re(v),sp.im(v)])
    enlarged=sp.Matrix(rows).jacobian((*field,*extra,*variables))
    assert enlarged.cols-enlarged.rank()==6
    print("Round Lorentzian boundary: all Weyl components vanish; flat-frame "
          "charged-twistor commutators have rank 22/22 for a real gauge field "
          "and leave three complex components when Maxwell reality is dropped.")


def check_mass_calibration():
    # ell=1. R^2=4r/(kf) is the area radius of the transverse two-sphere
    # up to its unit Hopf metric factor. T is time in the nonrotating frame.
    r,k = sp.symbols("r k", positive=True)
    h = (1-k)/12
    f = r/(r+h)
    V = r*(1+4*r)
    W = 2*r+(1-k)/2+(1-k)**2/(48*r)
    R2 = 4*(r+h)/k
    inverse_radial = r*r*(1+4*r)/(k*(r+h)**2)
    static_norm = -f*f*(1+2*W/k)**2+4*V/(k*k*f)
    mu = sp.factor(sp.limit(sp.factor(R2*(static_norm+1+R2)),r,sp.oo))
    b = sp.factor(sp.limit(sp.factor(R2*(inverse_radial-1-R2)),r,sp.oo))
    mass = sp.factor(8*(mu+b/4)) # 16 pi G M / pi^2
    charge = (1-k)*(5*k+1)/(3*sp.sqrt(3)*k*k)
    rotation = -2*(1-k)**2*(7*k+2)/(27*k**3)
    assert sp.factor(mass+2*rotation-2*sp.sqrt(3)*charge) == 0
    assert sp.factor(mass-2*(1-k)*(31*k*k+19*k+4)/(27*k**3)) == 0
    print("GR: independent vacuum-subtracted boundary stress gives 16 pi G M + 2 L_R = 2 sqrt(3) Q_R at ell=1.")


def check_horizon_expansion():
    r,k,s,ell=sp.symbols("r k s ell",positive=True)
    inv=ell**2*((1-k)/(12*r)+s/4)
    W=ell**3*(s*s*r/8+s*(1-k)/8+(1-k)**2/(48*r))
    A=sp.factor(r*(1+s*r)*inv-W**2/inv**2)
    logder=sp.diff(r*inv,r)/(r*inv)+sp.diff(A,r)/(2*A)
    assert sp.factor(sp.limit(logder,r,0)-2*s*(8*k+1)/((1-k)*(1+3*k)))==0
    print("The outward past expansion of the horizon cut has strictly the sign of the radial scale.")


def check_causal_decomposition():
    # Basis (K,l,spacelike) in a Lorentzian Killing block.
    u,b,c,d=sp.symbols("u b c d",real=True)
    G=sp.Matrix([[-u,-1,0],[-1,0,0],[0,0,1]])
    B=sp.Matrix([b,c,d])
    K=sp.Matrix([1,0,0])
    assert sp.expand((B.T*G*B)[0]-d*d-u*b*b-2*b*(B.T*G*K)[0])==0
    # In a five-dimensional orthonormal frame F^2=2(|B|^2-|E|^2).
    e,h=sp.symbols("e h",real=True)
    assert sp.expand(2*e+2*(h-e)/3-(4*e+2*h)/3)==0
    print("Temporal-slice proof: null-frame Hessian identity and Maxwell timelike Ricci signs verified.")


def check_boost():
    # Orthogonal timelike basis vectors in R^{2,4}, boosted into plane 12.
    c,s=sp.symbols("c s",real=True)
    a = sp.Matrix([c,0,s,0,0,0])
    b = sp.Matrix([0,c,0,s,0,0])
    metric = sp.diag(-1,-1,1,1,1,1)
    assert (a.T*metric*b)[0] == 0
    assert sp.expand((a.T*metric*a)[0]+c*c-s*s)==0
    wedge = a*b.T-b*a.T
    assert (wedge[0,1],wedge[2,3]) == (c*c,s*s)
    assert all(wedge[i,j]==0 for i,j in [(0,2),(1,3),(4,5)])
    print("Two orthogonal boosts mix the time charge and one axial rotation with weights cosh^2 and +/-sinh^2.")


def check_bounds():
    k,q=sp.symbols("k q",positive=True)
    g = (1-k)*(5*k+1)/k**2
    lr = -2*sp.sqrt(3)*(1-k)**2*(7*k+2)/(9*k**3)
    # Units for Q and L/ell: pi^2 ell^2/(3 sqrt(3)).
    c = 1/(2*sp.sqrt(3))
    qt = -2*q
    charge = g/q+qt
    l1=lr/q+4*q*c*qt/3
    l2=4*c*(g/q+qt/3)
    assert sp.factor(2*sp.sqrt(3)*charge-l2-4*(g-8*q*q/3)/(sp.sqrt(3)*q)) == 0
    assert sp.factor(sp.sqrt(3)*charge-l2-(g-14*q*q/3)/(sp.sqrt(3)*q)) == 0
    assert sp.factor(sp.diff(g,k)+2*(2*k+1)/k**3)==0
    assert g.subs(k,sp.Rational(2,7))==sp.Rational(85,4)
    assert sp.factor(g-sp.Rational(56,3)+(71*k*k-12*k-3)/(3*k*k))==0
    ko = 23-135*k+213*k*k-75*k**3
    hi = sp.Rational(31,100)
    assert sp.Poly(ko,k).count_roots(0,hi)==1
    assert 71*hi**2-12*hi-3>0
    for n in [1,2,3]:
        for l in range(1,n+1,2):
            E=sp.Poly(eigenvalue(n+1,l*(l+1),k),k)
            assert E.count_roots(sp.Rational(2,7),hi)==int((n,l)==(3,3))
    # n>=4, k<=31/100: X/n >= 4-5k and 3(X/n)^2>10(1+2k).
    assert 3*(4-5*hi)**2>10*(1+2*hi)
    print("Spin-independent lens bound g(k) >= 8 q^2/3; spin bound g(k) >= 14 q^2/3.")
    print("For smooth affine lens data these exclude q>=3 and leave only the first odd root for q=2.")

    # Uniform directions on a cone around the unit Hopf generator have
    # isotropic quadratic moment and a nonzero first moment.
    phi=sp.symbols("phi",real=True)
    direction=sp.Matrix([sp.sqrt(sp.Rational(2,3))*sp.cos(phi),
                         sp.sqrt(sp.Rational(2,3))*sp.sin(phi),1/sp.sqrt(3)])
    def average(expression):
        return sp.integrate(expression,(phi,0,2*sp.pi))/(2*sp.pi)
    assert direction.applyfunc(average)==sp.Matrix([0,0,1/sp.sqrt(3)])
    assert (direction*direction.T).applyfunc(average)==sp.eye(3)/3
    eta=sp.sqrt(3)/2
    h=(2*sp.sqrt(3)-4*c*(1+eta))*g-(1+eta)*lr
    right=2*(2*sp.sqrt(3)-8*c*(1+eta)/3)
    threshold=(30-12*sp.sqrt(3))*k**3+(12*sp.sqrt(3)-12)*k**2-9*k-2-sp.sqrt(3)
    assert sp.simplify(2*h-right+4*sp.sqrt(3)*threshold/(9*k**3))==0
    lo=sp.Rational(825141479803,10**12)
    hi=lo+sp.Rational(1,10**12)
    assert threshold.subs(k,lo)<0<threshold.subs(k,hi)
    # The cubic has exactly one positive root by its coefficient sign pattern.
    print("Hopf direction average yields ell E >= sqrt(3)/2 times |J1 +/- J2|.")
    print("Double spherical equal-parameter data require min(k_1,k_2) <= k_D; 0.825141479803 < k_D < 0.825141479804.")


def check_candidate_numbers():
    from mpmath import iv, mp
    # Rational bisection for the indicial root. The three-dimensional
    # determinant independently fixes the area factor in the analytic candidate.
    lo,hi=sp.Rational(2,7),sp.Rational(3,10)
    def cubic(t):
        return 23-135*t+213*t*t-75*t**3
    for _ in range(110):
        mid=(lo+hi)/2
        if cubic(mid)>0:
            lo=mid
        else:
            hi=mid
    k,z=sp.symbols("k z",positive=True)
    h=(1-k)/12
    A=(1-k)*(1+3*k)/48
    sigma=sp.Matrix([0,(1-z)/k,(1+z)/k])
    chi=sp.Matrix([0,-1/k,1/k])
    dz=sp.Matrix([1,0,0])
    ang=k*(1-z*z)
    metric=A*sigma*sigma.T+h*(dz*dz.T/ang+ang*chi*chi.T)
    assert sp.factor(metric.det()-4*h**2*A/k**4)==0
    def values(v,root):
        c=1/(2*root(3))
        g=(1-v)*(5*v+1)/v**2
        lr=-2*root(3)*(1-v)**2*(7*v+2)/(9*v**3)
        Q=g/2-4
        L1=lr/2-32*c/3
        L2=4*c*(g/2-4/root(9))
        return [Q,L1,L2,2*root(3)*Q-L1-L2,(1-v)*root((1-v)*(1+3*v))/(6*root(3)*v**2)]
    iv.dps=48
    def endpoint(x):
        return iv.mpf(int(x.p))/int(x.q)
    interval=iv.mpf([endpoint(lo).a,endpoint(hi).b])
    boxes=values(interval,iv.sqrt)
    lower=["6.482231841","-19.508591125","10.564238032","31.399462883","0.952726522"]
    upper=["6.482231842","-19.508591124","10.564238033","31.399462884","0.952726523"]
    mp.dps=56
    root=mp.findroot(cubic,(mp.mpf(".28"),mp.mpf(".29")))
    for a,x,b,y in zip(lower,boxes,upper,values(root,mp.sqrt)):
        assert iv.mpf(a)<x<iv.mpf(b) and mp.mpf(a)<y<mp.mpf(b)
    print("q=2 candidate Q, L1, L2, mass, area: all five intervals verified by rational root bisection plus interval arithmetic.")


if __name__=="__main__":
    check_round_boundary()
    check_mass_calibration()
    check_causal_decomposition()
    check_horizon_expansion()
    check_boost()
    check_bounds()
    check_candidate_numbers()
