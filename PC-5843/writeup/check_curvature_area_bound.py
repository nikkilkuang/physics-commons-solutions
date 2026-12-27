"""Sharp spherical-cover area at fixed maximum of cut scalar curvature."""
from fractions import Fraction
from itertools import combinations
from math import isqrt
import mpmath as mp
import sympy as sp
from check_homogeneous_sizes import grav_polynomial, gravity_modes, matter_modes
from check_berger_metric_fiber import ricci_at_point


def variational_identities():
    p,t0,h,Y=sp.symbols('p T0 h Y',positive=True)
    alpha=7*h/18;beta=sp.Rational(1,12)
    T=t0-alpha*p-beta*p*p
    r=Y/2+6*T+7*h*p/3+p*p/2
    e0=4*t0-Y
    e=-Y+4*T+2*h*p-p*p
    disc=T*T-4*p
    assert sp.expand(r-Y/2-6*t0)==0
    assert sp.expand(e-e0-4*h*p/9+4*p*p/3)==0
    bracket=sp.cancel((t0*t0*e-e0*disc)/p)
    assert sp.factor(bracket.diff(p,2)+e0*(4*alpha*beta+6*beta*beta*p))==0
    xx=sp.Symbol('x',positive=True)
    endT=2*xx+alpha*xx*xx+beta*xx**4
    e1=e.subs({p:xx*xx,t0:endT})
    assert sp.expand(e1-(-Y+8*xx+2*h*xx**2-xx**4))==0
    assert sp.factor(e1.subs({Y:-3,h:3})-(3-xx)*(xx+1)**3)==0
    assert endT.subs({xx:3,h:3})==sp.Rational(93,4)
    assert r.subs({p:0,Y:-3,t0:sp.Rational(93,4)})==138
    r0,q=sp.symbols('r q',real=True)
    # Homogeneous area squared divided by (16 pi^2)^2.
    six=(4*q-2*r0)/q**4
    assert sp.factor(six.diff(q)-4*(2*r0-3*q)/q**5)==0
    print('Exact fixed-modulus area comparison, concavity including the double-axis limit, and the minimal transition r=138 checked.')


def original_gr_and_modes():
    ang,phi,psi,R0=sp.symbols('eta phi psi R0',positive=True)
    A=R0*R0/4; B=A*(1+3*R0*R0/4)
    metric=sp.Matrix([[A/(1-ang**2),0,0],[0,A*(1-ang**2)+B*ang**2,B*ang],[0,B*ang,B]])
    inv,ric=ricci_at_point(metric,[ang,phi,psi],{ang:sp.Rational(1,3)})
    scalar=sp.factor((inv*ric).trace())
    assert sp.factor(scalar-6/R0**2+sp.Rational(3,2))==0
    # Integral in primitive Euler ranges has angular coordinate volume 16 pi^2.
    assert sp.factor(metric.det()-A*A*B)==0
    for rad2,r,bound in [(4,0,32),(sp.Rational(4,93),138,64*sp.sqrt(6)/8649)]:
        assert sp.simplify(scalar.subs(R0,sp.sqrt(rad2))-r)==0
        assert sp.simplify((256*A*A*B).subs(R0,sp.sqrt(rad2))-bound**2)==0
    for size in (Fraction(13),Fraction(35,31)):
        # Independent of the divisor enumeration: the cap n<=c+1 in (215) is exact.
        ell=sp.Symbol('ell'); candidates=[]
        for n in range(1,size.numerator+2):
            for root in sp.Poly(grav_polynomial(sp.Rational(size),n*n,ell),ell).ground_roots():
                if root.is_Integer and root>0:
                    root=int(root)
                    candidates.append((n,root))
                    assert isqrt(1+4*root)**2 != 1+4*root
        assert gravity_modes(size)==[] and matter_modes(size)==[]
        print('Transition size',size,'two exact angular tests; positive integer gravitational roots (order, eigenvalue):',candidates)


def charge_boundary_fixture():
    h=sp.Integer(5); Y=sp.Integer(8); t0=sp.Rational(199,100); p=sp.Rational(1,10)
    T=t0-7*h*p/18-p*p/12
    e=-Y+4*T+2*h*p-p*p
    assert Y/2+6*t0==sp.Rational(797,50)
    assert 4*t0-Y<0<e and T*T>4*p
    print('An unequal-spin KLR datum with scalar values (1/2,1/2,4) has no homogeneous reference at its same maximum, r=797/50; e=',e)


def klr_area(us,L,S):
    """Original KLR area expression AreaUcubed, with the parameter change (918)."""
    b=sum(us); h=sum(1/u for u in us); M=b+L+S
    aa=S/M; bb=(S-L)/M
    k=[(3*u-b)/M for u in us]
    assert min(1-2*aa+bb+v for v in k)>0
    lamb=[(1+aa+bb+v)/(3*mp.sqrt(aa*bb)) for v in k]
    mu=[v-1 for v in lamb]
    pair=sum(x*y for x,y in combinations(mu,2))
    ratio=mp.sqrt(aa/bb)
    val=(1+sum(mu))*mp.fprod(mu)-pair**2/4-(ratio+1/ratio-2)*mp.fprod(lamb)
    assert val>0
    area=2*mp.sqrt(val)
    expected=mp.sqrt(4*M-(h-L*S)**2)/(S*(S-L))
    return area,abs(area/expected-1)


def independent_model_limits():
    mp.mp.dps=95
    one=mp.mpf(1)
    worst=mp.mpf(0)
    bound=lambda r: 36*mp.sqrt(3+2*(r+mp.mpf('1.5'))/3)/(r+mp.mpf('1.5'))**2
    def measured(r,p,us):
        nonlocal worst
        h=sum(1/u for u in us); Y=h*h-4*sum(us)
        T=(r-Y/2)/6-7*h*p/18-p*p/12
        S=(T+mp.sqrt(T*T-4*p))/2;L=p/S
        ar,dev=klr_area(us,L,S)
        worst=max(worst,dev)
        return ar
    for r,us in [(0,[one]*3),(-one/3,[one/2,one,2*one]),(138,[one]*3)]:
        for p in [one/10**k for k in (3,6,12,20)]:
            ar=measured(r,p,us)
            assert ar>bound(r)
        if us[0]==one:
            assert abs(ar/bound(r)-1)<mp.mpf('1e-16')
    last=[]
    for k in (5,12,24):
        e=mp.mpf(10)**(-k)
        edge=measured(138,9-e,[one]*3)
        collapse=measured(174,10-e,[one]*3)
        assert abs(edge-mp.sqrt(51)/27)<2*mp.sqrt(e) and collapse<mp.sqrt(e)
        # Homogeneous STU with r=16. q=8 at the zero-electric endpoint.
        q=8-e; val=q**(one/3)*(q-4)
        efield=2*(16-2*val)/3
        X=[q**(-one/3),q**(-one/3),q**(2*one/3)]
        mu=[4/((efield+val)*v) for v in X]
        pair=sum(x*y for x,y in combinations(mu,2))
        sq=(1+sum(mu))*mp.fprod(mu)-pair**2/4
        actual=2*mp.sqrt(sq)
        ref=16*mp.sqrt(efield)/(efield+val)**2
        assert abs(actual/ref-1)<mp.mpf('1e-65') and actual<mp.sqrt(e)
        last.append((k,mp.nstr(edge,9),mp.nstr(collapse,9),mp.nstr(actual,9)))
    assert worst<mp.mpf('1e-58')
    print('Original KLR area tests, largest relative discrepancy',mp.nstr(worst,8))
    print('p or q endpoint displacements 10^-k; area/pi^2 at minimal r=138,174 and STU r=16:',last)


if __name__=='__main__':
    variational_identities()
    original_gr_and_modes()
    charge_boundary_fixture()
    independent_model_limits()
