"""Check 9 (section 10): the first-order operators at the bifurcation sphere S_0 of the Kerr slice, M = 1, a = 3/5.
(a) A v = -Lap_S v - Ric(nu,nu) v with v = sqrt(Sigma_+) equals ((r_+ - r_-)/2) (d_r D/(2D))_{r_+} / sqrt(Sigma_+) > 0.
    Here S_0 is totally geodesic, so Ric(nu,nu) = R_g/2 - K_S (Gauss) and R_g = |K|^2 = 2 K_{nu phi}^2/X^2 (constraint).
(b) Independent spacetime test: ingoing Kerr coordinates (v, r, theta, phi'), slices that cross the future horizon at the
    cut v = V(theta); theta_- of the cut from the 4-metric, to confirm the sign theta_- < 0 near the bifurcation sphere."""
import mpmath as mp
mp.mp.dps = 40
a = mp.mpf(3)/5; rp = mp.mpf(9)/5; rm = mp.mpf(1)/5
Sp = lambda th: rp**2+a**2*mp.cos(th)**2
E = lambda th: Sp(th)                                     # g_theta theta on S_0
G = lambda th: (rp**2+a**2)**2*mp.sin(th)**2/Sp(th)        # g_phi phi on S_0
v = lambda th: mp.sqrt(Sp(th))
def lapS(f, th):
    return mp.diff(lambda t: mp.sqrt(G(t)/E(t))*mp.diff(f, t), th)/mp.sqrt(E(th)*G(th))
def gaussK(th):                                          # K_S for E dtheta^2 + G dphi^2
    return -mp.diff(lambda t: mp.diff(lambda s: mp.sqrt(G(s)), t)/mp.sqrt(E(t)), th)/mp.sqrt(E(th)*G(th))
def Knuphi(th):
    """limit r -> r_+ of K(nu, d_phi) = -X^2 d_r beta sqrt(Delta/Sigma)/(2N), N = sqrt(Sigma Delta/D)"""
    z2 = mp.cos(th)**2; s2 = 1-z2; D = (rp**2+a**2)**2; dD = 4*rp*(rp**2+a**2)-a**2*(2*rp-2)*s2
    db = -2*a*(D-rp*dD)/D**2
    return -G(th)*db*mp.sqrt(D)/(2*Sp(th))
rows = []
for th in (mp.mpf('0.2'), mp.mpf('0.7'), mp.mpf('1.2'), mp.pi/2):
    R = 2*Knuphi(th)**2/G(th); ric = R/2-gaussK(th)
    lhs = -lapS(v, th)-ric*v(th)
    s2 = mp.sin(th)**2; D = (rp**2+a**2)**2; dD = 4*rp*(rp**2+a**2)-a**2*(2*rp-2)*s2
    rhs = (rp-rm)/2*dD/(2*D)/mp.sqrt(Sp(th))
    rows.append((th, lhs, rhs, -ric))
    print(f"theta = {mp.nstr(th,4)}: A v = {mp.nstr(lhs,15)}, formula = {mp.nstr(rhs,15)}, -Ric(nu,nu) = {mp.nstr(-ric,8)}")
print("(a) agreement:", all(abs(l-r) < mp.mpf(10)**(-12) for _, l, r, _ in rows), "; positive:", all(r > 0 for _, _, r, _ in rows))

# (b) ingoing Kerr coordinates: inverse metric components, Sigma g^{vv} = a^2 s2, g^{vr} = r^2+a^2, g^{rr} = Delta,
#     g^{v phi} = a, g^{r phi} = a, g^{theta theta} = 1, g^{phi phi} = 1/s2  (all divided by Sigma)
def theta_minus(V, th):
    """cut {r = r_+, v = V(theta)}; k = other future null normal with g(l,k) = -1, l = horizon generator
    d_v + Omega d_phi. Expansion of k = div of the null covector field orthogonal to the cut."""
    s = mp.sin
    def ginv(r, t):
        Sg = r*r+a*a*mp.cos(t)**2; s2 = s(t)**2; De = r*r-2*r+a*a
        return {('v','v'): a*a*s2/Sg, ('v','r'): (r*r+a*a)/Sg, ('r','r'): De/Sg, ('v','p'): a/Sg, ('r','p'): a/Sg, ('t','t'): 1/Sg, ('p','p'): 1/(Sg*s2)}
    # covectors normal to the cut: dr and dv - V' dtheta. Null combination k_ = A dr + B (dv - V' dtheta), B != 0
    def kup(r, t):
        gi = ginv(r, t); dV = mp.diff(V, t) if r == rp or True else 0
        rr = gi[('r','r')]; rv = gi[('v','r')]; vv = gi[('v','v')]+dV**2*gi[('t','t')]
        # A^2 rr + 2AB rv + B^2 vv = 0; branch regular at rr = 0: A = -vv/(rv + sqrt(rv^2 - rr vv)), B = 1; future: k^r < 0
        A = -vv/(rv+mp.sqrt(rv*rv-rr*vv)); sg = -1          # k_ = sg (A dr + dv - V' dtheta)
        up = {'v': A*rv+gi[('v','v')], 'r': A*rr+rv, 't': -dV*gi[('t','t')], 'p': A*gi[('r','p')]+gi[('v','p')]}
        return {q: sg*x for q, x in up.items()}
    # expansion = q^{AB} (1/2 L_k g)_{AB} = (1/sqrt q) k(sqrt q along the flow); use div with extension v - V(theta) = const:
    # the family of cuts {r, v - V = const} is flowed by k; area element of the 2-surface (theta, phi) at (r):
    def met(r, t):
        Sg = r*r+a*a*mp.cos(t)**2; s2 = s(t)**2
        gvv = -(1-2*r/Sg); gvr = 1; gvp = -2*a*r*s2/Sg; grp = -a*s2; gtt = Sg
        gpp = s2*(r*r+a*a+2*a*a*r*s2/Sg)
        return gvv, gvr, gvp, grp, gtt, gpp
    # Lie derivative of the metric along k restricted to the tangent vectors e1 = d_theta + V' d_v, e2 = d_phi
    dV = mp.diff(V, th)
    names = ['v', 'r', 't', 'p']
    def gmat(r, t):
        gvv, gvr, gvp, grp, gtt, gpp = met(r, t); m = mp.matrix(4, 4)
        m[0,0] = gvv; m[0,1] = m[1,0] = gvr; m[0,3] = m[3,0] = gvp; m[1,3] = m[3,1] = grp; m[2,2] = gtt; m[3,3] = gpp
        return m
    k0 = kup(rp, th); g0 = gmat(rp, th)
    dgr = mp.matrix(4, 4); dgt = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4):
            dgr[i,j] = mp.diff(lambda r: gmat(r, th)[i,j], rp); dgt[i,j] = mp.diff(lambda t: gmat(rp, t)[i,j], th)
    dk = {(q, 't'): mp.diff(lambda t: kup(rp, t)[q], th) for q in names}
    # along the cut only tangential derivatives of k enter: e1(k^q) = d_theta k^q (k does not depend on v)
    e1 = [dV, 0, 1, 0]; e2 = [0, 0, 0, 1]
    def B(u, w, dku, dkw):
        tot = mp.mpf(0)
        for i in range(4):
            for j in range(4):
                tot += (k0['r']*dgr[i,j]+k0['t']*dgt[i,j])*u[i]*w[j] + g0[i,j]*(dku[i]*w[j]+u[i]*dkw[j])
        return tot/2
    dke1 = [dk[(q, 't')] for q in names]; dke2 = [0]*4
    # correction: extending e1 = d_theta + V' d_v off the cut is unnecessary because B uses only derivatives along the cut
    # except k(V') = k^theta V'' in u = e1 when differentiating g(e1, .): use L_k g on tangent vectors, tensorial, so none.
    q11 = sum(g0[i,j]*e1[i]*e1[j] for i in range(4) for j in range(4)); q12 = sum(g0[i,j]*e1[i]*e2[j] for i in range(4) for j in range(4)); q22 = g0[3,3]
    b11, b12, b22 = B(e1, e1, dke1, dke1), B(e1, e2, dke1, dke2), B(e2, e2, dke2, dke2)
    det = q11*q22-q12**2
    return (q22*b11-2*q12*b12+q11*b22)/det
# To first order in eta the cut S_eta (speed v = sqrt(Sigma_+) along n + nu) is a cut v = const: with xi = d_v + Omega d_phi and
# surface gravity kappa, xi = kappa lam (n+nu) at the affine distance lam = eta sqrt(Sigma_+) from S_0. theta_minus() uses the normal k with
# g(xi,k) = -1; theta_-(S_eta) uses g(n+nu, k) = -2. So theta_-(S_eta) = 2 kappa lam theta_minus, and it must be -2 eta h.
kappa = (rp-rm)/(2*(rp**2+a**2)); ok = True
for t in ('0.3', '0.8', '1.3'):
    th = mp.mpf(t); tm = theta_minus(lambda q: mp.mpf(0), th); D = (rp**2+a**2)**2
    h = (rp-rm)/2*(4*rp*(rp**2+a**2)-a**2*(2*rp-2)*mp.sin(th)**2)/(2*D)/mp.sqrt(Sp(th))
    good = tm < 0 and abs(-kappa*mp.sqrt(Sp(th))*tm-h) < mp.mpf(10)**(-15); ok = ok and good
    print(f"(b) theta = {t}: theta_- of the cut v = const = {mp.nstr(tm, 8)}; -kappa sqrt(Sigma_+) theta_- = {mp.nstr(-kappa*mp.sqrt(Sp(th))*tm, 15)}, h = {mp.nstr(h, 15)}")
print("(b) theta_- < 0 and h recovered from the 4-metric:", bool(ok))
