"""Zeros of N_III near the imaginary s-axis for real t (Step 2, type (N)), N from the definition; comparison with the zeros and the speed of the real
solution mu(tau) of mu(tau+1)+mu(tau-1)=(2y/tau) mu(tau), started with quadrature values of m(iy,tau_0-1), m(iy,tau_0).
Also: number of ALL zeros of N in a large box against the two predicted families (imaginary axis; lattice s=k-t), and |f'| for every zero found with |s|>=t^.55.
usage: pie_axis.py t"""
import os; os.environ["OMP_NUM_THREADS"] = "1"
import sys, math, cmath, numpy as np
import mpmath as mp
from flint import acb, arb, ctx
t = float(sys.argv[1]); BITS = int(60+12*t); ctx.prec = BITS
h = acb(1)/2
def P(x): return ((x-3*h)*(x-5*h))**2
def Q(x): return (x+h)**4
def N(s, t):       # entire numerator M_III/(Gamma(1-s)Gamma(1-t)), from the definition of M_III
    A = acb(-1).hypgeom_2f1(-s, -t, 1-s-t, regularized=True)
    # Gamma(1-x/2)/Gamma(1-x) = sqrt(pi) 2^x/Gamma((1-x)/2) (duplication): every factor is entire, integers s,t are allowed
    g = lambda x: acb.pi().sqrt()*(x*acb(2).log()).exp()*((1-x)/2).rgamma()
    B = g(t)*(1-s-t/2).rgamma()+g(s)*(1-s/2-t).rgamma()
    return P(s)*P(t)*A+Q(s)*Q(t)*B
def C(z): z = complex(z); return acb(z.real, z.imag)
# ---- mu by quadrature of Lemma 6(c) at tau_0-1, tau_0 and the recurrence
mp.mp.dps = 30
def m_quad(y, tau):
    """m(iy,tau) by quadrature of the integral in Lemma 6(c), theta=pi/2+gd(a), path shifted to Im a=c (slow; used as a check of m_int only)"""
    c = mp.pi/2*mp.mpf('0.6')
    f = lambda a: mp.exp(1j*(y*(a+1j*c)-tau*2*mp.atan(mp.tanh((a+1j*c)/2))))/mp.cosh(a+1j*c)
    v = mp.quad(f, mp.linspace(-60, 60, 25))
    return tau/mp.mpf(2)*mp.exp(-mp.pi*y/2)*v.real
def bcl(z, t):
    """b(z,t)=Gamma(1+z)Gamma(1+t)/Gamma(1+z+t) 2^-z 2F1(z,z+1;1+z+t;1/2), series summed term by term (compared with quadrature of (M5) in pie_m11.py)"""
    F = acb(1); u = acb(1); k = 0; eps = arb(2)**(-(ctx.prec-10))
    while k < 20 or abs(u) > eps or abs(complex(r)) > .9: r = (z+k)*(z+1+k)/((1+z+t+k)*(2*(k+1))); u = u*r; F = F+u; k += 1
    return (1+z).gamma()*(1+t).gamma()*(1+z+t).rgamma()*(-z*acb(2).log()).exp()*F
def m_int(y, tau):
    z = acb(0, arb(mp.nstr(y, 30))); t_ = acb(float(tau)); I = acb(0, 1); pi = acb.pi()
    v = ((I*pi*t_/2).exp()*bcl(z, t_)-(-I*pi*t_/2).exp()*bcl(-z, t_))/(2*I)
    assert v.rel_accuracy_bits() > 90
    return mp.mpf(v.real.str(28, radius=False))
tau0 = t-math.ceil(t-2)            # in (1,2]
assert 1 < tau0 <= 2
def seq(y):
    """e^{pi y} mu(tau), tau=tau0-1, tau0, ..., t"""
    a = m_int(y, tau0-1)*mp.exp(mp.pi*y); b = m_int(y, tau0)*mp.exp(mp.pi*y); L = [a, b]; tau = mp.mpf(tau0)
    while tau < t-.5: L.append(2*y/tau*L[-1]-L[-2]); tau += 1
    return L
if __name__ == '__main__':
    print('m(iy,tau): closed form against quadrature at (20.3,1.3): %s %s' % (mp.nstr(m_int(mp.mpf('20.3'), 1.3), 15), mp.nstr(m_quad(mp.mpf('20.3'), mp.mpf(1.3)), 15)))
    y0 = t**.55
    mut = lambda y: seq(mp.mpf(y))[-1]*mp.exp(-mp.pi*mp.mpf(y)/2)
    Y = np.arange(y0, t+2, .11); v = [mut(y) for y in Y]; z = []
    for i in range(len(Y)-1):
        if v[i]*v[i+1] < 0: z.append(mp.findroot(mut, (Y[i], Y[i+1]), solver='illinois', tol=1e-20, maxsteps=80, verify=False))
    hh = acb(arb(2)**-(BITS//4)); T = C(t); rows = []
    for y in z:
        s = C(1j*float(y))
        for _ in range(40):
            d = N(s, T)*2*hh/(N(s+hh, T)-N(s-hh, T)); s = s-d; s = acb(s.real.mid(), s.imag.mid())
            if abs(complex(d)) < 1e-25: break
        sp = -complex((N(s, T+hh)-N(s, T-hh))/(N(s+hh, T)-N(s-hh, T))); S = seq(y); tt = [tau0+k for k in range(len(S)-2)]
        S1 = sum(a*a/x for a, x in zip(S[1:-1], tt)); S2 = sum(a*a/x/x for a, x in zip(S[1:-1], tt)); rows.append((float(y), complex(s), sp, float(y*S2/S1), complex(N(s, T))))
    print('t=%g: mu(.,t) has %d zeros in (t^.55=%.2f, t+2)' % (t, len(z), y0))
    for r in rows[::max(1, len(rows)//8)]: print('   y=%.6f  s=%.3e%+.6fi  f\'=%.5f%+.5fi  yS2/S1=%.5f' % (r[0], r[1].real, r[1].imag, r[2].real, r[2].imag, r[3]))
    for lo in (0, t/3, t/2):
        q = [r for r in rows if r[0] > lo]
        print('   y>%.1f: max |s-iy|=%.1e, max ||f\'|-yS2/S1|=%.1e, max |f\'-i yS2/S1| over the two signs %.1e' % (lo, max(abs(r[1]-1j*r[0]) for r in q), max(abs(abs(r[2])-r[3]) for r in q), max(min(abs(r[2]-1j*r[3]), abs(r[2]+1j*r[3])) for r in q)))
    print('   max yS2/S1=%.4f, max |f\'|=%.4f, largest y/t=%.3f' % (max(r[3] for r in rows), max(abs(r[2]) for r in rows), max(r[0] for r in rows)/t))
    # ---- all zeros in a big box: argument principle
    ctx.prec = BITS
    def phase(path):
        g = []
        for s in path:
            x = N(C(s), T); g.append(complex(x/acb(abs(x)))) if x.rel_accuracy_bits() > 20 else g.append(float('nan'))
        g = np.array(g); d = np.angle(np.roll(g, -1)/g); return d.sum()/2/np.pi, np.abs(d).max()
    def box(a, b, c, d, k=10):
        st = lambda p, q: p+(q-p)*np.arange(int(abs(q-p)*k)+1)/(int(abs(q-p)*k)+1)
        V = [complex(a, c), complex(b, c), complex(b, d), complex(a, d)]; return phase(np.concatenate([st(V[i], V[(i+1) % 4]) for i in range(4)]))
    yl = (rows[0][0]+y0)/2 if rows[0][0]-y0 > .2 else y0-.07
    frac = math.ceil(t)-t
    k0 = math.ceil(y0-frac)      # lattice points k-t = frac + k0', ... ; right edge half way between two lattice points
    right = frac+k0+8+.5
    c1 = box(-t-3, .5, yl, 1.3*t+5); c2 = box(.5, right, yl, 1.3*t+5)
    print('   argument principle: zeros with %.2f<Im s<%.1f: %.3f in -t-3<Re s<1/2 (max phase step %.2f), %.3f in 1/2<Re s<%.2f (%.2f)' % (yl, 1.3*t+5, *c1, *c2[:1], right, c2[1]))
    lat = [frac+j for j in range(0, k0+9) if frac+j > y0]
    c3 = box(lat[0]-.5, right, -yl, yl)
    dev = []
    for x in lat:
        s = C(x)
        for _ in range(40):
            d = N(s, T)*2*hh/(N(s+hh, T)-N(s-hh, T)); s = s-d; s = acb(s.real.mid(), s.imag.mid())
            if abs(complex(d)) < 1e-25: break
        sp = -complex((N(s, T+hh)-N(s, T-hh))/(N(s+hh, T)-N(s-hh, T))); dev.append((abs(complex(s)-x), abs(sp+1)))
    print('   lattice: %d points k-t in (%.2f,%.2f), zeros of N in |Im s|<%.2f there: %.3f (%.2f); max |s-(k-t)|=%.1e, max |f\'+1|=%.1e' % (len(lat), lat[0]-.5, right, yl, *c3, max(d[0] for d in dev), max(d[1] for d in dev)))
