# Lemma 2, alpha=0: (b/a)' at the six zeros, sign on arcs, exactly one orbit staying in each arc for N->0,
# and every other orbit leaves U_0 in both time directions (v_0 = v* + random terms of degree 4,5)
import sys
sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng = np.random.default_rng(14)
def make(c, l, amp):
    L = sum(l)
    mons = lambda k: [(a, b) for b in range(0, 5) for a in range(0, 9) if a + 2*b == k]
    RP = [(a, b, amp*rng.uniform(-1, 1)) for k in (5, 6) for a, b in mons(k)]   # degree 4,5 in d/dx: a+2b-1
    RQ = [(a, b, amp*rng.uniform(-1, 1)) for k in (6, 7) for a, b in mons(k)]   # degree 4,5 in d/dy: a+2b-2
    def field(x, y):
        f = [y - ci*x*x for ci in c]
        pr = [f[1]*f[2], f[0]*f[2], f[0]*f[1]]
        P = sum(li*q for li, q in zip(l, pr)); Q = 2*x*sum(ci*li*q for ci, li, q in zip(c, l, pr))
        return P + sum(k*x**a*y**b for a, b, k in RP), Q + sum(k*x**a*y**b for a, b, k in RQ)
    return field, L
# coordinates: x = N sgn(cos t)|cos t|^{1/2}, y = N^2 sin t is not smooth at cos t=0; use the angle of (x|x|... ) only away from it.
# simpler: x = N X(t), y = N^2 Y(t) with (X,Y) = (cos t, sin t)/(cos^4 t + sin^2 t)^{1/4 resp. 1/2}
def pt(t, N):
    r = None
    C, S = np.cos(t), np.sin(t)
    # find s>0 with (sC, s^2 S) on N=1: s^4(C^4+S^2)=1
    s = (C**4 + S**2)**(-0.25)
    return N*s*C, N*N*s*s*S
def rates(field, t, N):
    x, y = pt(t, N); P, Q = field(x, y)
    M = (x**4 + y**2)**0.25
    Nd = (4*x**3*P + 2*y*Q)/(4*M**3)
    # t from (x,y): tan t = N^2 s^2 S/(N s C)^2 * ... : y/x^2 = S/C^2 -> h(t)=S/C^2; use u = y/N^2, w = x/N, t = angle of (w/s, u/s^2)
    # derivative of w,u:
    w, u = x/M, y/M**2
    wd = P/M - x*Nd/M**2; ud = Q/M**2 - 2*y*Nd/M**3
    e = 1e-6
    w1, u1 = pt(t+e, 1.0); w0, u0 = pt(t-e, 1.0)
    dw, du = (w1-w0)/(2*e), (u1-u0)/(2*e)
    td = (wd*dw + ud*du)/(dw*dw + du*du)
    return Nd/N**4, td/N**3
ok = True
for c, l, amp in [((0,1,3),(3,1,4),0.0), ((0,1,3),(3,1,4),0.8), ((-1,0.3,1.4),(3,1,4),0.8), ((-2,-0.5,1),(1.5,1,1.7),0.8), ((0,1,3),(4,1,3),0.8)]:
    f, L = make(c, l, amp)
    zeros = []
    for i, ci in enumerate(c):
        for sg in (1, -1):
            # t with S/C^2=ci and sign C = sg
            t0 = brentq(lambda t: np.sin(t) - ci*np.cos(t)**2, -np.pi/2+1e-9, np.pi/2-1e-9)
            zeros.append((t0 if sg > 0 else np.pi - t0, i, sg))
    g = lambda t, N: (lambda ab: ab[1]/ab[0])(rates(f, t, N))
    for t0, i, sg in zeros:
        h = 1e-4
        slope = (g(t0+h, 1e-7) - g(t0-h, 1e-7))/(2*h)
        w = 0.02
        ts = np.linspace(t0-w, t0+w, 81)
        mono = all(np.all(np.diff([g(t, N) for t in ts]) < 0) for N in (0.02, 0.01, 0.003, 0.001))
        inward = all(g(t0-w, N) > 0 > g(t0+w, N) for N in (0.02, 0.01, 0.003, 0.001))
        # orbits followed for ln N -> -infinity from N=0.01: count of starting values which stay in the arc
        s0, s1 = np.log(0.01), np.log(0.01) - 12.0
        def leave(th):
            ev = lambda s, y: w - abs(y[0]-t0); ev.terminal = True
            r = solve_ivp(lambda s, y: [g(y[0], np.exp(s))], (s0, s1), [th], events=ev, rtol=1e-10, atol=1e-13)
            return 0 if r.t[-1] <= s1 + 1e-9 else np.sign(r.y[0][-1]-t0)
        ths = np.linspace(t0-0.95*w, t0+0.95*w, 15)
        sg_list = [leave(th) for th in ths]
        changes = sum(1 for p, q in zip(sg_list, sg_list[1:]) if p*q < 0 or (p == 0) != (q == 0))
        good = abs(slope + 2*L/l[i]) < 1e-2*2*L/l[i] and mono and inward and sg_list == sorted(sg_list) and sg_list[0] < 0 < sg_list[-1]
        ok &= good
        print(c, l, amp, f'c_{i+1}{"+" if sg>0 else "-"}', f'(b/a)\'={slope:.4f}, -2L/l_i={-2*L/l[i]:.4f}', 'decreasing', mono, 'end points', inward, 'one change of side', sg_list == sorted(sg_list), 'OK' if good else 'PROBLEM')
print('ALL OK' if ok else 'PROBLEM')
