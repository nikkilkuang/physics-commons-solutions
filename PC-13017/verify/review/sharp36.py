"""Independent numerics for the 36-centre Gibbons-Hawking sharpness family (PC-013017).

Usage: python sharp36.py k phi
Builds the 36 poles from the moment equations solved directly (no Newton identities), evaluates the
non-hyperkahler Weyl block W = V^-3 [V Hess V + |dV|^2 1 - 3 dV dV] (Catino-Dameno (7.9); sign fixed by
Taub-NUT det>0), and estimates sup/inf of N=|W| on the negative-determinant tube cross-section at angle phi.
"""
import sys
import mpmath as mp
import sympy as sp

mp.mp.dps = 90
k = int(sys.argv[1]); phi = mp.mpf(sys.argv[2])

# solid-harmonic axis coefficients of P_k
z, rho, kk = sp.symbols('z rho k')
q = rho**2 - 1
f = -q/2 + sp.Rational(3, 16)*q**2 + (kk - sp.Rational(9, 2))*q**3/48
Lf = f; axis = 0
for j in range(4):
    axis += (-1)**j*z**(2*j)/sp.factorial(2*j)*Lf.subs(rho, 0)
    Lf = sp.expand(sp.diff(Lf, rho, 2) + sp.diff(Lf, rho)/rho)
assert sp.expand(Lf) == 0
hl = {l: sp.expand(axis).coeff(z, l).subs(kk, k) for l in (2, 4, 6)}
for l in (1, 3, 5):
    assert sp.expand(axis).coeff(z, l) == 0
K = mp.mpf(k); b = K**-4; alpha = b**6/K**2; lam = alpha/b**2
a = {l: 2*alpha*mp.mpf(sp.Rational(hl[l]))/b**l for l in (2, 4, 6)}
leg = {l: sp.lambdify(sp.Symbol('u'), sp.expand(sp.legendre(l, sp.sqrt(sp.Symbol('u')))), 'mpmath') for l in (2, 4, 6)}
def eqs(u1, u2, u3):
    return [sum(leg[l](u) for u in (u1, u2, u3))/3 - a[l] for l in (2, 4, 6)]
base = sorted([complex(r).real for r in sp.Poly(sp.Symbol('u')**3 - sp.Symbol('u')**2 + sp.Symbol('u')/5 - sp.Rational(1, 105)).nroots()])
us = mp.findroot(eqs, [mp.mpf(x) for x in base], tol=mp.mpf(10)**(-80))
us = [us[i] for i in range(3)]
assert all(0 < u < 1 for u in us)
poles = []
for u in us:
    for south in (0, 1):
        for j in range(6):
            ang = mp.pi*(2*j + south)/6
            poles.append((mp.sqrt(1 - u)*mp.cos(ang), mp.sqrt(1 - u)*mp.sin(ang), (-1 if south else 1)*mp.sqrt(u)))

def weyl(x):
    V = mp.mpf(1)/2; g = [mp.mpf(0)]*3; Hs = [[mp.mpf(0)]*3 for _ in range(3)]
    for p in poles:
        d = [x[i] - p[i] for i in range(3)]
        r2 = d[0]**2 + d[1]**2 + d[2]**2; r = mp.sqrt(r2); r5 = r2*r2*r
        V += 1/(72*r)
        for i in range(3):
            g[i] -= d[i]/(72*r*r2)
            for j in range(3):
                Hs[i][j] += (3*d[i]*d[j] - (r2 if i == j else 0))/(72*r5)
    gg = sum(gi*gi for gi in g)
    return [[(V*Hs[i][j] + (gg if i == j else 0) - 3*g[i]*g[j])/(V**3*lam) for j in range(3)] for i in range(3)]

cs, sn = mp.cos(phi), mp.sin(phi)
def point(X, Y):
    rr = b*(1 + X/K)
    return (rr*cs, rr*sn, b*Y/K)
def inv(X, Y):
    W = weyl(point(X, Y))
    I = sum(W[i][j]**2 for i in range(3) for j in range(3))
    det = mp.det(mp.matrix(W))
    tr = W[0][0] + W[1][1] + W[2][2]
    return mp.sqrt(I), det, tr

# boundary along rays, sup of N on boundary
nray = 72
supN = mp.mpf(0); vb_min = mp.mpf(9); vb_max = mp.mpf(0)
for i in range(nray):
    th = 2*mp.pi*i/nray
    c_, s_ = mp.cos(th), mp.sin(th)
    # sign pattern along the ray: negative up to boundary, positive beyond, out to v=0.8
    signs = [inv(v*c_, v*s_)[1] < 0 for v in [mp.mpf(j)/20 for j in range(0, 17)]]
    first_pos = signs.index(False)
    assert all(signs[:first_pos]) and not any(signs[first_pos:]), (i, signs)
    lo, hi = mp.mpf(first_pos - 1)/20, mp.mpf(first_pos)/20
    for _ in range(40):
        mid = (lo + hi)/2
        if inv(mid*c_, mid*s_)[1] < 0: lo = mid
        else: hi = mid
    Nb = inv(lo*c_, lo*s_)[0]
    supN = max(supN, Nb); vb_min = min(vb_min, lo); vb_max = max(vb_max, lo)
# inf of N over the negative disc: grid then local refinement
best = (mp.inf, 0, 0)
for i in range(-12, 13):
    for j in range(-12, 13):
        X, Y = mp.mpf(i)/40, mp.mpf(j)/40
        N, det, _ = inv(X, Y)
        if det < 0 and N < best[0]:
            best = (N, X, Y)
step = mp.mpf(1)/80
X0, Y0 = best[1], best[2]; Nmin = best[0]
while step > mp.mpf(10)**-8:
    improved = False
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        N = inv(X0 + dx*step, Y0 + dy*step)[0]
        if N < Nmin:
            Nmin, X0, Y0, improved = N, X0 + dx*step, Y0 + dy*step, True
    if not improved:
        step /= 2
ratio = supN/Nmin
print("k=%d phi=%s  inf N/lam=%s at (X,Y)=(%s,%s)  sup N/lam=%s  boundary v in [%s,%s]  ratio=%s  ratio-2/sqrt3=%s"
      % (k, mp.nstr(phi, 4), mp.nstr(Nmin, 10), mp.nstr(X0, 5), mp.nstr(Y0, 5), mp.nstr(supN, 10),
         mp.nstr(vb_min, 5), mp.nstr(vb_max, 5), mp.nstr(ratio, 12), mp.nstr(ratio - 2/mp.sqrt(3), 6)))
