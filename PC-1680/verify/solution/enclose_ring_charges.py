"""Mass-normalized PS charges, uniqueness above the cusp, and bounds at contact."""
from fractions import Fraction as F

import mpmath as mp
import sympy as sp

from enclose_ring_12 import LEFT, RIGHT, root_interval
from enclose_ring_onset import bounds
from verify_ring_frame import bernstein, certify, coords, metric_polynomial, t, u


def observables(lam, nu):
    spin_factor = 1+lam-6*nu+lam*nu+nu**2
    scale = (1+nu+lam)/(lam*(1-nu)**4)
    return spin_factor**2*scale/8, nu*(1+nu-lam)**2*scale/2


def algebra():
    lam, nu, z = sp.symbols("lambda nu z", positive=True)
    a, b = observables(lam, nu)
    f = 1+lam-6*nu+lam*nu+nu**2
    k = 1+10*nu+nu**2-(1+nu)*lam-2*lam**2
    jac = (1+nu-lam)**2*(1+nu+lam)*f*k/(16*lam**3*(nu-1)**7)
    assert sp.factor(sp.Matrix([a, b]).jacobian((lam, nu)).det()-jac) == 0
    assert sp.factor(b.diff(lam)/b + 2/(1+nu-lam)-1/(1+nu+lam)+1/lam) == 0
    # At the positive cusp root, w=(1-nu)/(1+nu), z=lambda/(1+nu).
    w2 = (1-z)*(2*z+3)/2
    cusp_b = (2*z-1)*(1+z)**2/(4*z*(2*z+3)**2)
    assert sp.factor((1-w2)*(1-z)**2*(1+z)/(8*z*w2**2)-cusp_b) == 0
    gap = (1-z)*(34*z**2+61*z+25)/(100*z*(2*z+3)**2)
    assert sp.factor(1/sp.Integer(25)-cusp_b-gap) == 0
    derivative = 1/(z*(2*z-1))+2/((1+z)*(2*z+3))
    assert sp.factor(cusp_b.diff(z)/cusp_b-derivative) == 0
    v = sp.Symbol("v", positive=True)
    assert sp.factor(b.subs({lam: 2*v, nu:v*v})-v/(4*(1+v)**2)) == 0
    total = (1+v**2+lam)*(1+4*v+v**2+lam)**2/(8*lam*(1+v)**4)
    raw = (f+2*v*(1+nu-lam))**2*(1+nu+lam)/(8*lam*(1-nu)**4)
    assert sp.factor(raw.subs(nu,v**2)-total) == 0
    mp_gap = -lam**2-4*lam*(1+v)**2+v**4+8*v**3+18*v**2+8*v+1
    assert sp.factor((total-1)*8*lam*(1+v)**4-(1+v**2-lam)*mp_gap) == 0
    assert sp.factor(k.subs({lam:2*v,nu:v**2})-(1-v)**2*(1+v**2)) == 0
    print("PASS  spin-map Jacobian, fixed-polar monotonicity in lambda, single cusp and collapse spin sum")


def universal_region():
    ordinary = metric_polynomial().exquo(sp.Poly(1-u, coords))
    positive_scale, metric = sp.Poly(ordinary.as_expr().subs(t,t*(1+u)**2/4),coords).clear_denoms(convert=True)
    box = ((0,1),(0,1),(-1,1),(0,1))
    net = bernstein(metric,box)
    assert positive_scale > 0 and net.min() == 0 and certify(metric,box) == (1,0,0)
    print("Timelike-span certificate for 2 sqrt(t) <= 1+u, positive and zero controls",
          sum(v>0 for v in net.flat),sum(v==0 for v in net.flat))
    h = sp.Symbol("h")
    v = 1-h*(1-u)
    r, lam = u*v, u*(1+v**2)
    mp_gap = -lam**2-4*lam*(1+r)**2+r**4+8*r**3+18*r**2+8*r+1
    cusp_gap = 1+10*r**2+r**4-(1+r**2)*lam-2*lam**2
    for expr in (mp_gap,cusp_gap):
        polynomial = sp.Poly(sp.cancel(expr/(1-u)**2),u,h)
        net = bernstein(polynomial,((0,1),(0,F(1,2))))
        assert net.min()>0 and net.size == 35
    print("PASS  all 35 controls strictly positive for MP-bound and cusp factors on 2 sqrt(t) >= 1+u")


def enclosure():
    u, t = sp.symbols("u t")
    box = ((root_interval(LEFT)[0],root_interval(RIGHT)[1]),(LEFT,RIGHT))
    a, b = observables(u*(1+t),u**2*t)
    results = []
    for expr in (a,b):
        n, d = sp.cancel(expr).as_numer_denom()
        lo, hi = bounds(sp.Poly(n,u,t),box)
        dlo, dhi = bounds(sp.Poly(d,u,t),box)
        if dhi < 0:
            lo, hi, dlo, dhi = -hi, -lo, -dhi, -dlo
        assert dlo > 0 and lo > 0
        results.append((lo/dhi,hi/dlo))
    intervals = [(F("0.81993089642838"),F("0.81993089642839")),
                 (F("0.20234988420628"),F("0.20234988420629"))]
    for (lo,hi),(jl,jr) in zip(results, intervals):
        assert jl**2 < lo <= hi < jr**2
    assert intervals[1][0] > F(1,5) and sum(i[0] for i in intervals) > 1
    print("Contact spins: 0.81993089642838 < j_ring < 0.81993089642839")
    print("               0.20234988420628 < j_polar < 0.20234988420629")


def physical_seed():
    n = 32768
    displacement, error = F("0.5527931886"), F("1.4e-8")
    tlo, thi = LEFT - (displacement + error)/n, RIGHT - (displacement - error)/n
    ulo, uhi = root_interval(tlo)[0], root_interval(thi)[1]
    llo, lhi = ulo*(1+tlo), uhi*(1+thi)
    nlo, nhi = ulo**2*tlo, uhi**2*thi
    assert F("0.94583367088729") < tlo <= thi < F("0.94583367088817")
    assert F("0.521151275072") < llo <= lhi < F("0.521151275074")
    assert F("0.0678470472204") < nlo <= nhi < F("0.0678470472207")
    assert 4*nhi < llo**2 and lhi < 1+nlo
    assert 4*tlo > (1+uhi)**2
    factors = (1+llo-6*nhi+llo*nlo+nlo**2, 1+lhi-6*nlo+lhi*nhi+nhi**2)
    scales = ((1+nlo+llo)/(lhi*(1-nlo)**4), (1+nhi+lhi)/(llo*(1-nhi)**4))
    ring = (factors[0]**2*scales[0]/8, factors[1]**2*scales[1]/8)
    polar = (nlo*(1+nlo-lhi)**2*scales[0]/2, nhi*(1+nhi-llo)**2*scales[1]/2)
    assert factors[0] > 0 and 1+nlo-lhi > 0
    assert F("0.81993204468")**2 < ring[0] <= ring[1] < F("0.81993204471")**2
    assert F("0.20234927417")**2 < polar[0] <= polar[1] < F("0.20234927419")**2
    print("Finite physical seed: 0.94583367088729 < t < 0.94583367088817")
    print("0.521151275072 < lambda < 0.521151275074; 0.0678470472204 < nu < 0.0678470472207")
    print("0.81993204468 < j_ring < 0.81993204471; 0.20234927417 < j_polar < 0.20234927419")
    mp.mp.dps = 65
    tmid = mp.mpf("0.9458505407970484632061392467978846986") - mp.mpf("0.5527931886")/n
    u = mp.findroot(lambda x: mp.sqrt(tmid)*(1+x**2)-2*x*(1+tmid), mp.mpf(".27"))
    mass, spin0, spin1 = charges(u*(1+tmid), u**2*tmid, 1/u)
    normalization = mp.sqrt(27*mp.pi/(32*mass**3))
    first, second = spin0*normalization, spin1*normalization
    assert mp.mpf("0.81993204468") < first < mp.mpf("0.81993204471")
    assert mp.mpf("0.20234927417") < second < mp.mpf("0.20234927419")
    print("Independent finite PS mass and angular momenta, normalized spins",
          mp.nstr(first,17),mp.nstr(second,17))


def charges(lam, nu, k):
    # Independently use the three unscaled mass and spin formulas (G=1).
    gap = 1+nu-lam
    root = mp.sqrt((1+nu)**2-lam**2)
    mass = 3*mp.pi*k**2*lam/gap
    ring = 2*mp.pi*k**3*lam*(1+lam-6*nu+lam*nu+nu**2)*root/((1-nu)**2*gap**2)
    polar = 4*mp.pi*k**3*lam*mp.sqrt(nu)*root/((1-nu)**2*gap)
    return mass,ring,polar


def independent_test():
    mp.mp.dps = 65
    t = mp.mpf("0.9458505407970484632061392467978846986")
    u = 2*mp.sqrt(t)/(2*(1+t)+mp.sqrt(4*(1+t)**2-4*t))
    lam,nu = u*(1+t),u**2*t
    base = charges(lam,nu,1/u)
    jscale = mp.sqrt(27*mp.pi/(32*base[0]**3))
    print("Direct unscaled-charge calculation", *(mp.nstr(q*jscale,17) for q in base[1:]))
    assert all(abs((j*jscale)**2-v)<mp.mpf("1e-60")
               for j,v in zip(base[1:], observables(lam,nu)))
    # Test that the full three-dimensional local inverse recovers nearby data.
    target = [val*(1+mp.mpf(factor)*mp.mpf("1e-6")) for val,factor in zip(base,(2,-1,3))]
    def equations(lam,nu,k):
        return tuple(a/b-1 for a,b in zip(charges(lam,nu,k),target))
    fit = mp.findroot(equations, (lam,nu,1/u), tol=mp.mpf("1e-55"))
    assert 0 < 2*mp.sqrt(fit[1]) < fit[0] < 1+fit[1]
    defect = max(abs(v) for v in equations(*fit))
    assert defect < mp.mpf("1e-50")
    print("Independent three-parameter charge inverse, maximum relative residual",mp.nstr(defect,4))


if __name__ == "__main__":
    algebra()
    universal_region()
    enclosure()
    independent_test()
    physical_seed()
