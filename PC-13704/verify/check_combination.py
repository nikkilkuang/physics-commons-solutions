"""What the identity (1b) says and what it does not say: measures, phases, other contours, other models.
usage: check_combination.py            (about 20 seconds)
All lapse integrals are Gauss-Legendre sums with 400 bits along explicit contours in dS, u=-|u|; n_p=-2 pi i/(|u| b) lies on the negative imaginary axis.
The measures are 1 (DHL), the Gaussian one n^-1 (1-n/n_p)^(-1/2) (Section 1), and that of arXiv:2112.00919, (1+u n^2) n^-2 (1-n/n_p)^(-3/2);
the root is 1 at n=0 and is followed along each contour (principal branch: no contour crosses the ray from n_p to -i infinity).
 A  Z(l->iL) and Z(l->-iL) on the contours of Theorem 1(a) and their mirror images.  Difference = integral over C_0 for all three measures.
    Which real combination is this?  Z+conj(Z) for the measures 1 and FV (even under n->-conj(n)), Z-conj(Z) for the Gaussian one (odd).
 B  The integrals over C_0 with the measures of the two papers are different functions (their ratio is not constant).
 C  C_R-C_L = C_0+C_p after continuation along l->iL.
 D  Energy form (2d): Z_E(l->-iL) = -Z_E(l->iL), so its discontinuity is twice its value on one path.
 E  S^3: the rule 2 Im applied to Bi[...] alone, without the power of -Lambda of the lapse integral.
 F  Jackiw-Teitelboim gravity: the discontinuity of the one-branch AdS_2 function K_2(z)/z^2, z^2=phi^2(4 pi^2+L^2/l^2), is a real function, -i pi J_2(y)/y^2.
 G  Theorem 1(c): the expansion of F around n_p (sympy, exact).  Psi_NB = int over C_0 is entire in u (it tends to its flat-space value for u->0),
    while Psi_p = int over C_p is unbounded for u->0-:
    Psi_p ~ -4 pi^2/(u b) sqrt(B/A) exp(8 pi kappa/|u|-4 pi kappa) I_1(2 sqrt(A B)), A=8 pi kappa/|u|-6 pi kappa, B=2 pi kappa
    (here with the next term, B=2 pi kappa+kappa b^2 |u|/pi, for a sharper test).   8 pi kappa/|u| = S_dS."""
import math
import mpmath as mp
from flint import acb, arb, ctx
ctx.prec = 400; J = acb(0, 1); PI = arb.pi(); NN = 50; MEAS = ('one', 'Gauss', 'FV')
GL = [arb.legendre_p_root(NN, k, weight=True) for k in range(NN)]
fl = lambda x: float(abs(x).mid())


def integrands(n, u, b, kap):
    """the integrand with the three measures"""
    n2 = n*n; e = (kap*J*b*(((3*u+4)*u*b*n-8*PI*J*(u+1))*n*n2-6*u*b*n2+8*PI*J*n-b)/(n2*(u*b*n-2*PI*J))).exp()
    root = (1-n*u*b/(2*PI*J)).rsqrt()                       # (1-n/n_p)^(-1/2), principal branch, 1 at n=0
    return e, e*root/n, e*(1+u*n2)*root**3/n2


def integral(path, u, b, kap):
    """path: list of points (modulus, angle); between them modulus and angle are linear functions; panels on which kappa F changes by less than about 12"""
    tot = [acb(0)]*3; uf, bf, kf = (float(x.mid()) for x in (u, b, kap)); size = lambda r: kf*(bf*bf/(6.28*r*r)+bf*(3*abs(uf)-4)*r+bf*4)
    for (r0, t0), (r1, t1) in zip(path[:-1], path[1:]):
        step = min(.12, 6/size(min(r0, r1))); m = max(1, math.ceil(abs(t1-t0)/step), math.ceil(abs(math.log(r1/r0))/step))
        cuts = [(r0, t0)]+[(r0*(r1/r0)**(j/m), t0+(t1-t0)*j/m) for j in range(1, m)]+[(r1, t1)]      # exact end points: a gap of 1e-16 is visible
        for (a, s), (c, t) in zip(cuts[:-1], cuts[1:]):
            a, s, c, t = map(arb, (a, s, c, t))
            for x, w in GL:
                y = (1+x)/2; r = a+(c-a)*y; e = (J*(s+(t-s)*y)).exp(); dz = w/2*((c-a)+J*r*(t-s))*e
                for i, v in enumerate(integrands(r*e, u, b, kap)): tot[i] += v*dz
    return tot


def contours(U, b, kap):
    p = 2*math.pi/(U*b); r1, R = .55*p, 1.9*p; T = 230/(kap*b*(3*U-4)*math.cos(.3)); d = math.pi/2; graded = [(min(r1/2, b*math.sqrt(kap/(6.28*320))), -d), (r1, -d)]     # contours leave n=0 along -i; closer to 0 the integrand is below e^-320
    out = lambda ang: [(r1, ang), (R, ang)]; end = lambda ang: [(R, ang)]+[(R+T*2.0**(-j), ang) for j in range(9, -1, -1)]
    CL = graded+[(r1, -d+.7)]+out(-d+.7)[1:]+end(-d+.3)     # from 0_- to infinity, n_p on the left
    CR = graded+[(r1, 3*d-.7)]+out(3*d-.7)[1:]+end(3*d-.3)  # once counter-clockwise around n=0 first, n_p on the right
    return CL, CR, [(r1, -d), (r1, 3*d)]


def circle(p, frac, u, b, kap, m, around=True):
    """closed circle, counter-clockwise, measure 1: around n_p=-i p with radius frac*p, or (around=False) around n=0 with radius frac"""
    c, r, tot = (-J*2*PI/(-u*b), arb(frac)*2*PI/(-u*b), acb(0)) if around else (acb(0), arb(frac), acb(0))
    for j in range(m):
        for x, w in GL:
            e = (J*2*PI*(j+(1+x)/2)/m).exp(); tot += w*PI/m*integrands(c+r*e, u, b, kap)[0]*J*e*r
    return tot


points = [(4, 5, .3), (4, 5, .6), (4, 3, .3), (8, 5, .3), (2, 4, .5)]; ratios = []
for U, b, kap in points:
    CL, CR, C0 = contours(U, b, kap); u, bb, kk = -arb(U), arb(b), arb(kap); c0 = {}
    val = [integral(C, u, bb, kk) for C in (CL, CR, C0)+tuple([(r, math.pi-t) for r, t in C] for C in (CR, CL))]      # l->-iL: C_L ends on the mirror image of the contour of C_R and vice versa
    for i, meas in enumerate(MEAS):
        zl, zr, c0[meas], ml, mr = (v[i] for v in val); Z, Zm = (zl+zr)/2, (ml+mr)/2; dev = [fl(x/c0[meas]-1) for x in (Z-Zm, zl-ml, zr-mr, Z+Z.conjugate(), Z-Z.conjugate())]
        print(f'A |u|={U} b={b} kappa={kap} measure {meas:5s}: discontinuity against C_0: DHL {dev[0]:.1e}, C_L {dev[1]:.1e}, C_R {dev[2]:.1e}; Z+conj(Z) against C_0 {dev[3]:.1e}; Z-conj(Z) against C_0 {dev[4]:.1e}')
        if meas == 'one':
            tot = circle(2*math.pi/(U*b), .5, u, bb, kk, 160)                      # around n_p
            print(f'C |u|={U} b={b} kappa={kap}: |(C_R-C_L)-(C_0+C_p)|/|C_0| = {fl((zr-zl-c0[meas]-tot)/c0[meas]):.1e}   (|C_p/C_0| = {fl(tot/c0[meas]):.3g})')
    ratios.append(float((c0['FV']/c0['one']).real.mid())); print(f'B |u|={U} b={b} kappa={kap}: C_0 with the measure of arXiv:2112.00919 divided by C_0 with measure 1: {ratios[-1]:.4f}')
print(f'B smallest and largest ratio: {min(ratios):.4f} {max(ratios):.4f}')

mp.mp.dps = 60
for U, b, k in ((3, 6, 2.0), (4, 5, 1.5)):                  # exponent k(pi xi^2+b v), k=R2^2/(G hbar); arc xi:0->1->0, v=-i s sigma on the first half, +i s sigma on the second; s=+1 for l->iL
    sig = lambda x: mp.sqrt((1-x)*(U*(1+x+x*x)-1)); val = {}
    for s in (1, -1):
        f = lambda x, v: mp.exp(k*(mp.pi*x*x+b*v(x)))*mp.diff(v, x)
        lo = lambda x: -1j*s*sig(x); hi = lambda x: 1j*s*sig(x); g = [0, .25, .5, .75, .9, .97, .99, .999, .9999, 1-mp.mpf(10)**-24]
        val[s] = -(mp.quad(lambda x: f(x, lo), g)-mp.quad(lambda x: f(x, hi), g))
    print(f'D |u|={U} b={b}: |Z_E(l->iL)+Z_E(l->-iL)|/|Z_E| = {mp.nstr(abs(val[1]+val[-1])/abs(val[1]), 3)}; discontinuity/Z_E(l->iL) = {mp.nstr((val[1]-val[-1])/val[1], 8)}')

for hb, La, q in ((9, .7, 2), (3, 1.1, .4), (2, .8, 9)):    # X as in Proposition 5; -Lambda=|Lambda| e^{-i pi} at the end of l->iL, so (18 pi^2/(-hbar Lambda))^{2/3} -> |..| e^{2 pi i/3}
    hb, La, q = map(mp.mpf, (hb, La, q)); X = (18*mp.pi**2/(hb*La))**(mp.mpf(2)/3)*(1-La*q/3); bi = mp.airybi(X*mp.expjpi(mp.mpf(2)/3)); full = mp.expjpi(mp.mpf(2)/3)*bi
    want = (mp.sqrt(3)*mp.airybi(X)-3*mp.airyai(X))/2
    print(f'E hbar={mp.nstr(hb,3)} Lambda={mp.nstr(La,3)} q={mp.nstr(q,3)}: 2 Im Bi alone = {mp.nstr(2*bi.imag, 8)}, against (sqrt3 Bi-3 Ai)/2: {mp.nstr(abs(2*bi.imag/want-1), 2)}; with the power of -Lambda: 2 Im = {mp.nstr(2*full.imag, 8)}, against 3 Ai: {mp.nstr(abs(2*full.imag/(3*mp.airyai(X))-1), 2)}')

for phi, L in ((.4, 7.), (1.1, 9.3), (.25, 30.)):           # L=L_c/|l| > 2 pi.  z^2=phi^2(4 pi^2-L^2 e^{i pi-+...}): l->iL turns z^2 from positive to negative values through the upper or lower half plane
    phi, L = mp.mpf(phi), mp.mpf(L); y = phi*mp.sqrt(L*L-4*mp.pi**2); f = lambda z: mp.besselk(2, z)/z**2; end = {}
    for s in (1, -1):                                       # follow z continuously along L^2/l^2 = L^2 e^{i s t}, t: 0 -> pi
        z = phi*mp.sqrt(4*mp.pi**2+L*L)
        for j in range(1, 401):
            w = mp.sqrt(phi**2*(4*mp.pi**2+L*L*mp.expjpi(s*mp.mpf(j)/400))); z = w if abs(w-z) < abs(w+z) else -w
        end[s] = f(z)
    disc = end[1]-end[-1]; print(f'F phi={mp.nstr(phi,3)} L_c/L={mp.nstr(L,3)}: discontinuity of K_2(z)/z^2 divided by i pi J_2(y)/y^2: {mp.nstr(disc/(1j*mp.pi*mp.besselj(2, y)/y**2), 12)}')

import sympy as sp
sb, su, st = sp.symbols('b u t'); sn = 2*sp.pi*sp.I/(su*sb)*(1+st)
F1 = sp.I*sb*((3*su+4)*su*sb*sn**4-8*sp.pi*sp.I*(su+1)*sn**3-6*su*sb*sn**2+8*sp.pi*sp.I*sn-sb)/(sn**2*(su*sb*sn-2*sp.pi*sp.I))
F2 = 2*sp.pi/st-4*sp.pi-8*sp.pi/su-(6*sp.pi+8*sp.pi/su)*st-su*sb**2*(1+3*st)/(sp.pi*st*(1+st))+su**2*sb**4/(8*sp.pi**3*st*(1+st)**2)
print('G expansion of F around n_p, exact:', 'ok' if sp.simplify(F1-F2) == 0 else 'WRONG')
b, kap = arb(5), arb('.3')
flat = circle(1, .6, arb(0)-arb('1e-60'), b, kap, 80, False)
for t in ('.2', '.05', '.0125', '.003125'):
    u = -arb(t); A, B = 8*PI*kap/-u-6*PI*kap, 2*PI*kap-kap*b*b*u/PI; Pp = circle(1, min(.5, float((B/A).sqrt().mid())), u, b, kap, 160); lead = 4*PI**2/(-u*b)*(B/A).sqrt()*(8*PI*kap/-u-4*PI*kap).exp()*acb(2*(A*B).sqrt()).bessel_i(1)
    P0 = circle(1, .6 if float(t) < .5 else .3, u, b, kap, 80, False)
    print(f'G u=-{t} b=5 kappa=.3: Psi_NB/Psi_NB(u=0)-1 = {fl(P0/flat-1):.2e}; Psi_p/asymptotic form = {float((Pp/lead).real.mid()):.5f}; log10 |Psi_p/Psi_NB| = {float((abs(Pp/P0).log()/arb(10).log()).mid()):.2f}')
u, kap = arb(-1), arb('.48'); print(f'G u=-1 b=5 kappa=.48: |Psi_p/Psi_NB| = {fl(circle(1, .5, u, b, kap, 160)/circle(1, .6, u, b, kap, 80, False)):.2e}')
