"""T8: normalised errors of (2.3),(2.4),(2.5),(2.10), maximised over complex t near -1/2 and over |Im s|<=2.
   They must stay bounded when Re s (resp. -Re t) grows; uniformity in t near -1/2 is what (E3), Step 3, Step 4 need."""
import random, math, cmath
from flint import acb, arb, ctx
from nz import NA, NB, NI
random.seed(5); ctx.prec = 150
pi = arb.pi()
def f(z): return complex(z)
print('(2.4),(2.5),(2.10): max over 40 random (t, Im s, frac Re s);  t in {|t+1/2|<=0.3} complex')
for X in (15, 30, 60, 120, 240, 480):
    e1 = e2 = e3 = e4 = 0
    for _ in range(40):
        t = -0.5 + cmath.rect(0.3*random.random()**0.5, 2*math.pi*random.random()); 
        s = complex(X + random.random(), random.uniform(-2, 2))
        S, T = acb(s.real, s.imag), acb(t.real, t.imag); w = S + T
        rg = w.rgamma()*pi
        a = NA(S, T)*rg; b = NB(S, T)*rg
        lead = (acb(3)/4)**T*(w*pi).sin()
        e1 = max(e1, abs(f((a - lead)*S))); e2 = max(e2, abs(f((b + lead/S)*S*S)))
        ww = f(w)
        if abs(ww - round(ww.real)) >= 0.125: e3 = max(e3, abs(f((b/a + 1/S)*S*S)))
        tau = T + arb(1)/2
        n = NI(S, T)*rg/((S + arb(1)/2)*tau)
        # (2.10) error times |s| |tau| (uniform on compacts of C\{-1/2}: constant ~ 1/|tau|)
        e4 = max(e4, abs(f((n - lead)*S))*abs(f(tau)))
    print(f"  Re s={X}: |s|*err(N_A)={e1:.3f}  |s|^2*err(N_B)={e2:.3f}  |s|^2*err(2.5)={e3:.3f}  |s||tau|*err(2.10)={e4:.3f}")
print('(2.3): max |t| * |Gamma(1-t)N_A/(-3t/4)^s - 1| over random s in [-3,6]+i[-3,3], Im t in [-2,2]')
for X in (15, 30, 60, 120, 240, 480):
    e = 0
    for _ in range(40):
        s = complex(random.uniform(-3, 6), random.uniform(-3, 3)); t = complex(-X - random.random(), random.uniform(-2, 2))
        S, T = acb(s.real, s.imag), acb(t.real, t.imag)
        r = NA(S, T)*(1 - T).gamma()/((-3*T/4)**S)
        e = max(e, abs(f((r - 1)*T)))
    print(f"  Re t=-{X}: {e:.2f}")
