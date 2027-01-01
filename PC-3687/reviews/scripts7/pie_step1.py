"""Stress test of Step 1 (|s|<=3T^.55) for very large T: zeros near the imaginary axis and in 0<Re s<=1/2 from the exact equation (M16)
C_0+C_1 w_1+C_2 w_2=0 (identity checked in pie_ident.py), b(+-s,t) by the exact series (pie_m11.py).  For every zero: f', and for |f'|>1.5 the r of (PIE).
Also: check of (M17) and of |w_1|<=C e^{-pi y/4} max(1,|w_2|)^{1/4}.    usage: pie_step1.py T seed seconds"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, math, cmath, time, random, numpy as np
import pie_scan as S
from flint import acb, arb, ctx
T, seed, sec = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); R = random.Random(seed); I = acb(0, 1); PI = acb.pi; hf = acb(1)/2; LT = math.log(T)
ctx.prec = 170
def F(a, b, c):
    s = acb(1); u = acb(1); k = 0; eps = arb(2)**(-(ctx.prec-20)); big = 0
    while True:
        r = (a+k)*(b+k)/((c+k)*(2*(k+1))); u = u*r; s = s+u; k += 1
        if k > 12 and abs(complex(r)) < .9 and abs(u) < eps: return s
def E(x): return (I*PI()*x).exp()
def parts(s, t):
    rho = S.Q(s)*S.Q(t)/S.P(s)/S.P(t); g1 = (1+t).lgamma(); l2 = acb(2).log()
    lbm = (1-s).lgamma()+g1-(1+t-s).lgamma()+s*l2; lbp = (1+s).lgamma()+g1-(1+t+s).lgamma()-s*l2
    Fm, Fp = F(-s, 1-s, 1+t-s), F(s, 1+s, 1+t+s)
    Y = ((1-s).lgamma()+(s+t/2).lgamma()-(t/2).lgamma()-lbm).exp()/Fm
    w1 = E(s/2)*rho*((1-s/2).lgamma()+(s/2+t).lgamma()-t.lgamma()-lbm).exp()/Fm; w2 = -(lbp-lbm).exp()*Fp/Fm
    C0 = (E(2*s+t)-E(-t))*(1+rho*Y)+rho*Y*(E(2*s)-1); C1 = E(s+t)-E(-t); C2 = E(2*s)-1
    return C0, C1, C2, Y, w1, w2, rho
def W(s, t):
    C0, C1, C2, Y, w1, w2, rho = parts(s, t); return C0+C1*w1+C2*w2
S.N = W
def main():
    t00 = time.time(); ymax = 3*T**.55; worst = []; nz = 0; c17 = 0; cw = 0; neg = 0; minsep = []; mxall = 0
    while time.time()-t00 < sec:
        k = R.random()
        base = T+2*math.floor(R.uniform(0, 50))
        th = R.choice([R.uniform(0, 2), 2/3+R.uniform(-.08, .08), -2/3+R.uniform(-.08, .08), 1+R.uniform(-.1, .1), R.uniform(-.06, .06)])
        t = complex(base+th, R.choice([0, 0, R.uniform(-.1, .1)]))
        yc = R.choice([R.uniform(0, 4), 10**R.uniform(.3, math.log10(ymax))]); y0 = max(-.3, yc-1.2); y1 = min(ymax, yc+1.2); a, b = -.37, .83
        # (M17)
        s = S.C(complex(R.uniform(-.3, .3), max(.5, yc))); tt = S.C(t); C0, C1, C2, Y, w1, w2, rho = parts(s, tt)
        a1 = rho*((1-s/2).lgamma()-(1-s).lgamma()).exp()*E(s/2)*(-s/2*(4*tt).log()+s*s/(8*tt)).exp(); a2 = -((1+s).lgamma()-(1-s).lgamma()-2*s*(2*tt).log()).exp(); a3 = (-s*acb(4).log()+s*s/tt).exp()
        c17 = max(c17, *[float(abs(x/y_-1)) for x, y_ in ((w1, a1), (w2, a2), (Y, a3))])
        cw = max(cw, math.exp(float(abs(w1).log())+math.pi*max(.5, yc)/4-.25*max(0, float(abs(w2).log()))))
        try:
            cnt, mx = S.boundary(t, a, b, y0, y1, .03)
            if mx > 2: continue
            Z = S.zeros(t, a, b, y0, y1, .05)
        except ArithmeticError: continue
        if len(Z) != round(cnt): neg += 1
        nz += len(Z)
        for i, z in enumerate(Z):
            if abs(z) > ymax: continue
            v = abs(S.ders(z, t)[1]); mxall = max(mxall, v)
            if v > 1.5: worst.append((v, z, t, min([abs(z-o) for o in Z if o is not z]+[9])))
    worst.sort(key=lambda q: -q[0]); out = []
    for v, z, t, d in worst[:6]+R.sample(worst[6:], min(4, len(worst[6:]))): r = S.radius(z, t); out.append((v*r**.5, v, r, z, t, d))
    out.sort(key=lambda q: -q[0])
    print('T=%.0e seed %d: %d zeros (|s| up to %.0f), windows with count mismatch: %d, %d zeros with |f\'|>1.5, max |f\'|=%.2f; (M17),(M14): max rel. dev. %.3f; max |w_1|e^{pi y/4}/max(1,|w_2|)^{1/4}=%.3f' % (T, seed, nz, ymax, neg, len(worst), mxall, c17, cw))
    for q in out[:5]: print('    |f\'|r^(1/2)=%.3f |f\'|=%.3f r=%.5f s=%.4f%+.4fi t=T+%.4f%+.4fi, distance to next zero*log T=%.2f' % (q[0], q[1], q[2], q[3].real, q[3].imag, q[4].real-T, q[4].imag, q[5]*LT))
def dbl(s, t):
    """Newton for W=W_s=0 in (s,t); returns (s*,t*,(1/2)|2W_t/W_ss|^(1/2)) = limit of |f'| r^(1/2) at the branch point"""
    h = 2.**-36; H = acb(h)
    for _ in range(40):
        a, b = S.C(s), S.C(t); f = lambda i, j: W(a+i*H, b+j*H); w0, wp, wm = f(0, 0), f(1, 0), f(-1, 0); ws = (wp-wm)/(2*H); wss = (wp-2*w0+wm)/(H*H)
        tp, tm = f(0, 1), f(0, -1); wt = (tp-tm)/(2*H); wst = (f(1, 1)-f(-1, 1)-f(1, -1)+f(-1, -1))/(4*H*H); w0, ws, wss, wt, wst = [complex(x) for x in (w0, ws, wss, wt, wst)]
        D = ws*wst-wt*wss
        if D == 0: return None
        ds = (w0*wst-wt*ws)/D; dt = (ws*ws-wss*w0)/D; m = max(abs(ds)*LT, abs(dt)); q = min(1, .15/m) if m > 0 else 1; s -= q*ds; t -= q*dt
        if m < 1e-11: return s, t, .5*abs(2*wt/wss)**.5, abs(wss), abs(wt)
    return None
def collisions():
    """branch points near the imaginary axis: start values from |2cos(pi t/2)|=4^x, x in [0,.25], y random in [0.3,3T^.55]"""
    t00 = time.time(); ymax = 3*T**.55; got = []; tried = 0
    while time.time()-t00 < sec:
        y = 10**R.uniform(-.5, math.log10(ymax)); x = R.uniform(-.02, .25); th = R.choice([1, -1])*2/math.pi*math.acos(min(1, 4**x/2)); base = T+2*R.randrange(50); tried += 1
        try: z = dbl(complex(x, y), complex(base+th, R.uniform(-.1, .1)))
        except Exception: continue
        if z is None: continue
        s, t, c, a, b = z
        if abs(t.imag) < .13 and abs(s.real) < .5 and abs(s) < ymax and all(abs(s-g[0])+abs(t-g[1]) > 1e-6 for g in got): got.append(z)
    print('T=%.0e seed %d: %d starts, %d different branch points with |Im t*|<.13, |Re s*|<.5, |s*|<3T^.55=%.0f' % (T, seed, tried, len(got), ymax))
    if got:
        got.sort(key=lambda q: -q[2]); print('    limit of |f\'| r^(1/2) at them: max %.4f, median %.4f, min %.4f;  |W_ss|/log(T)^2: %.3f..%.3f;  Re s* in [%.3f,%.3f]' % (got[0][2], got[len(got)//2][2], got[-1][2], min(g[3] for g in got)/LT**2, max(g[3] for g in got)/LT**2, min(g[0].real for g in got), max(g[0].real for g in got)))
        for s, t, c, a, b in got[:2]+got[-1:]: print('      s*=%.4f%+.4fi t*=T+%.4f%+.4fi: %.4f' % (s.real, s.imag, t.real-T, t.imag, c))
if __name__ == '__main__': (collisions if len(sys.argv) > 4 else main)()
