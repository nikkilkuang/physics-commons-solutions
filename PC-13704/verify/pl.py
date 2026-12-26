"""Picard-Lefschetz engine for the S^1 x S^2 lapse integral  Z = int_C dn exp(kappa F(n;u,b)).

F = i b s(n;u,b),  s = [(3u+4) u b n^4 - 8 pi i (u+1) n^3 - 6 u b n^2 + 8 pi i n - b] / [n^2 (u b n - 2 pi i)]
u = R2^2/l^2 (AdS u>0, dS u<0), b = R1/R2, kappa = R2^2/(8 G hbar).
"""
import numpy as np
PI = np.pi

class Model:
    def __init__(self, u, b):
        self.u, self.b = complex(u), float(b)
        u, b = self.u, self.b
        self.num = np.array([(3*u+4)*u*b, -8j*PI*(u+1), -6*u*b, 8j*PI, -b], dtype=complex)
        self.den = np.array([u*b, -2j*PI, 0, 0], dtype=complex)
        self.dnum, self.dden = np.polyder(self.num), np.polyder(self.den)
        self.np_ = 2j*PI/(u*b)
        # saddle polynomial: num' den - num den' = n * (quintic)
        P = np.polysub(np.polymul(self.dnum, self.den), np.polymul(self.num, self.dden))
        assert abs(P[-1]) < 1e-9*np.max(abs(P))
        P = P[:-1]
        r = np.roots(P)
        d = np.polyder(P)
        for _ in range(6):
            r = r - np.polyval(P, r)/np.polyval(d, r)
        self.P, self.saddles = P, r
    def F(self, n):
        return 1j*self.b*np.polyval(self.num, n)/np.polyval(self.den, n)
    def dF(self, n):
        D = np.polyval(self.den, n)
        return 1j*self.b*(np.polyval(self.dnum, n)*D - np.polyval(self.num, n)*np.polyval(self.dden, n))/D**2
    def d2F(self, n):
        h = 1e-5*min(abs(n), abs(n-self.np_), 1.0)
        return (self.dF(n+h)-self.dF(n-h))/(2*h)
    def horizon(self, n):
        """x = r_+/R2 of the geometry at a saddle n (from b0 at Delta=R1)."""
        u, b = self.u, self.b
        return b*(1+u*n**2)/(4j*PI*n - 2*u*b*n**2)

def flow(m, n0, direction, up, eps=2e-4, maxit=400000):
    """Follow steepest ascent (up=True) / descent from saddle n0 starting along the unit complex number `direction`.
    The curve is followed until it is really AT a singular end: |n| < eps*r0, |n-n_p| < eps*r0 or |n| > 1/eps * r1,
    or until it runs into another saddle (Stokes line).  Returns (points, (label, data))."""
    F0 = m.F(n0); sg = 1.0 if up else -1.0
    others = [s for s in m.saddles if abs(s-n0) > 1e-12]
    sc = min([abs(n0), abs(n0-m.np_)] + [abs(n0-s) for s in others])
    allr = [abs(m.np_)] + [abs(s) for s in m.saddles]
    r0, r1 = min(allr), max(allr + [1.0])
    n = n0 + 1e-3*sc*direction
    pts = [n0, n]
    def v(z):
        g = np.conj(m.dF(z)); return sg*g/abs(g)
    for it in range(maxit):
        ds = min(abs(n-s) for s in others)
        dist = min(abs(n), abs(n-m.np_), ds, abs(n-n0)+0.05*sc)
        h = 0.04*dist
        k1 = v(n); k2 = v(n+h/2*k1); k3 = v(n+h/2*k2); k4 = v(n+h*k3)
        n1 = n + h*(k1+2*k2+2*k3+k4)/6
        dimF = (m.F(n1)-F0).imag                       # project back onto Im F = const
        corr = -1j*dimF/m.dF(n1)
        if abs(corr) < 0.3*h: n1 = n1 + corr
        n = n1; pts.append(n)
        for s in others:
            if abs(n-s) < 1e-3*min(abs(s), abs(s-m.np_)):
                return np.array(pts), ('saddle', complex(s))
        if abs(n) < eps*r0: return np.array(pts), ('zero', float(np.angle(n)))
        if abs(n-m.np_) < eps*r0: return np.array(pts), ('pole', float(np.angle(n-m.np_)))
        if abs(n) > r1/eps: return np.array(pts), ('inf', float(np.angle(n)))
    return np.array(pts), ('maxit', None)

def thimbles(m, n0):
    """Return J (descent, oriented) and K (ascent, oriented so that <J,K>=+1) as arrays plus end labels."""
    a = np.angle(m.d2F(n0))
    dJ = np.exp(1j*(PI-a)/2); dK = np.exp(-1j*a/2)
    if dJ.real < 0 or (abs(dJ.real) < 1e-12 and dJ.imag < 0): dJ = -dJ
    # orientation: (dJ, dK) positively oriented
    if (np.conj(dJ)*dK).imag < 0: dK = -dK
    Jp, ep = flow(m, n0, dJ, False); Jm, em = flow(m, n0, -dJ, False)
    Kp, kp = flow(m, n0, dK, True);  Km, km = flow(m, n0, -dK, True)
    J = np.concatenate([Jm[::-1], Jp[1:]]); K = np.concatenate([Km[::-1], Kp[1:]])
    return dict(J=J, K=K, Jends=(em, ep), Kends=(km, kp), dJ=dJ)

def intersect(C, K):
    """Algebraic intersection number <C,K> of two polylines (sign +1 when (tangent C, tangent K) is positively oriented)."""
    A, B = C[:-1], C[1:]; P, Q = K[:-1], K[1:]
    tot = 0
    for a, b in zip(A, B):
        d1 = ((b-a).conjugate()*(P-a)).imag; d2 = ((b-a).conjugate()*(Q-a)).imag
        idx = np.nonzero(d1*d2 < 0)[0]
        for i in idx:
            p, q = P[i], Q[i]
            e1 = ((q-p).conjugate()*(a-p)).imag; e2 = ((q-p).conjugate()*(b-p)).imag
            if e1*e2 < 0:
                tot += 1 if ((b-a).conjugate()*(q-p)).imag > 0 else -1
    return tot

def polar_path(knots, npts=60):
    """Path through (radius, angle) knots, linear in log(radius) and angle: keeps track of winding about n=0."""
    out = []
    for (r0, t0), (r1, t1) in zip(knots[:-1], knots[1:]):
        s = np.linspace(0, 1, npts, endpoint=False)
        out.append(np.exp((1-s)*np.log(r0)+s*np.log(r1))*np.exp(1j*((1-s)*t0+s*t1)))
    out.append(np.array([knots[-1][0]*np.exp(1j*knots[-1][1])]))
    return np.concatenate(out)

def dhl_contours(u_abs, b, phi):
    """DHL contours C_R, C_L continued to u=|u| e^{i phi} (0<=phi<=pi upper path; negative phi = lower path).
    Start in the valley of n=0 along -i, end in the valley at infinity; angles measured continuously.
    At |n|=|n_p| C_R keeps angle < arg n_p  and C_L keeps angle > arg n_p - 2 pi."""
    rp = 2*PI/(u_abs*b)
    ap = PI/2 - phi                               # arg n_p, continuous
    ainf = PI/2 - np.angle(4+3*u_abs*np.exp(1j*phi)) if abs(phi) < PI else PI/2 - np.sign(phi)*(PI if 3*u_abs > 4 else 0.0)
    rs = min(rp, 1/np.sqrt(u_abs), b/(2*PI) if b < 6 else 1.0)
    a0 = -PI/2; small = 2e-3*rs; big = 1000*max(rp, 1.0, 1/np.sqrt(u_abs))
    gap = 0.9
    kR = [(small, a0), (0.6*rs, a0), (0.85*rp, ap-gap), (1.7*rp, ap-gap), (6*max(rp, rs), ainf), (big, ainf)]
    kL = [(small, a0), (0.6*rs, a0), (0.85*rp, ap-2*PI+gap), (1.7*rp, ap-2*PI+gap), (6*max(rp, rs), ainf-2*PI), (big, ainf-2*PI)]
    return polar_path(kR), polar_path(kL)
