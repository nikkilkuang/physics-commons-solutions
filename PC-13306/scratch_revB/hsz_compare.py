"""Compare HSZ (1904.13380) eq. (4.3)-(4.4), with their alpha_H = 2-2*al, 2h = 1, against -i xi A(xi) of the manuscript.
HSZ symbols are coded from their (3.7), (3.10), (3.13) directly, nothing imported from the authors' scripts."""
import mpmath as mp
mp.mp.dps = 30
def hsz(xi, al, th1, th2):
    aH = 2-2*al; h = mp.mpf(1)/2
    b1 = 2*mp.sin(mp.pi*aH/2)*mp.gamma(aH-1)*abs(xi)**(1-aH)                              # (3.7)
    nu = (1-aH)/2
    b2 = 2*mp.sqrt(mp.pi)/mp.gamma(1-aH/2)*(abs(xi)/(4*h))**(-nu*(-1)) if False else None
    # (3.10): 2 sqrt(pi)/Gamma(1-aH/2) * (|xi|/(4h))^{(1-aH)/2} * K_{(1-aH)/2}(2h|xi|)
    b2 = 2*mp.sqrt(mp.pi)/mp.gamma(1-aH/2)*(abs(xi)/(4*h))**nu*mp.besselk(nu, 2*h*abs(xi))
    # direct quadrature control of b2 = int G(sqrt(z^2+(2h)^2)) e^{i xi z} dz, G(r) = r^{-(2-aH)}
    b2q = 2*mp.quadosc(lambda z:(z*z+4*h*h)**(-(2-aH)/2)*mp.cos(xi*z), [0, mp.inf], omega=xi)
    Tp, Tm = th2, -th1                                                                     # Theta_+ = th2, Theta_- = -th1 (theta_0 = 0)
    v = (Tp-Tm)/2*mp.beta(mp.mpf(1)/2, (1-aH)/2)*(2*h)**(aH-1)                              # (3.13)
    M = mp.matrix([[-1j*xi*(v+Tp*b1), -1j*xi*Tm*b2],[-1j*xi*Tp*b2, -1j*xi*(-v+Tm*b1)]])     # acts on (upper, lower)
    disc = -(abs(xi)*b1*(Tp-Tm)+2*v*abs(xi))**2-4*Tp*Tm*xi**2*b2**2                         # (4.4)
    return M, disc, b1, b2, b2q, v
def ms(xi, al, th1, th2):
    p = 2*mp.gamma(1-2*al)*mp.sin(mp.pi*al)*xi**(2*al-1)
    q = 2*mp.sqrt(mp.pi)/mp.gamma(al)*(xi/2)**(al-mp.mpf(1)/2)*mp.besselk(mp.mpf(1)/2-al, xi)
    a = mp.quad(lambda x: 2*(x**(-2*al)-(1+x*x)**(-al)), [0,1,10,1000,mp.inf])
    A = mp.matrix([[th1*p, -th2*q],[th1*q, -th2*p+(th1+th2)*a]])
    s2 = th1*th2*q**2-(th1+th2)**2*(p-a)**2/4
    return -1j*xi*A, s2, p, q, a
for al in (mp.mpf(1)/20, mp.mpf(1)/10, mp.mpf(1)/6):
    for th in ((1,1),(1,2),(3,-1)):
        for xi in (mp.mpf('0.3'), mp.mpf('1.1'), mp.mpf('2.7')):
            H, d, b1, b2, b2q, v = hsz(xi, al, *th); P, s2, p, q, a = ms(xi, al, *th)
            # their theta has the opposite sign ((-Lap)^{al/2}u = +perp-grad theta), i.e. M_HSZ(theta) = generator for -theta
            Q = mp.matrix([[P[1,1], P[1,0]],[P[0,1], P[0,0]]])         # reorder to (upper, lower)
            D = -H - Q; shift = (D[0,0]+D[1,1])/2
            err = max(abs(D[0,1]), abs(D[1,0]), abs(D[0,0]-shift), abs(D[1,1]-shift))
            print(f"al={float(al):.4f} th={th} xi={float(xi):.1f}  |b2-quad|={float(abs(b2-b2q)):.1e}  |-HSZ-(-i xi A)-shift Id|={float(err):.1e}"
                  f"  disc/(4 xi^2 s^2)-1={float(d/(4*xi**2*s2)-1):+.1e}  shift/( -i xi)={mp.nstr(shift/(-1j*xi),6)} (th1+th2)a/2={mp.nstr((th[0]+th[1])*a/2,6)}")
