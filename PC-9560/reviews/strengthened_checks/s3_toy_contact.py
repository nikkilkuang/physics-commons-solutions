"""Model test of Step 3 with negative scalar curvature.
Metric  g = dd^2 + h(d)^2 (drho^2 + rho^2 dphi^2),  h = w^(2/3), w'' = (3/8) kappa^2 w  =>  R = -kappa^2 exactly, S={d=0} flat, H_S = 2h'(0)/h(0) > 0.
T = minimal surface of revolution tangent to S at q=(0,0):  a real contact.  (sigma = 0, eta_0 = 0 here.)
For each rho_1 the capillary wall W starts on S at rho_1 (angle gamma_S, cos = -(1/2-eta)) and must reach T at 60 degrees -> eta(rho_1).
Computed: G(eta) = -|W| + (t-s)/2 + eta s, and tests of
   (i)   G' = s;   (ii) G'' >= x^2/Q(1),  Q(1) = kappa^2|W|/2 - int|A|^2/2 + H_S x, x = 2 pi rho_1/sin gamma_S   (4.6),(4.7) with phi=1, chi=0;
   (iii) G'' >= x^2/(H_S x + kappa^2 eta s)     (the bound used in (3f));   (iv) (4.8): |W| <= 2 eta s, t >= (1-2 eta)s.
Units: kappa = 1, H_S = eps << 1 (in the units of Prop. 4.4: kappa = H_S/eps <= 3/eps).
Then: which theta = kappa^2 A_0 is needed for this contact, compared with (h4)?"""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
k = np.sqrt(3 / 8)
def geom(eps):
    b = 3 * eps / (4 * k)
    w = lambda d: np.cosh(k * d) + b * np.sinh(k * d)
    wp = lambda d: k * (np.sinh(k * d) + b * np.cosh(k * d))
    h = lambda d: w(d) ** (2 / 3)
    Hd = lambda d: (4 / 3) * wp(d) / w(d)
    return h, Hd
def run(eps, rhomax, npts):
    h, Hd = geom(eps)
    # check R = -kappa^2: R = -2 dH/dd - H^2 - |A|^2 = -2H' - (3/2)H^2 for flat slices
    for d in (0.0, 0.3, 1.0):
        e = 1e-5; assert abs(-2 * (Hd(d + e) - Hd(d - e)) / (2 * e) - 1.5 * Hd(d) ** 2 + 1) < 1e-8
    # T: unknown (u/eps, tan alpha/eps) as functions of rho; graph equation  theta' = H cos - sin/(h rho), rho' = cos/h, d' = sin
    def rhsT(r, y):
        u, al, dt = y[0] * eps, y[1] * eps, 0
        hh = h(u); H = Hd(u)
        sin_r = np.sin(al) / (hh * r) if r > 0 else H / 2 * hh / hh
        return [hh * np.tan(al) / eps, hh / np.cos(al) * (H * np.cos(al) - sin_r) / eps,
                2 * np.pi * r * (hh ** 2 / np.cos(al) - 1) / eps]          # last: area(T) - pi rho^2, in units eps
    r0 = 1e-6
    T = solve_ivp(rhsT, (r0, rhomax), [r0 ** 2 / 4, r0 / 2, 0], rtol=1e-11, atol=1e-16, dense_output=True)
    rmax = T.t[-1]
    from scipy.interpolate import CubicSpline
    gr = np.concatenate([[0.0], np.geomspace(1e-5, rmax, 6000)]); Y = T.sol(np.maximum(gr, r0))
    U = CubicSpline(gr, np.log(np.maximum(Y[0], 1e-300) / np.maximum(gr, r0) ** 2)); AL = CubicSpline(gr, Y[1]); TA = CubicSpline(gr, Y[2])
    uT = lambda r: float(np.exp(U(r))) * r * r            # u/eps (log-spline of u/rho^2: relative accuracy also for tiny u)
    rhos = np.linspace(0.15, min(rhomax, rmax) * 0.93, npts)
    def wall(r1, eta):
        c = 0.5 - eta; ths = np.arccos(c)
        ht = max(uT(r1) * eps, 1e-300)
        # arclength in units of ht: rho = r1 + ht*a, d = ht*b
        def f(t, y):
            a, b, th, ar, A2 = y; r = r1 + ht * a; d = ht * b; hh = h(d); H = Hd(d)
            Aph = -np.sin(th) / (hh * r) + np.cos(th) * H / 2
            return [np.cos(th) / hh, np.sin(th), ht * (H * np.cos(th) - np.sin(th) / (hh * r)), 2 * np.pi * r * hh, 2 * np.pi * r * hh * 2 * Aph ** 2]
        ev = lambda t, y: y[1] - uT(min(r1 + ht * y[0], rmax)) * eps / ht
        ev.terminal = True; ev.direction = 1
        so = solve_ivp(f, (0, 50), [0, 0, ths, 0, 0], events=ev, rtol=1e-10, atol=1e-13)
        if len(so.t_events[0]) == 0: return None
        a, b, th, ar, A2 = so.y_events[0][0]
        re = r1 + ht * a; al = float(AL(re)) * eps
        return dict(res=np.cos(th - al) - 0.5, area=ar * ht, A2=A2 * ht, re=re, ht=ht, a=a)
    out = []
    for r1 in rhos:
        g = lambda eta: wall(r1, eta)['res']
        # eta ~ (u+rho u')/rho
        guess = (uT(r1) / r1 + float(AL(r1))) * eps
        lo, hi = 0.2 * guess, min(3 * guess, 0.45)
        try: eta = brentq(g, lo, hi, xtol=1e-18, rtol=1e-11)
        except Exception as ex: break
        W = wall(r1, eta); s = np.pi * r1 ** 2
        tms = np.pi * W['ht'] * W['a'] * (W['re'] + r1) + float(TA(W['re'])) * eps      # t - s
        G = -W['area'] + 0.5 * tms + eta * s
        sg = np.sqrt(1 - (0.5 - eta) ** 2); x = 2 * np.pi * r1 / sg
        Q = 0.5 * W['area'] - 0.5 * W['A2'] + eps * x
        out.append((r1, eta, s, G, x, Q, eps * x + eta * s, W['area'], tms))
    return np.array(out), T
print(' eps=H_S/kappa   checks on the family of walls')
for eps, rm in ((1e-2, 8.0), (1e-4, 14.0), (1e-9, 30.0)):
    o, T = run(eps, rm, 50)
    r1, eta, s, G, x, Q, Q3f, W, tms = o.T
    lin = eta < 0.05
    o = o[lin]; r1, eta, s, G, x, Q, Q3f, W, tms = o.T
    # derivatives with respect to eta by splines in rho
    from scipy.interpolate import CubicSpline
    e1 = CubicSpline(r1, np.log(eta)); g1 = CubicSpline(r1, np.log(np.maximum(G, 1e-300))); s1 = CubicSpline(r1, s)
    dG = g1(r1, 1) * G / (e1(r1, 1) * eta); d2G = s1(r1, 1) / (e1(r1, 1) * eta)
    sl = slice(4, -4)
    print(f'  eps={eps:.0e}: {len(r1)} walls, rho_1 in [{r1[0]:.2f},{r1[-1]:.2f}], eta in [{eta[0]:.2e},{eta[-1]:.2e}], '
          f'max|G\'/s-1|={np.max(np.abs(dG[sl]/s[sl]-1)):.1e}, min G\'\'Q(1)/x^2={np.min((d2G*Q/x**2)[sl]):.4f}, '
          f'min G\'\'Q_3f/x^2={np.min((d2G*Q3f/x**2)[sl]):.4f}, max |W|/(2 eta s)={np.max(W/(2*eta*s)):.3f}, min (t-s)/(2 eta s)={np.min(tms/(2*eta*s)):.3f}')
    # self-consistent theta: A_0 kappa^2 >= s(eta_1)/1.003, eta_1 = 1/(800 theta)
    E = lambda th: np.interp(np.log(1 / (800 * th)), np.log(eta), s) / 1.003 - th
    if E(eta[-1] and 1.0) > 0:
        th = brentq(E, 1.0, 1e4)
        A0 = th * eps ** 2 / 9
        print(f'      contact in this model needs theta=kappa^2 A_0 >= {th:.2f}, i.e. (largest H_S=3) A_0 >= {A0:.2e}; '
              f'log(1/A_0)={np.log(1/A0):.1f}  versus 80 theta^2+16.1={80*th**2+16.1:.3g};  theta/log^2(1/A_0)={th/np.log(1/A0)**2:.3f}')
