"""Exact checks for the Chen-Hong-Teo family near the balanced rings (all five variables x,y,mu,nu,lambda free).
After the constant rescaling phi=phi'/r1, psi=psi'/r2 every orbit component is a rational function of (x,y,m,n,l).
part 'alg'  : (a) poles at H(y,x)=0 cancel; (b) axis conditions; (d) cone constants 1,1,kE and the flat-end normalisation
part 'hor'  : (c) G(K,.)=0 on y=-1/m for all x
part 'kappa': -G(K,K) = (1+m y) S_K and the surface gravity equals the closed form, identically in x,m,n,l
(Ricci-flatness: verify_cht_ricci_modp.py.)  Run in parallel:  for p in alg hor kappa; do python3 verify_cht_exact.py $p & done; wait"""
import sys, time
import sympy as sp, flint
import cht_metric as C
t0 = time.time(); part = sys.argv[1]
ctx = flint.fmpz_mpoly_ctx.get(['x', 'y', 'm', 'n', 'l'], 'degrevlex')
X, Y, M, N, L = ctx.gens()
one = ctx.constant(1)
def polys():
    P = {}
    for k, e in dict(Hxy=C.Hf(C.x, C.y), Hyx=C.Hf(C.y, C.x), Fxy=C.Fnum(C.x, C.y), Fyx=C.Fnum(C.y, C.x), o=C.o_ring, jj=C.jj, Ph=C.Ph, Ps=C.Ps, Xi=C.Xi).items():
        P[k] = eval(str(e), {'x': X, 'y': Y, 'm': M, 'n': N, 'l': L})
    return P
def exact(num, den, name):
    q, r = divmod(num, den); ok = (r == 0); print("  %-34s %s  (%.1f s)" % (name, ok, time.time()-t0), flush=True); assert ok; return q
# y=-1/m.  Clear denominators: substitute y -> -1/m and multiply by powers of m.
def atH(p):
    out = ctx.constant(0); d = p.degrees()[1]
    for (i, j, k, r, s), c in p.to_dict().items(): out += ctx.from_dict({(i, 0, k+d-j, r, s): c*(-1)**j})
    return out, d                              # p(x,-1/m) = out/m^d
if part in ('alg', 'hor', 'kappa'):
    P = polys(); Hxy, Hyx, Fxy, Fyx, o, jj, Ph, Ps, Xi = [P[k] for k in ('Hxy', 'Hyx', 'Fxy', 'Fyx', 'o', 'jj', 'Ph', 'Ps', 'Xi')]
    print("  terms: Hxy %d, Fxy %d, Fyx %d" % (len(Hxy), len(Fxy), len(Fyx)), flush=True)
    # r1^2 = A1/B1, r2^2 = A2/B2, r1 r2 = r12 r3, r12 = A12/B12
    A1 = 2*L*(L-M)*(1+L)*(1-L*M)*Ph*Xi; B1 = (1-L)*(1-M*N)*Ps
    A2 = 2*N*L*(1-L*L)*Ph*Ps*Xi; B2 = 1-M*N
    A12 = 2*L*(1+L)*Ph*Xi; B12 = 1-M*N
    # true (unscaled) components: G_phiphi = -[ (m+n)^2 r1^2 (1+y)^2 o^2 + F(x,y) Hxy ]/(Hxy Hyx), F(x,y) = 2 Fxy/(m n (1-m n) Ph (x-y)^2)
    Dph = M*N*Ph*(X-Y)**2                       # common factors: r1^2 = A1/((1-l)(1-mn)Ps)
    Nphph = (M+N)**2*A1*(1+Y)**2*o**2*Dph+2*Fxy*Hxy*(1-L)*Ps      # over (1-l)(1-mn)Ps Dph Hxy Hyx ; G_phiphi = -Nphph/...
    Npsps = (M+N)**2*A2*(1-X*X)**2*Y*Y*Dph-2*Fyx*Hxy              # over (1-mn) Dph Hxy Hyx ;        G_psipsi = -Npsps/...
    # G_phipsi = -[ (m+n)^2 r1 r2 (1+y) o (1-x^2) y + J Hxy ]/(Hxy Hyx), divided by r3:
    Nphps = (M+N)**2*A12*(1+Y)*o*(1-X*X)*Y*Ph*(X-Y)+2*(M+N)*(1-X*X)*(1-Y*Y)*jj*Hxy   # over (1-mn) Ph (x-y) Hxy Hyx
if part == 'alg':
    a = exact(Nphph, Hyx, "G_phiphi: H(y,x) cancels"); b = exact(Npsps, Hyx, "G_psipsi: H(y,x) cancels"); c = exact(Nphps, Hyx, "G_phipsi: H(y,x) cancels")
    a1 = exact(a, 1+Y, "G_phiphi=0 on y=-1"); exact(c, (1+Y)*(1-X*X), "G_phipsi=0 on y=-1, x=+-1"); b1 = exact(b, 1-X*X, "G_psipsi=0 on x=+-1")
    # G_phiphi = -a1 (1+y)/((1-l)(1-mn)Ps Dph Hxy), Lambda = 2(1-m)^2(1-n) Hxy/((1-l)(1-mn) Ph Ps (x-y)^2)
    def sub(p, **kw): return p.compose(*[kw.get(v, g) for v, g in zip('xymnl', (X, Y, M, N, L))], ctx=ctx)
    m1 = ctx.constant(-1)
    # y=-1: e=-1-y, S = a1/((1-l)(1-mn)Ps Dph Hxy);  1 = 2(1-m)(1-n) S/(4 Lambda)
    lhs = 2*(1-M)*(1-N)*sub(a1, y=m1)*Ph*(X+1)**2; rhs = 4*2*(1-M)**2*(1-N)*sub(Dph, y=m1)*sub(Hxy, y=m1)**2
    print("  cone constant 1 on y=-1:", lhs == rhs); assert lhs == rhs
    # x=+-1: G_psipsi = -b1 (1-x^2)/((1-mn) Dph Hxy) = (1-+x) S, S = -2 b1/((1-mn)Dph Hxy);  kappa^2 = 2(1+-m)(1+-n) S/(4 Lambda)
    for sgn, tgtn, tgtd in ((1, (1+M)**2*(1-L)*(1+N)*Ps, (1-M)**2*(1+L)*(1-N)*Xi), (-1, one, one)):
        s = ctx.constant(sgn)
        nu_ = -2*(1+sgn*M)*(1+sgn*N)*2*sub(b1, x=s)*(1-L)*Ph*Ps*(s-Y)**2; de = 4*2*(1-M)**2*(1-N)*sub(Dph, x=s)*sub(Hxy, x=s)**2
        ok = (nu_*tgtd == de*tgtn); print("  cone constant on x=%+d equals %s:" % (sgn, "kE" if sgn == 1 else "1"), ok); assert ok
    # flat end: x=-1+e p, y=-1-e q (e->0): G_phiphi/a^2 -> 1, a^2 = L2 (y^2-1)/(x-y)^2, L2 = 2(1-m)(1-n)/(1-mn); same for psi
    ax = -1*one
    v1 = sub(a1, x=ax, y=ax); h0 = sub(Hxy, x=ax, y=ax)
    ok1 = (v1*(1-M*N) == (1-L)*(1-M*N)*Ps*M*N*Ph*h0*2*2*(1-M)*(1-N)); ok2 = (-1*sub(b1, x=ax, y=ax)*(1-M*N) == (1-M*N)*M*N*Ph*h0*2*(1-M)*(1-N))
    print("  flat normalisation of the end (phi, psi planes):", ok1, ok2, "; G_tt -> -1:", sub(Hxy, x=ax, y=ax) == sub(Hyx, x=ax, y=ax)); assert ok1 and ok2
    # meridional part: Lambda = Lampref H(x,y)/(x-y)^2 against L2/(x-y)^2 [dx^2/(1-x^2)+dy^2/(y^2-1)], G(x) = (1-x^2)(1+m x)(1+n x):  Lampref H(-1,-1)/((1-m)(1-n)) = L2
    ok3 = (h0 == (1-N)*(1-L)*Ph*Ps); print("  flat normalisation of the end (meridional part):", ok3); assert ok3
if part == 'hor':
    # K = T + O1 d_phi + O2 d_psi;  G(K,T)=0: -Hyx + (m+n)[r1 O1 (1+y) o + r2 O2 (1-x^2) y] = 0 on the horizon
    # closed forms: r1 O1 = l(l-m)(1-l m) Xi ... computed as exact rational functions
    P1 = (C.l-C.m)*(1-C.l*C.m)/(1-C.m); P2 = C.n*(1-C.l)*C.Ps*(1+C.m)/(C.m+C.n)
    assert sp.cancel(P1**2/(C.R1sq*C.Om_ring2)) == 1 and sp.cancel(P2**2/(C.R2sq*C.Om_pol2)) == 1
    p1n, p1d = (L-M)*(1-L*M), 1-M; p2n, p2d = N*(1-L)*Ps*(1+M), M+N
    def frac0(terms, name):                        # sum num/den == 0 on the horizon
        tot, den = ctx.constant(0), one
        for nu_, de in terms: tot, den = tot*de+nu_*den, den*de
        t, _ = atH(tot); ok = (t == 0); print("  %-26s %s (%.1f s)" % (name, ok, time.time()-t0), flush=True); assert ok
    frac0([(-1*Hyx, one), ((M+N)*(1+Y)*o*p1n, p1d), ((M+N)*(1-X*X)*Y*p2n, p2d)], "G(K,T)=0 on y=-1/m:")
    # On the horizon G(K,phi) = -(G(K,T) om_phi) + [-F(x,y) O1 - J O2]/Hyx, so need F(x,y) O1 + J O2 = 0, and J O1 = F(y,x) O2.
    # multiply the first by r1, the second by r2: r1 O1 = P1, r1 J O2 = (r1 r3) jhat O2; r1 r3 O2 = r1 r2 r3... use r3 = r1 r2/r12
    jn, jd = 2*(M+N)*(1-X*X)*(1-Y*Y)*jj, (1-M*N)*Ph*(X-Y)
    fd = M*N*(1-M*N)*Ph*(X-Y)**2
    # r1*(J O2) = jhat r1^2 (r2 O2)/r12 ; r2*(J O1) = jhat r2^2 (r1 O1)/r12
    frac0([(2*Fxy*p1n, fd*p1d), (jn*A1*p2n*B12, jd*B1*p2d*A12)], "G(K,phi)=0 on y=-1/m:")
    frac0([(jn*A2*p1n*B12, jd*B2*p1d*A12), (-2*Fyx*p2n, fd*p2d)], "G(K,psi)=0 on y=-1/m:")
if part == 'kappa':
    # -G(K,K) = Hyx/Hxy w^2 + [F(x,y) O1^2 + 2 J O1 O2 - F(y,x) O2^2]/Hyx,  w = 1-om_phi O1-om_psi O2,  r1 O1 = P1, r2 O2 = P2, r3 = r1 r2/r12
    P1n, P1d = (L-M)*(1-L*M), 1-M; P2n, P2d = N*(1-L)*Ps*(1+M), M+N
    Wn = Hyx*P1d*P2d-(M+N)*((1+Y)*o*P1n*P2d+(1-X*X)*Y*P2n*P1d)           # w = Wn/(Hyx P1d P2d)
    # O1^2 = P1^2 B1/A1, O2^2 = P2^2 B2/A2, J O1 O2 = jhat P1 P2 B12/A12, jhat = jn/jd, F = 2 Fnum/(fd)
    jn, jd = 2*(M+N)*(1-X*X)*(1-Y*Y)*jj, (1-M*N)*Ph*(X-Y); fd = M*N*(1-M*N)*Ph*(X-Y)**2
    # common denominator of the bracket: fd * A1 A2 / (2 l (1+l) Ph Xi) =: fd*Q with A1 = A12 (l-m)(1-l m), A2 = A12 n (1-l) Ps
    a1, a2 = (L-M)*(1-L*M), N*(1-L)*Ps
    br = 2*Fxy*P1n**2*P2d**2*B1*a2+2*jn*M*N*(X-Y)*P1n*P1d*P2n*P2d*B12*a1*a2-2*Fyx*P2n**2*P1d**2*B2*a1   # over fd*A12*a1*a2*P1d^2 P2d^2
    num = Wn**2*fd*A12*a1*a2+br*Hxy                                         # -G(K,K) = num/(Hxy Hyx fd A12 a1 a2 P1d^2 P2d^2)
    num = exact(num, Hyx, "-G(K,K): H(y,x) cancels"); S = exact(num, 1+M*Y, "-G(K,K) = (1+m y) S_K")
    # kappa^2 = m^2 (1/m^2-1)(1-n/m) S_K/(4 Lambda) at y=-1/m;  Lambda = 2(1-m)^2(1-n) Hxy/((1-l)(1-mn) Ph Ps (x-y)^2)
    kn = ((M-N)*(1-L)*(1+M))**2*2*(1-M*N)*Ph*Ps; kd = 16*((M+N)*(1-M)*Xi)**2*L*(1+L)*(1-N)
    lhs = (1-M*M)*(M-N)*S*(1-L)*(1-M*N)*Ph*Ps*(X-Y)**2*kd; rhs = M*4*2*(1-M)**2*(1-N)*Hxy**2*fd*A12*a1*a2*P1d**2*P2d**2*kn
    tt, _ = atH(lhs-rhs); print("  kappa^2 = closed form (exact, all x,m,n,l):", tt == 0, " (%.1f s)" % (time.time()-t0)); assert tt == 0
print("part %s done in %.1f s" % (part, time.time()-t0))
