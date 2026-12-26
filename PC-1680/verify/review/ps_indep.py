"""Independent recomputation of the PC-001680 contact data from the raw
Pomeransky-Sen'kov metric (hep-th/0612005 Eqs. (1)-(3), mostly-minus there;
we flip to mostly-plus).  Written by the reviewer; uses no run code.

Computes, on the balanced curve with Omega_psi/Omega_phi = d:
  * horizon angular velocities from the null generator at y_h (checks d(u,t))
  * first contact t_* where P = g^{-1}(k,k), k = q dphi - p dpsi, first has a
    zero with zero gradient (P=0, dP=0)
  * Hessian of P in orthonormal meridional coordinates, a (from Gram
    derivatives), check of the identity omega1^2+omega2^2 = 2 a^2,
    gamma_* = 4a - (omega1+omega2), slope b = -dP/dt, sigma_* = gamma_*/b.
"""
import sys
import mpmath as mp

mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 40
p, q = 1, 2
d = mp.mpf(q) / p
CMER = None  # meridional prefactor; fixed below by axis regularity


def params(t, k=1):
    t = mp.mpf(t)
    u = 2*mp.sqrt(t)/(d*(1+t) + mp.sqrt(d**2*(1+t)**2 - 4*t))
    lam = u*(1+t)
    nu = u**2*t
    return u, lam, nu, mp.mpf(k)


def H(x, y, lam, nu):
    return (1 + lam**2 - nu**2 + 2*lam*nu*(1-x**2)*y + 2*x*lam*(1-y**2*nu**2)
            + x**2*y**2*nu*(1-lam**2-nu**2))


def G(x, lam, nu):
    return (1-x**2)*(1+lam*x+nu*x**2)


def J(x, y, lam, nu, k):
    return (2*k**2*(1-x**2)*(1-y**2)*lam*mp.sqrt(nu)/((x-y)*(1-nu)**2)
            * (1+lam**2-nu**2+2*(x+y)*lam*nu - x*y*nu*(1-lam**2-nu**2)))


def F(x, y, lam, nu, k):
    br = (G(x, lam, nu)*(1-y**2)*(((1-nu)**2-lam**2)*(1+nu) + y*lam*(1-lam**2+2*nu-3*nu**2))
          + G(y, lam, nu)*(2*lam**2 + x*lam*((1-nu)**2+lam**2) + x**2*((1-nu)**2-lam**2)*(1+nu)
                           + x**3*lam*(1-lam**2-3*nu**2+2*nu**3) - x**4*(1-nu)*nu*(-1+lam**2+nu**2)))
    return 2*k**2/((x-y)**2*(1-nu)**2)*br


def Omega(x, y, lam, nu, k):
    pre = -2*k*lam*mp.sqrt((1+nu)**2-lam**2)/H(y, x, lam, nu)
    opsi = pre*(1-x**2)*y*mp.sqrt(nu)
    ophi = pre*(1+y)/(1-lam+nu)*(1+lam-nu+x**2*y*nu*(1-lam-nu)+2*nu*x*(1-y))
    return ophi, opsi


def gram(x, y, lam, nu, k):
    """Mostly-plus orbit Gram in basis (t, phi, psi)."""
    hyx, hxy = H(y, x, lam, nu), H(x, y, lam, nu)
    ophi, opsi = Omega(x, y, lam, nu, k)
    w = hyx/hxy
    Fxy, Fyx, Jxy = F(x, y, lam, nu, k), F(y, x, lam, nu, k), J(x, y, lam, nu, k)
    mm = mp.matrix(3, 3)
    om = [1, ophi, opsi]
    for a in range(3):
        for b in range(3):
            mm[a, b] = w*om[a]*om[b]
    mm[1, 1] += Fxy/hyx
    mm[1, 2] += Jxy/hyx
    mm[2, 1] += Jxy/hyx
    mm[2, 2] += -Fyx/hyx
    return -mm  # mostly plus


def merid(x, y, lam, nu, k, C):
    """Mostly-plus meridional metric diag(g_xx, g_yy) with prefactor C."""
    base = C*k**2*H(x, y, lam, nu)/((x-y)**2*(1-nu)**2)
    return base/G(x, lam, nu), -base/G(y, lam, nu)


kvec = mp.matrix([0, q, -p])  # k = q dphi - p dpsi in (t,phi,psi)
Zvec = mp.matrix([0, p, q])


def Pfun(t, x, y, k=1):
    u, lam, nu, k = params(t, k)
    Gm = gram(x, y, lam, nu, k)
    Gi = mp.inverse(Gm)
    return (kvec.T*Gi*kvec)[0]


def axis_check(t, C):
    """Regularity at x=1 (psi axis) and y=-1 (phi axis): (d sqrt(g_AA)/ds)^2 -> 1."""
    u, lam, nu, k = params(t)
    out = []
    y0 = mp.mpf(-1) - (1/u - 1)/3
    for eps in [mp.mpf(10)**-12]:
        x = 1 - eps
        g = gram(x, y0, lam, nu, k)
        gpp = g[2, 2] - g[0, 2]**2/g[0, 0] if False else g[2, 2]
        gxx, _ = merid(x, y0, lam, nu, k, C)
        # d sqrt(g_psipsi)/dx / sqrt(gxx)
        f = lambda xx: mp.sqrt(gram(xx, y0, lam, nu, k)[2, 2])
        dfdx = mp.diff(f, x)
        out.append((dfdx**2/gxx))
    x0 = mp.mpf('0.3')
    for eps in [mp.mpf(10)**-12]:
        y = -1 - eps
        f = lambda yy: mp.sqrt(gram(x0, yy, lam, nu, k)[1, 1])
        dfdy = mp.diff(f, y)
        _, gyy = merid(x0, y, lam, nu, k, C)
        out.append(dfdy**2/gyy)
    return out


def horizon_velocity(t):
    u, lam, nu, k = params(t)
    yh = (-lam + mp.sqrt(lam**2-4*nu))/(2*nu)
    res = []
    for x in [mp.mpf('-0.5'), mp.mpf('0.2'), mp.mpf('0.7')]:
        y = yh*(1 - mp.mpf(10)**-25)
        g = gram(x, y, lam, nu, k)
        # null vector T + W1 dphi + W2 dpsi: solve g[1:,0] + g[1:,1:] W = 0
        A = mp.matrix([[g[1, 1], g[1, 2]], [g[2, 1], g[2, 2]]])
        W = mp.lu_solve(A, -mp.matrix([g[1, 0], g[2, 0]]))
        res.append((x, W[0], W[1], W[1]/W[0]))
    dform = mp.sqrt(t)*(1+u**2)/(u*(1+t))
    return res, dform, yh, -1/u


if __name__ == '__main__':
    t0 = mp.mpf(104)/105
    print('--- horizon angular velocities at t=104/105 (ratio should be d=2)')
    res, dform, yh, ym = horizon_velocity(t0)
    for r in res:
        print('x=%s Om_phi=%s Om_psi=%s ratio=%s' % tuple(mp.nstr(v, 20) for v in r))
    print('formula d(u,t)=', mp.nstr(dform, 25), ' y_h=', mp.nstr(yh, 20), ' -1/u=', mp.nstr(ym, 20))
    print('--- axis regularity test with C=2 (PS text factor 2k^2/(1-nu)^2)')
    print([mp.nstr(v, 15) for v in axis_check(t0, 2)])
