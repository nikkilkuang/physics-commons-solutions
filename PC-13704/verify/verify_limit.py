"""Large-boundary limit of the continued DHL cycles in dS (u=-|u|, path l->+iL) against closed Airy forms.
  eps=|u|^{-1/2}, n=eps*nu, a=2 pi eps/b, kappa F = -(i K b/(8 eps^3)) P(nu)/(nu^2 (nu+i a)), P=(3-4eps^2)nu^4+4ia(1-eps^2)nu^3+6nu^2+4ia nu-1
  Prediction (unit measure), N=1/sqrt(|u|(|u|-1)), Theta=K b |u| sqrt(|u|-1):
     Z[C_L] = 2 pi N M e^{-i Theta} Ai(Z) ,   Z[C_R] = 2 pi N M sin(Theta) (Bi - i Ai)(Z)
     M=(2/(3Kb))^{1/3} exp[-K(8pi^3/(27b^2)-pi/3)],  Z=K^{2/3}(2/(3b))^{1/3}(4pi^2-3b^2)/(6b)
  'exact' measure n^{-1}(n-n_p)^{-1/2}: N -> N_ex = eps^{1/2}(1-eps^2)^{-1/4}; the left branch (e^{+i Theta}) gets an extra factor i.
  Improved: replace b by b'=b/sqrt(1-1/|u|) in M,Z (Theta unchanged).
usage: verify_limit.py b K [log10|u| list]"""
import sys, time
from flint import acb, arb, ctx
from lapse import expj, pi, I
ctx.prec = 260
b = arb(sys.argv[1]); K = arb(sys.argv[2]); logs = [float(x) for x in sys.argv[3:]] or [2, 3, 4, 5]
def forms(bv):
    p = pi(); M = (2/(3*K*bv))**(arb(1)/3)*(-K*(8*p**3/(27*bv**2)-p/3)).exp()
    z = K**(arb(2)/3)*(2/(3*bv))**(arb(1)/3)*(4*p**2-3*bv**2)/(6*bv)
    Ai, _, Bi, _ = acb(z).airy(); return M, Ai, Bi
def c(x, y): return acb(arb(x), arb(y))
def contour(name, eps, a):
    """polygon in nu. Starts at 0_- on the negative imaginary axis, crosses the fifth saddle at -2ia/3, follows nu^2(nu+ia)=-i tau to the right."""
    A = float(a); pts = [c(0, -1e-3*A), c(0, -2*A/3)]
    import cmath
    prev = -2j*A/3; tau = 4*A**3/27
    while abs(prev) < 0.45:
        tau *= 1.6                                   # right branch of nu^3 + i a nu^2 + i tau = 0
        import numpy as np
        r = np.roots([1, 1j*A, 0, 1j*tau]); r = [z for z in r if z.real > 1e-12]; prev = min(r, key=lambda z: abs(z-prev)); pts.append(c(prev.real, prev.imag))
    pts.append(c(1, 0))
    if name == 'L': pts += [c(1+.6*.8660254, -.3), c(1.6, -1.2), c(0.8, -3), c(0, -8)]
    else: pts += [c(1, .35), c(.55, .6), c(0, .6), c(-.55, .6), c(-1, .35), c(-1, 0), c(-1-.6*.8660254, -.3), c(-1.6, -1.2), c(-.8, -3), c(0, -8)]
    return pts
def taylor(co, x):
    """coefficients of the polynomial sum co[k] v^k re-expanded in d=v-x"""
    co = list(co); n = len(co); out = []
    for k in range(n):
        for j in range(n-2, k-1, -1): co[j] = co[j] + x*co[j+1]
        out.append(co[k])
    return out
def Zs(name, ua):
    """returns (unit-measure integral, exact-measure integral, Theta, eps).  Near nu=+-1 the exponent is evaluated as
    G(c)+[P(c+d)D(c)-P(c)D(c+d)]/(D(c)D(c+d)) with the numerator expanded in d, which keeps the cubic cancellation explicit."""
    eps = 1/arb(ua).sqrt(); a = 2*pi()*eps/b; pre = -I*K*b/(8*eps**3)
    P = [acb(-1), 4*I*a, acb(6), 4*I*a*(1-eps**2), acb(3-4*eps**2)]; D = [acb(0), acb(0), I*a, acb(1)]
    G = lambda v: pre*((((P[4]*v+P[3])*v+P[2])*v+P[1])*v+P[0])/(v*v*(v+I*a))
    loc = {}
    for s in (1, -1):
        Pt, Dt = taylor(P, acb(s)), taylor(D+[acb(0)], acb(s)); D0 = Dt[0]
        loc[s] = (pre*Pt[0]/D0, [pre*(Pt[k]*D0-Pt[0]*Dt[k])/D0 for k in range(1, 5)])
    pts = contour(name, eps, a); w = pts[0]+I*a; lr = w.log(); U = acb(0); E = acb(0); tol = arb(2)**-120
    scale = forms(b)[0]*eps; th = K*b*arb(ua)*(arb(ua)-1).sqrt()
    for p, q in zip(pts[:-1], pts[1:]):
        d = q-p; w0 = p+I*a; cp, cq = complex(p), complex(q); s = next((s for s in (1, -1) if min(abs(cp-s), abs(cq-s)) < 1e-12), 0)
        if s:
            g0, n = loc[s]; ph = g0.exp(); n1, n2, n3, n4 = n
            X = lambda v, dl: dl*(n1+dl*(n2+dl*(n3+dl*n4)))/(v*v*(v+I*a))
        else:
            ph = acb(1); X = lambda v, dl: G(v)
        f = lambda t, _: X(p+t*d, (p-s)+t*d).exp()
        g = lambda t, an: (X(p+t*d, (p-s)+t*d) - (lr+((p+t*d+I*a)/w0).log(analytic=bool(an)))/2).exp()/(p+t*d)
        U += ph*d*acb.integral(f, 0, 1, rel_tol=tol, abs_tol=tol*scale, eval_limit=100000)
        E += ph*d*acb.integral(g, 0, 1, rel_tol=tol, abs_tol=tol*scale, eval_limit=100000)
        lr += ((q+I*a)/w0).log()
    return eps*U, E/eps.sqrt(), th, eps                   # dn=eps dnu ; dn n^{-1}(n-n_p)^{-1/2} = dnu nu^{-1} eps^{-1/2}(nu+ia)^{-1/2}
t0 = time.time(); print('b=%s K=%s' % (sys.argv[1], sys.argv[2]))
for lg in logs:
    ua = round(10**lg); row = []
    N = 1/(arb(ua)*(arb(ua)-1)).sqrt()
    for name in 'LR':
        U, E, th, eps = Zs(name, ua); s = (eps/(1-eps**2).sqrt()).sqrt()/N    # exact measure: N -> N_ex = eps^{1/2}(1-eps^2)^{-1/4}
        for tag, val, bv, lf in (('unit,b', U, b, 1), ("exact,b'", E, b/(1-1/arb(ua)).sqrt(), I)):
            M, Ai, Bi = forms(bv); sc = 1 if tag.startswith('unit') else s
            if name == 'L': pred = 2*pi()*N*M*expj(-th)*Ai*sc
            else: pred = I*pi()*N*M*(Bi-I*Ai)*(expj(-th) - lf*expj(th))*sc
            # normalise by the natural size of the amplitude, so zeros of Ai or sin(Theta) do not matter
            oscillatory = float(b.mid()) > 3.6                      # Z<0: Ai has zeros
            size = 2*pi()*N*M*(Ai*Ai+Bi*Bi).sqrt()*sc if name == 'R' or oscillatory else abs(pred)
            row.append('C_%s %s %.1e' % (name, tag, float((abs(val-pred)/abs(size)).upper())))
    print('  |u|=%-9d ' % ua + ' | '.join(row), flush=True)
print('  time %.1fs' % (time.time()-t0))
