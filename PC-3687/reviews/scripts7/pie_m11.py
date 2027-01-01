"""Check of (M11), (M14), (M17) for large T, several directions of z, non-real t (ball arithmetic, python-flint).
Own representation (Euler integral x=tanh(v/2), then Pfaff):  b(z,t)=Gamma(1+z)Gamma(1+t)/Gamma(1+z+t) 2^-z 2F1(z,z+1;1+z+t;1/2),
and, by H(z,t)=sin(pi z)/pi b(-z,t) and continuation, H(z,t)=2^z Gamma(1+t)/(Gamma(z)Gamma(1+t-z)) 2F1(-z,1-z;1+t-z;1/2).
Both are first compared with the definitions (quadrature).   usage: pie_m11.py check | pie_m11.py T"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, math, cmath
from flint import acb, arb, ctx
half = acb(1)/2
def F(a, b, c):
    """sum_k (a)_k (b)_k/((c)_k k!) 2^-k summed term by term; stops when the term ratio is < 0.9 and the terms are below 2^-(prec-20) (geometric tail added to the radius)"""
    s = acb(1); u = acb(1); k = 0; eps = arb(2)**(-(ctx.prec-20))
    while True:
        r = (a+k)*(b+k)/((c+k)*(2*(k+1))); u = u*r; s = s+u; k += 1
        if k > 20 and abs(complex(r)) < 0.9 and abs(u) < eps:
            e = arb(0, 10*float(abs(u).upper())); s = s+acb(e, e); break
        if k > 200000: raise RuntimeError('series')
    return s
def val(x, where):
    """|x-1| for a ball x; refuses balls that are not finite or not accurate"""
    if not x.is_finite() or x.rel_accuracy_bits() < 40: raise RuntimeError('inaccurate ball at %s: %s' % (where, x))
    return float(abs(x-1))
def b(z, t): return ((1+z).lgamma()+(1+t).lgamma()-(1+z+t).lgamma()-z*acb(2).log()).exp()*F(z, z+1, 1+z+t)
def H(z, t): return (z*acb(2).log()+(1+t).lgamma()-(1+t-z).lgamma()).exp()*z.rgamma()*F(-z, 1-z, 1+t-z)
def logb(z, t): return ((1+z).lgamma()+(1+t).lgamma()-(1+z+t).lgamma()-z*acb(2).log())+F(z, z+1, 1+z+t).log()
def rb(z, t):  # b/(Gamma(1+z)(2t)^-z)
    return ((1+t).lgamma()-(1+z+t).lgamma()+z*t.log()).exp()*F(z, z+1, 1+z+t)
def rH(z, t):  # H Gamma(z)/(2t)^z
    return ((1+t).lgamma()-(1+t-z).lgamma()-z*t.log()).exp()*F(-z, 1-z, 1+t-z)
if sys.argv[1] == 'check':
    import mpmath as mp
    mp.mp.dps = 30; pi = mp.pi; I = mp.mpc(0, 1); ctx.prec = 200
    lt = lambda w: mp.log(mp.tanh(w/2)); w = [0, 0]
    for z, t in ((mp.mpc(.7, 1.3), mp.mpc(2.3, .4)), (mp.mpc(2.4, -3), mp.mpc(1.7, -.9)), (mp.mpc(.2, 5), mp.mpc(4.6, .1)), (mp.mpc(3.3, .6), mp.mpc(1.8, .7)), (mp.mpc(-.4, 2.2), mp.mpc(3.1, .7))):
        V = 75/mp.re(t); vb = t*mp.quad(lambda v: mp.exp(z*lt(v)-t*v), [0, V/64, V/16, V/4, V])
        # Hankel loop: -inf below, round 0, back above; coth = cosh/sinh, principal branch of log coth(v/2) continued across Re v=0
        def lc(v):
            return mp.log(2/v)+mp.log(v/2*mp.coth(v/2))      # log(2/v) principal (cut on negative axis); (v/2)coth(v/2) has no zeros for |Im v|<pi
        co = lambda v: mp.exp(z*lc(v)+t*v)
        vH = t/(2j*pi)*(mp.quad(co, [-I, 1, I])+mp.quad(lambda x: co(-I-x), [0, 1, 3, 8, 20, 60])-mp.quad(lambda x: co(I-x), [0, 1, 3, 8, 20, 60]))
        Z = acb(z.real, z.imag); T = acb(t.real, t.imag)
        w = [max(w[0], float(abs(mp.mpmathify(complex(b(Z, T)))-vb)/abs(vb))), max(w[1], float(abs(mp.mpmathify(complex(H(Z, T)))-vH)/abs(vH)))]
    print('closed forms against quadrature of (M5) and of the Hankel integral of Lemma 7: rel. err. b %.1e, H %.1e' % tuple(w)); sys.exit()
T = float(sys.argv[1]); R = 4*T**.55; ctx.prec = 400
out = []
for et in (0., 1., -1., .37):
    t = acb(T, et); wb = wH = (0, 0); cb = cH = 0
    for q in (1, .7, .4, .2, .05, .01, .5/R, .05/R):
        for k in range(9):
            ph = math.pi/2*k/8
            for sg in (1, -1):
                z = acb(q*R*math.cos(ph) if k < 8 else 0, sg*q*R*math.sin(ph))
                az = q*R; eb = val(rb(z, t), (az, sg*ph, et)); eH = val(rH(z, t), (az, sg*ph, et))
                if eb > wb[0]: wb = (eb, '|z|=%.3g arg=%+.3f' % (az, sg*ph))
                if eH > wH[0]: wH = (eH, '|z|=%.3g arg=%+.3f' % (az, sg*ph))
                cb = max(cb, eb*T*T/(1+az)**3); cH = max(cH, eH*T*T/(1+az)**3)
    out.append('T=%.0e Im t=%+.2f: max rel. err. b %.4f (%s), H %.4f (%s); *T^0.07: %.3f %.3f; err T^2/(1+|z|)^3: %.3f %.3f' % (T, et, *wb, *wH, wb[0]*T**.07, wH[0]*T**.07, cb, cH))
print('\n'.join(out))
