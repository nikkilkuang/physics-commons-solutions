"""S^3 boundary: is the AdS partition function (Bi) continued to Lambda>0 equal to sqrt(3) Ai, as stated in arXiv:2105.12075, Sec. 2?
Lapse integral of that paper (hbar=1):  Psi = int dN exp(i S0),  S0 = 2 pi^2 [Lam^2 N^3/9 + i Lam N^2 - Lam q1 N - 3 i q1].
AdS cycle of that paper: C2 - C1, symmetric under N -> -N* (gives Bi).  We continue Lam=-3/l^2, l=|l|e^{i th}, th:0->+-pi/2,
rotating the ends with the valleys.  Airy functions enter only in the final comparison.  Integrals: rigorous ball arithmetic
(python-flint acb.integral) on a finite ray; the neglected tail is of order exp(-cut), cut=120.
usage: check_s3.py |Lam|"""
import sys, time
from flint import acb, arb, ctx
ctx.prec = 400
pi = arb.pi(); I = acb(0, 1)
def expj(x): return (I*x).exp()
def ray(ang, Lam, q1, cut=120):
    # T: smallest radius beyond which the integrand is < exp(-cut) also for rays up to 20 degrees (cubic phase <= 60 deg) off the valley centre
    e = expj(ang); L = float(abs(Lam)); tp2 = 19.7392088; T = 1.0
    while tp2*(L*L*T**3/9*0.5 - L*T*T - L*float(q1)*T - 3*float(q1)) < cut: T *= 1.05
    T = arb(T)
    def f(t, _):
        N = t*e; return (I*2*pi**2*(Lam**2*N**3/9 + I*Lam*N**2 - Lam*q1*N - 3*I*q1)).exp()
    return e*acb.integral(f, 0, acb(T.mid()), rel_tol=arb(2)**-260, abs_tol=arb(2)**-260)
def psi(Lam, arg2, q1):
    """(down->right)+(down->left); valley j centred at (pi/2 - arg Lam^2 + 2 pi j)/3"""
    d = [(pi/2 - arg2 + 2*pi*j)/3 for j in range(3)]
    return ray(d[0], Lam, q1) + ray(d[1], Lam, q1) - 2*ray(d[2], Lam, q1)
def Ai(z): return acb(z).airy()[0]
def Bi(z): return acb(z).airy()[2]
s = lambda z, n=12: '%s%s%sj' % (z.real.str(n, radius=False), '' if float(z.imag) < 0 else '+', z.imag.str(n, radius=False))
lam = arb(sys.argv[1]); t0 = time.time(); base = None
for q in ('0.1', '0.4', '0.9'):
    q1 = arb(q); z = (18*pi**2/lam)**(arb(2)/3)*(1 + lam*q1/3)
    r = psi(acb(-lam), arb(0), q1)/((-12*pi**2/lam).exp()*Bi(z)); base = base or r
    print('AdS  |Lam|=%s q1=%s: Psi/(e^{12pi^2/Lam} Bi) = %s' % (sys.argv[1], q, s(r)))
steps = 12; both = {}
for sg in (1, -1):
    for q in ('0.1', '0.4', '0.9'):
        q1 = arb(q); worst = 0.0
        for j in range(steps):
            a0, a1 = sg*(pi/2)*j/steps, sg*(pi/2)*(j+1)/steps; L1 = -lam*expj(-2*a1)
            a, b = psi(L1, -4*a0, q1), psi(L1, -4*a1, q1); worst = max(worst, float((abs(a-b)/abs(b)).upper()))
        X = (18*pi**2/lam)**(arb(2)/3)*(1 - lam*q1/3)
        val = b/(base*expj(sg*2*pi/3)*(12*pi**2/lam).exp())          # Psi = const*Lam^{-2/3}*e^{12 pi^2/Lam}*Airy: continue the prefactor too
        both[sg, q] = b/(base*(12*pi**2/lam).exp())
        pred = expj(-sg*pi/6)/2*(3*Ai(X) + sg*I*Bi(X)); wrong = arb(3).sqrt()*Ai(X)
        print('l->%siL |Lam|=%s q1=%s X=%s | continued %s | (1/2)e^{-+i pi/6}(3Ai+-iBi) %s | sqrt3 Ai %s | overlap %.1e | rel. diff to prediction %.1e, to sqrt3 Ai %.1e' % ('+' if sg > 0 else '-', sys.argv[1], q, X.str(5, radius=False), s(val), s(pred), s(wrong), worst, float((abs(val-pred)/abs(pred)).upper()), float((abs(val-wrong)/abs(val)).lower())))
for q in ('0.1', '0.4', '0.9'):                                             # the difference of the two continuations of the lapse integral itself (measure dN, no phase removed)
    d = both[1, q]-both[-1, q]; X = (18*pi**2/lam)**(arb(2)/3)*(1 - lam*arb(q)/3); w = 3*I*Ai(X)
    print('Z(l->iL)-Z(l->-iL) |Lam|=%s q1=%s: %s | 3i Ai(X) %s | rel. diff %.1e' % (sys.argv[1], q, s(d), s(w), float((abs(d-w)/abs(w)).upper())))
print('time %.1fs' % (time.time()-t0))
