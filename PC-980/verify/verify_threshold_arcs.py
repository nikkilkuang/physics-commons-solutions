"""Recover a manufactured field from two independently posed forced problems.

The regular horizon value is free in each inverse. The outer part of the
manufactured field is a nonzero recessive wave, so changing the infinity
boundary condition changes the answer. All logarithms of signed end variables
are principal on the upper half-plane.
"""
import mpmath as mp
import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from scipy.special import roots_laguerre

from verify_scattering import angular_matrix
from verify_fixed_source import cutoff_jets


INNER = Polynomial([1+.3j, -.44+.16j, .31-.22j, -.09+.08j])
JOIN = 4.8  # cutoff changes on [JOIN/4, JOIN/2]
COLLAR = .64
OBS = .91


def integrate(rhs, x0, x1, data, dense=False):
    shot = solve_ivp(rhs, (np.log(x0), np.log(x1)), np.asarray(data, complex),
                     method='DOP853', rtol=7e-12, atol=2e-14, dense_output=dense)
    if not shot.success:
        raise ArithmeticError(shot.message)
    return shot.sol if dense else shot.y[:, -1]


def angular(m, ell, s, z, size, use_quadrature):
    vals = eigvals(angular_matrix(m, z, s, size, use_quadrature))
    vals = vals[np.argsort(vals.real)]
    j = ell-max(abs(m), abs(s))
    # Only the isolated continuation of a low real eigenvalue is used here.
    assert np.min(abs(np.delete(vals.real, j)-vals[j].real)) > 1
    return vals[j]


def coefficients(s, z, d, lam):
    h = .5-s
    return h-2j*z, h*h-4j*z*h+2*z*d-lam, 2*z*(2*z+1j*s)


def polynomial_source(v, s, z, d, lam):
    p, c, b = coefficients(s, z, d, lam)
    x = Polynomial([0.,1.])
    return x*x*v.deriv(2)+((1+2*p)*x-2j*d)*v.deriv()+(c+b*x+z*z*x*x)*v


def signed_terms(e, s, z, d, lam, t, n):
    """Three-term correction to exp(i(t+b log(t)-D/t)) t^gamma."""
    D, b, gamma = z*d, 2*z, -.5-e*s
    a = [1.+0j]
    for j in range(n):
        val = ((gamma-j)**2-lam+2j*b*(gamma-j))*a[j]
        if j:
            val += 2j*D*(2*gamma-j+1)*a[j-1]/t
        a.append(val/(2j*(j+1)*t))
    return a


def reference_outer(s, z, d, lam):
    """Compute a radiative profile on the joining interval in a slow gauge."""
    D, b = z*d, 2*z
    nu = 1j*b-.5-s
    xmax = (85.+2*abs(lam))/abs(z)
    t = z*xmax
    a = [1.+0j]
    for j in range(22):
        val = ((nu-j)**2+b*b+2*D-lam)*a[j]
        if j:
            val += 2*D*(b-1j*s)*a[j-1]/t
        if j >= 2:
            val += D*D*a[j-2]/t**2
        a.append(val/(2j*(j+1)*t))
    def rhs(y, v):
        x = np.exp(y)
        residual = nu*nu+b*b+2*D-lam+2*(b-1j*s)*d/x+(d/x)**2
        return v[1], -2*(nu+1j*z*x)*v[1]-residual*v[0]
    sol = integrate(rhs, xmax, JOIN/4*.99,
                    [sum(a),-sum(j*v for j,v in enumerate(a))], dense=True)
    def wave(x):
        t = z*x
        f, df = sol(np.log(x))
        return np.exp(1j*t+nu*np.log(t))*np.array([f,df+(1j*t+nu)*f])
    normalization = np.linalg.norm(wave(1.6))
    return lambda x: wave(x)/normalization


class Manufactured:
    def __init__(self, s, m, ell, z):
        self.s, self.z, self.d = s, z, 2*z-m
        self.lam = angular(m, ell, s, z, 25, True)
        self.p = .5-s-2j*z
        self.g = polynomial_source(INNER, s, z, self.d, self.lam)
        self.out = reference_outer(s, z, self.d, self.lam)

    def pref(self, x):
        return np.exp(self.p*np.log(x)+1j*self.d/x)

    def raw(self, x):
        """Source g in the regular equation; the source of (31) is P*g."""
        if x <= JOIN/4:
            return self.g(x)
        if x >= JOIN/2:
            return 0j
        q, qr, qrr = cutoff_jets(x, JOIN)
        qy, qyy = x*qr, x*x*qrr+x*qr
        reg = (q*self.g(x)+2*qy*x*INNER.deriv()(x)
               +(qyy+2*self.p*qy-2j*self.d*qr)*INNER(x))
        h, dh = self.out(x)
        return reg-(qyy*h+2*qy*dh)/self.pref(x)

    def exact(self, x):
        if x >= JOIN/2:
            return self.out(x)
        assert x < JOIN/4
        v = INNER(x)
        return self.pref(x)*np.array([v, x*INNER.deriv()(x)+(self.p-1j*self.d/x)*v])


def regular_start(x, s, z, d, lam, src, free):
    p, c, b = coefficients(s, z, d, lam)
    a = [complex(free)]
    for j in range(19):
        val = (j*j+2*p*j+c)*a[j]
        if j:
            val += b*x*a[j-1]
        if j >= 2:
            val += (z*x)**2*a[j-2]
        if j < len(src):
            val -= src[j]*x**j
        a.append(x*val/(2j*d*(j+1)))
    return np.array([sum(a), sum(j*v for j,v in enumerate(a))])


def shooting(case, lam, xobs, wrong_outer=False):
    """Propagate affine lines of allowed data in the original regular equation."""
    s, z, d, p = case.s, case.z, case.d, case.p
    _, c, b = coefficients(s,z,d,lam)
    ts = 66.+3*abs(lam)
    xmin, xmax, edge = abs(d)/ts, ts/abs(z), JOIN/2
    def transport(start, end, hom, part):
        steps = max(1, int(np.ceil(abs(np.log(end/start))/.55)))
        cuts = np.geomspace(start,end,steps+1)
        def rhs(y, u):
            x = np.exp(y)
            a1, a0 = 2*p-2j*d/x, c+b*x+(z*x)**2
            return u[1], -a1*u[1]-a0*u[0], u[3], -a1*u[3]-a0*u[2]+case.raw(x)
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            val = integrate(rhs,lo,hi,np.r_[hom,part])
            hom, part = val[:2], val[2:]
            hom /= np.linalg.norm(hom)
            part -= hom*np.vdot(hom,part)
        return hom, part
    left, lp = transport(xmin,xobs,
                         regular_start(xmin,s,z,d,lam,[],1),
                         regular_start(xmin,s,z,d,lam,case.g.coef,0))
    if wrong_outer:
        right = np.array([0,1.+0j])
    else:
        # Integrate the original R equation from the outgoing condition at
        # infinity. The regular coordinates are used only inside the source.
        t = z*xmax
        terms = signed_terms(1,s,z,d,lam,t,19)
        value = sum(terms)
        du = ((1j*(t+2*z+d/xmax)-.5-s)*value
              -sum(j*v for j,v in enumerate(terms)))
        mu = s+.5
        def raw_r(y, v):
            x = np.exp(y)
            K = z*x*x+2*z*x+d
            potential = (K/x)**2-2j*s*K/x+4j*s*z*(1+x)-lam+mu*mu
            return v[1], -2*mu*v[1]-potential*v[0]
        rr, dr = integrate(raw_r,xmax,edge,[value,du-mu*value])
        right = np.array([rr, dr+(mu-p+1j*d/edge)*rr])
        right /= np.linalg.norm(right)
    right, rp = transport(edge,xobs,right,np.zeros(2,complex))
    a = np.linalg.solve(np.column_stack([left,-right]),rp-lp)[0]
    v,dv = lp+a*left
    return case.pref(xobs)*np.array([v,dv+(p-1j*d/xobs)*v])


def green(case, lam, xobs, end_scale=49.):
    """Integrate ordered Green moments with the holomorphic two-row subtraction."""
    s, z, d, p = case.s, case.z, case.d, case.p
    _, c, b = coefficients(s,z,d,lam)
    if s == 1:
        matrix = np.array([[c,-2j*d],[b,1+2*p+c]])
        a, a1 = np.linalg.solve(matrix,case.g.coef[:2])
        lin = Polynomial([a,a1])
        gpart = polynomial_source(lin,s,z,d,lam)
        inner = case.g-gpart
        assert np.linalg.norm(inner.coef[:2]) < 3e-13
        inner.coef[:2] = 0
    else:
        inner = case.g
    def residual(x):
        if x <= COLLAR/4:
            return inner(x)
        g = case.raw(x)
        if s == 1 and x < COLLAR/2:
            q, qr, qrr = cutoff_jets(x,COLLAR)
            qy, qyy = x*qr, x*x*qrr+x*qr
            g -= (q*gpart(x)+2*qy*x*a1+(qyy+2*p*qy-2j*d*qr)*lin(x))
        return g

    def end(e):
        ts = end_scale+2*abs(lam)
        x0 = abs(d)/ts if e == -1 else ts/abs(z)
        t0 = d/x0 if e == -1 else z*x0
        gamma = -.5-e*s
        terms = signed_terms(e,s,z,d,lam,t0,18)
        val = sum(terms)
        dy = e*((gamma+1j*(t0+2*z+z*d/t0))*val-sum(j*v for j,v in enumerate(terms)))
        integral = 0j
        if e == -1:
            # The missing y-tail is integral_(t0)^infty H(t)G(d/t)dt/t.
            # Integrate its end expansion up the ray t=t0+iq/2. The included
            # exp(-q) is the Gauss-Laguerre weight. No forced Taylor data enter.
            nodes, weights = roots_laguerre(32)
            for q,weight in zip(nodes,weights):
                t = t0+.5j*q
                x = d/t
                amp = (np.exp(1j*t0+(2j*z+gamma)*np.log(t/t0)
                              -1j*z*d*(1/t-1/t0)+p*np.log(x)))
                amp *= sum(signed_terms(e,s,z,d,lam,t,18))*inner(x)*.5j/t
                integral += weight*amp
        def rhs(y, u):
            x = np.exp(y)
            k = z*x+2*z+d/x
            return u[1], (lam-k*k-2j*s*(z*x-d/x))*u[0], -e*u[0]*case.pref(x)*residual(x)
        bounds = [x0]+sorted([x for x in (COLLAR/4,COLLAR/2,JOIN/4,JOIN/2)
                              if min(x0,xobs)<x<max(x0,xobs)],reverse=(e==1))+[xobs]
        state = np.array([val,dy,integral])
        for lo,hi in zip(bounds[:-1],bounds[1:]):
            state = integrate(rhs,lo,hi,state)
            state /= np.linalg.norm(state[:2])
        return state
    left,right = end(-1),end(1)
    W = left[0]*right[1]-left[1]*right[0]
    return (right[:2]*left[2]+left[:2]*right[2])/W


def check_double_root():
    """Compare the complex ordered kernel to its critical Whittaker expansion."""
    import mpmath as mp
    mp.mp.dps = 50
    s, m = 1, 1
    left_x, right_x = .82, 1.43

    def whittaker_end(e):
        kappa = 1j*m-e*s
        a = .5-kappa
        dlog = -mp.power(-2j,.5-kappa)/mp.gamma(a)
        constant = mp.log(-2j)+mp.digamma(a)+2*mp.euler
        return dlog, constant
    dl, cl = whittaker_end(-1)
    dr, cr = whittaker_end(1)
    kappa = 1j*m-s

    def phi(x):
        t = mp.mpf(x)/2
        return mp.exp(1j*t)*mp.hyp1f1(.5-kappa,1,-2j*t)
    def H(x):
        t = mp.mpf(x)/2
        return mp.power(-2j,-kappa)*mp.whitw(kappa,0,-2j*t)/mp.sqrt(t)
    limit = complex(phi(left_x)*H(right_x)/dr)
    correction = complex(-H(left_x)*H(right_x)/(dr*dr))

    def column(e, z, d, match):
        size = 57.+(4 if e==1 else 0)
        start = size/abs(z) if e==1 else abs(d)/size
        t = z*start if e==1 else d/start
        gamma = -.5-e*s
        terms = signed_terms(e,s,z,d,1.,t,22)
        value = sum(terms)
        norm = np.exp(1j*(t+2*z*np.log(t)-z*d/t)+gamma*np.log(t))
        derivative = e*((gamma+1j*(t+2*z+z*d/t))*value-sum(j*a for j,a in enumerate(terms)))
        def rhs(y, u):
            x = np.exp(y)
            plus, minus = z*x+d/x, z*x-d/x
            # b^2-1 = d*(2+d) since m=1 and b=1+d. This form retains
            # the signed detuning even below one ulp of the real frequency.
            V = d*(2+d)+plus*(4*z+plus)+2j*s*minus
            return u[1], -V*u[0]
        return norm*integrate(rhs,start,match,[value,derivative])

    for power,angle in ((5,21),(14,93),(32,167),(64,28)):
        d = 10.**(-power)*np.exp(1j*np.deg2rad(angle))
        z = (m+d)/2
        middle = np.sqrt(abs(d)/abs(z))
        left = column(-1,z,d,middle)
        right = column(1,z,d,middle)
        W = left[0]*right[1]-left[1]*right[0]
        pair = column(-1,z,d,left_x)[0]*column(1,z,d,right_x)[0]/W
        denominator = np.log(d)+np.log(z)+complex(cl+cr)
        error_W = abs(W/complex(dl*dr)-denominator)
        error_K = abs(pair-limit-correction/denominator)
        print(f'Critical radial model |d|=1e-{power}, arg(d)={angle}, '
              f'|W/(dL dR)-asymptotic|={error_W:.3e}, |K-limit|={abs(pair-limit):.3e}, '
              f'two-term kernel error={error_K:.3e}',flush=True)
        if power >= 14:
            assert error_W < 4e-6 and error_K < 2e-7
        if power == 64:
            assert abs((pair-limit)*denominator-correction) < 2e-7


def sector_gap():
    """Destructive interference in the two leading Whittaker products."""
    worst = mp.mpf(0)
    count = 0
    with mp.workdps(85):
        for m, index in ((1,"1e-12"), (1,"0.38"), (4,"2.2"), (17,"14")):
            nu = mp.mpf(index)
            for s in (-1, 1):
                left = 1j*m+s
                right = 1j*m-s
                def coefficient(kappa, sign):
                    t = sign*1j*nu
                    return ((-2*mp.j)**(mp.mpf(".5")+t-kappa)*mp.gamma(-2*t)
                            /mp.gamma(mp.mpf(".5")-t-kappa))
                ap = coefficient(left,1)*coefficient(right,1)
                bp = coefficient(left,-1)*coefficient(right,-1)
                log_radius = (mp.arg(bp/ap)-20*mp.pi)/(2*nu)
                for idx in range(5):
                    angle = mp.pi*idx/4
                    power = mp.exp(mp.j*nu*(log_radius+mp.j*angle))
                    observed = abs(2*mp.j*nu*(ap*power-bp/power))
                    swing = (mp.pi-angle)*nu
                    closed = 2*mp.exp(-mp.pi*m)*(
                        mp.exp(swing)*mp.cosh(mp.pi*(m+nu))
                        -mp.exp(-swing)*mp.cosh(mp.pi*(m-nu)))/mp.sinh(2*mp.pi*nu)
                    floor = -mp.expm1(-2*mp.pi*m)/mp.cosh(mp.pi*nu)
                    error = abs(observed/closed-1)
                    if idx == 4:
                        error = max(error,abs(observed/floor-1))
                    assert observed/floor >= 1-mp.mpf('1e-65')
                    worst = max(worst,error)
                    count += 1
    print(f"{count} upper-sector Whittaker cancellations, largest relative gap discrepancy "
          f"{float(worst):.3e}")
    assert worst < mp.mpf('1e-65')


def main():
    # A complex principal index, a real supplementary index, a separate zero,
    # and the m=0 common zero; plus a negative synchronous frequency.
    arcs = ((1,1,.5),(1,2,.5),(1,1,0.),(0,1,0.),(-1,1,-.5))
    samples = ((.018,19),(.003,90),(.00035,163))
    maxima = np.zeros(3)
    for m,ell,center in arcs:
        for s in (-1,1):
            worst = np.zeros(3)
            for radius,angle in samples:
                z = center+radius*np.exp(1j*np.deg2rad(angle))
                case = Manufactured(s,m,ell,z)
                lam = angular(m,ell,s,z,21,False)
                assert abs(lam-case.lam) < 2e-12
                for x in (OBS,2.55):
                    ref = case.exact(x)
                    direct = shooting(case,lam,x)
                    ordered = green(case,case.lam,x)
                    scale = 1+np.linalg.norm(ref)
                    diffs = np.array([np.linalg.norm(direct-ref),np.linalg.norm(ordered-ref),
                                      np.linalg.norm(direct-ordered)])/scale
                    worst = np.maximum(worst,diffs)
                if s==1 and m==1 and ell==1 and center==.5 and angle==90:
                    defective = shooting(case,lam,OBS,wrong_outer=True)
                    change = np.linalg.norm(defective-case.exact(OBS))
                    print(f'Dirichlet substitution at x=2.4 changes the interior pair by {change:.7g}.')
                    assert change>.01
                    refined = green(case,case.lam,OBS,65.)
                    standard = green(case,case.lam,OBS)
                    discrepancy = np.linalg.norm(refined-standard)/(1+np.linalg.norm(refined))
                    print(f'Changing the Green end section changes the interior pair by {discrepancy:.3e} scaled.')
                    assert discrepancy < 1e-8
            maxima = np.maximum(maxima,worst)
            print(f'm={m:+}, ell={ell}, center={center:g}, spin={s:+}, '
                  f'maximum scaled (shoot, Green, cross) discrepancies {worst}',flush=True)
    print('All arc comparisons:',maxima)
    assert np.max(maxima) < 2e-8
    check_double_root()
    sector_gap()


if __name__ == '__main__':
    main()
