"""Compare the full radial inverse to the proved Whittaker limits.

The constants use high-precision closed forms. The finite-detuning modes
use an angular Galerkin matrix and numerical integration of the original
radial equation. The zero-index case is a radial model check.
"""
import mpmath as mp
import numpy as np

from verify_scattering import angular_L2, jost


def leading_wronskian(m, ell, w, h, spin, endpoint, forced_index=None):
    bstar = 0 if endpoint == 'zero' else m
    angular = ((ell+.5)**2 if endpoint == 'zero'
               else angular_L2(m, ell, m/2, spin, 35, False))
    mu = mp.sqrt(angular-bstar**2) if forced_index is None else forced_index
    epsilon = mp.mpf(w)*abs(h)
    factors = []
    for end in (-1, 1):
        phase = end
        p = -int(np.sign(h)) if end == -1 else 1
        kappa = 1j*bstar-phase*spin
        z = mp.mpc(0, -2*p)
        if mu == 0:
            d = -z**(.5-kappa)/mp.gamma(.5-kappa)
            a = d*(mp.log(z)+mp.digamma(.5-kappa)+2*mp.euler)
            factors.append((a, d))
        elif mp.im(mu):
            first = z**(.5+mu-kappa)*mp.gamma(-2*mu)/mp.gamma(.5-mu-kappa)
            second = z**(.5-mu-kappa)*mp.gamma(2*mu)/mp.gamma(.5+mu-kappa)
            factors.append((first, second))
        else:
            factors.append(z**(.5-mu-kappa)*mp.gamma(2*mu)/mp.gamma(.5+mu-kappa))
    left, right = factors
    if mu == 0:
        return left[1]*right[1]*mp.log(epsilon)+left[0]*right[1]+left[1]*right[0]
    if mp.im(mu):
        return 2*mu*(left[0]*right[0]*epsilon**mu-left[1]*right[1]*epsilon**(-mu))
    return -2*mu*left*right*epsilon**(-mu)


def finite_wronskian(m, ell, w, h, spin, forced_index=None):
    L2 = (angular_L2(m, ell, w, spin, 32, True)
          if forced_index is None else m*m+float(forced_index)**2)
    match = .5*np.log(abs(h)/w)
    columns = [jost(m, None, spin, e, e, L2, True, match, 5., 16,
                    frequency_pair=(w,h)) for e in (-1,1)]
    left, right = columns
    return left[0]*right[1]-left[1]*right[0]


def green_outside_band(m, ell, w, raw):
    h = m-2*w
    L2 = angular_L2(m,ell,w,-1,50 if raw else 61,quadrature=not raw)
    x = 1.3
    y = np.log(x)
    cols = [jost(m, None, s, e, e, L2, raw, y, 5. if raw else 4.,
                 16 if raw else 12, frequency_pair=(w,h))
            for e,s in [(-1,-1),(1,-1 if raw else 1)]]
    left, right = cols
    if not raw:
        k = w*x+2*w-h/x
        slope = w*x+h/x
        c = L2-.25-2*k*k
        right = -.25*np.array([(c-1j*slope)*right[0]+2j*k*right[1],
                               -1j*(k-2*w+2*k*(k*k-L2))*right[0]
                               +(c+1j*slope)*right[1]])
    return 1/(right[1]/right[0]-left[1]/left[0]), L2


def main():
    mp.mp.dps = 42
    cases = [('sync below, oscillatory',1,1,-1,'sync',-1,None),
             ('sync above, oscillatory',1,1,1,'sync',1,None),
             ('sync below, real index',1,2,1,'sync',-1,None),
             ('sync above, real index',1,2,-1,'sync',1,None),
             ('zero, aligned',2,2,1,'zero',1,None),
             ('zero, counterrotating',-1,2,-1,'zero',1,None),
             ('common zero, axisymmetric',0,1,-1,'zero',1,None),
             ('sync, double root model',1,1,-1,'sync',-1,0)]
    for name,m,ell,spin,endpoint,side,forced in cases:
        errors = []
        for detuning in (1.e-4,1.e-7,1.e-10):
            if endpoint == 'sync':
                w = m/2+side*detuning
                h = -2*side*detuning
            else:
                w = detuning
                h = m-2*w
            exact = finite_wronskian(m,ell,w,h,spin,forced)
            leading = leading_wronskian(m,ell,w,h,spin,endpoint,forced)
            errors.append(float(abs(abs(exact)/abs(leading)-1)))
        print(f'{name:29s} relative errors at 1e-4, 1e-7, 1e-10: '
              + ' '.join(f'{err:.3e}' for err in errors))
        assert errors[-1]<2e-5 and errors[-1]<.01*errors[0]

    for m,ell,w in [(-3,4,1.), (2,6,7.), (1,1,10.), (0,4,2.)]:
        g1, L2 = green_outside_band(m,ell,w,False)
        g2, _ = green_outside_band(m,ell,w,True)
        print(f'm={m:2d}, ell={ell}, w={w:4.1f}, L^2={L2: .7f}, '
              f'|G|={abs(g1):.9f}, independent discrepancy={abs(g1-g2):.3e}')
        assert abs(g1-g2)<2e-7


if __name__ == '__main__':
    main()
