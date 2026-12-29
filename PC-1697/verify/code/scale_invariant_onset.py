"""Independent check of the massive scale-invariant system (5.17): onset of the polar W condensate on the exact Einstein-Maxwell branch (profile a/r).
Background: beta=alpha=rho, eps^2=F(rho)=rho^2-1-a^2/rho^2+C/rho, F(rho0)=0, F'(rho0)=2, psi1=a.  Linear system for (h,H,v,e2), n=(H/rho-q p e2)/m^2."""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def bg(rho0):
    a2 = rho0**2*(1-rho0)*(1+3*rho0); C = (1+a2/rho0**2-rho0**2)*rho0; return np.sqrt(a2), C
def det(rho0, q, D):
    a, C = bg(rho0); m2 = (D-1)*(D-2); F = lambda r: r*r-1-a*a/r**2+C/r; dF = lambda r: 2*r+2*a*a/r**3-C/r**2; d2F = 2-6*a*a/rho0**4+2*C/rho0**3
    def rhs(s, y):                      # rho as a function of s: rho'=sqrt F; near the axis rho=rho0+s^2/2
        r, eps = y[0], y[1]; k = eps/r; k3 = dF(r)/2/eps; p = a/r; out = [eps, dF(r)/2]
        for i in (2, 6):
            h, H, v, e2 = y[i:i+4]; n = (H/r-q*p*e2)/m2; out += [H-k*h, -(k+k3)*H+(m2-q*q*p*p)*h, e2-k*v+q*n*p, -(k+k3)*e2-q*h*p/r+m2*v]
        return out
    s0 = 1e-4; r0 = rho0+s0**2/2; p = a/rho0; k = s0/rho0
    def start(h0, v0):                  # H=H1 s, e2=E1 s: H1*2=(m2-q^2p^2)h0, 2 E1=-q h0 p/rho0+m2 v0
        return [h0, (m2-q*q*p*p)*h0*s0/2, v0, (-q*h0*p/rho0+m2*v0)*s0/2]
    S = 7.0; o = solve_ivp(rhs, (s0, S), [r0, np.sqrt(F(r0))]+start(1, 0)+start(0, 1), method='DOP853', rtol=1e-12, atol=1e-14); y = o.y[:, -1]; r = y[0]
    # source coefficients: frame components ~ A rho^(D-3)+B rho^-D ; H=h'+h: source part H=(D-2) h ; so combination H+(D-1)h isolates A (factor 2D-3)
    f = lambda i: ((y[i+1]+(D-1)*y[i])*r**(3-D), (y[i+3]+(D-1)*y[i+2])*r**(3-D)); A = np.array([f(2), f(6)]); return np.linalg.det(A), a
if __name__ == "__main__":
    for q, D, ref in ((3., 3., .6596360), (4., 4., .6727399), (5., 5., .6765899), (5.5, 5.5, .6772357295), (6.2, 5.5, .6551433031), (5.7, 5.5, .6738862162)):
        rs = np.linspace(.9999, (3+33**.5)/12+1e-4, 60); d = [det(r, q, D)[0] for r in rs]; z = [brentq(lambda r: det(r, q, D)[0], rs[i], rs[i+1], xtol=1e-13) for i in range(59) if d[i]*d[i+1] < 0]
        print("q=%g Delta=%g: onset a = %s   (DeTurck code %.7f)" % (q, D, ["%.9f" % det(r, q, D)[1] for r in z], ref), flush=True)
