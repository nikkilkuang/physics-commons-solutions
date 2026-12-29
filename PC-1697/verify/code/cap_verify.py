"""The rigorous part of the computer-assisted existence proof (ball arithmetic; everything a proof depends on is in this file, cap_tm.py and cap_sys.py).
verify:     amplitudes a = ac+ah p, |p|<=1
verify_la:  delta = 1/a = dc+dh p, |p|<=1, delta>0 (large amplitudes), with core_lemma for the vacuum core
Each returns (True, info) if for EVERY p in [-1,1] there is a parameter vector xi in [-1,1]^3 whose solution satisfies all boundary conditions."""
from fractions import Fraction
from flint import arb_mat
from cap_tm import *
from cap_sys import *
from cap_sys import _kr
def exact_steps(ys, parts, n):
    """decreasing grid with exactly representable steps, one table of n candidate functions (value and 3 xi-derivatives) for every step"""
    assert all(Fraction(a)-Fraction(b) == Fraction(a-b) and a > b for a, b in zip(ys[:-1], ys[1:])); assert len(parts) == len(ys)-1 and all(len(P) == n and all(len(c) == 4 for c in P) for P in parts)
def ident(n): return [arb(int(i == j)) for i in range(n) for j in range(n)]
def propagate(rhs, v, ypos, h, e, tb, n, jac_args, sub=4, kf=None, nk=32):
    """dv/dsigma = -h rhs(y0-h sigma, v).  v: candidate (list of TM), e: bounds of |true-v| at sigma=0, tb: tube.  With D = defect of v and M >= |-h d rhs| (diagonal: positive part of the signed
    entry) on the tube, |true-v|' <= M |true-v|+|D|.  Returns (bounds at sigma=1, defects, largest Kretschmann scalar); valid if bounds < tb (they increase with sigma)."""
    one = ident(n); g = rhs(var_sigma(ypos, -h), v); D = [up((dsig(v[i])+g[i]*arb(h)).sup()) for i in range(n)]; ha = arb(h); y0 = arb(ypos); kr = Z0
    for m in range(sub):
        V = [Dual(rng(v[i], tb[i], m, sub), one[i*n:(i+1)*n]) for i in range(n)]; yb = y0-ha*arb((2*m+1)/(2*sub), 1/(2*sub)); G = jac_args(Dual(yb, [Z0]*n), V)
        M = [up(G[i].g[k]) if i != k else (-G[i].g[k]).max(Z0).abs_upper() for i in range(n) for k in range(n)]; E = arb_mat(n, n, [x*ha/sub for x in M]).exp()
        e = [up(sum((E[i, k]*(e[k]+D[k]/sub) for k in range(n)), Z0)) for i in range(n)]
    if kf is not None:
        for m in range(nk): kr = kr.max(up(kf(y0-ha*arb((2*m+1)/(2*nk), 1/(2*nk)), [rng(v[i], tb[i], m, nk) for i in range(n)])))
    return e, D, kr
def conditions(F, r, share):
    """|F_i - r xi_i| <= share*r on the whole cube?  Then xi -> xi-F(xi)/r maps the cube into itself"""
    dev = []
    for i in range(3): xi = [None]*4; xi[1+i] = fmpz_poly([toint(r)]); dev.append(up((F[i]-TM(xi)).sup()))
    return all(x <= arb(share)*arb(toint(r))*ULP for x in dev), max(float(x/r) for x in dev)
def verify(ac, ah, q, cd, r, tube=1e-5, sub=4, verbose=False, trace=None):
    q = arb(q[0])/q[1]; s0 = cd['s0']; t0 = s0*s0; rt = arb(tube); floor = arb(2)**(34-SB); tubes = lambda v: [up(rt*x.sup()+floor) for x in v]; r = arb(r); exact_steps(cd['ys'], cd['parts'], 10); assert len(cd['A']) == 11 and Fraction(s0)**2 == Fraction(t0) and cd['ys'][0] == 1 and cd['ys'][-1] == 0
    # ---- region A: t=t0 sigma, 0<=sigma<=1.  Integral form of the singular equations: |w_i| <= sup|rhs|/LAM_i (i<6), <= sup|rhs| t0/2 (i>=6); fixed point e >= M e+d
    v = [cand(c) for c in cd['A']]; x0 = [at0(x) for x in v]; assert iszero(x0[7]) and iszero(x0[10]-x0[9])          # f2=0 and Zh=Y on the axis; Y, f1, u on the axis are the parameters
    uc = lo(ball(x0[8]))
    if not (uc > 0 and ball(x0[9]) > 0): return False, "u_c > 0 (W is not zero), Y_c > 0"
    S = rhsA(var_sigma(0.0, t0), v, q); d = []; n = 11
    for i in range(11): D = 2*times_sigma(dsig(v[i]))+LAM[i]*v[i]-S[i] if i < 6 else dsig(v[i])*(arb(2)/arb(t0))-S[i]; d.append(up(D.sup()/LAM[i]) if i < 6 else up(D.sup()*arb(t0)/2))
    tb = tubes(v); one = ident(n); V = [Dual(rng(v[i], tb[i]), one[i*n:(i+1)*n]) for i in range(n)]; J = rhsA(Dual(arb(t0)*arb(.5, .5), [Z0]*n), V, q); K0 = Z0
    M = [[up(J[i].g[j]*(arb(1)/LAM[i] if i < 6 else arb(t0)/2)) for j in range(n)] for i in range(n)]; e = arb_mat(n, n, [arb(int(i == j))-M[i][j] for i in range(n) for j in range(n)]).solve(arb_mat(n, 1, [2*x+1e-6*b*rt for x, b in zip(d, tb)])); e = [up(e[i, 0]) if e[i, 0] > 0 else None for i in range(n)]
    if None in e or not all(e[i] < tb[i] and e[i] > sum((M[i][j]*e[j] for j in range(n)), Z0)+d[i] for i in range(n)): return False, "axis: M norm %.2f" % max(sum(float(x) for x in row) for row in M)
    for m in range(32): K0 = K0.max(up(kretA(arb(t0)*arb((2*m+1)/64, 1/64), [rng(v[i], tb[i], m, 32) for i in range(n)], q)))
    for _ in range(60): e = [up(sum((M[i][j]*e[j] for j in range(n)), Z0)+d[i]) for i in range(n)]                    # still upper bounds, because e is one
    if verbose: print("  axis: defect %.1e, error bound %.1e" % (max(float(x) for x in d), max(float(x) for x in e)))
    vb = A_to_C(arb(s0), arb(t0), [at1(x) for x in v]); s = arb(s0); e = [e[9], e[6], e[7], s*e[3], s*e[4], e[8], s*e[5], arb(t0)*e[10], s*(e[0]+e[1]+e[2]), s*e[2]+e[9]/2]; e = [up(x) for x in e]
    # ---- region C: y from 1 to 0
    n = 10; ys = cd['ys']; dm = 0.0; K1 = Z0; f = lambda y, x: rhsC(y, x, q)
    for j, P in enumerate(cd['parts']):
        v = [cand(c) for c in P]; e = [up(e[i]+(at0(v[i])-vb[i]).sup()) for i in range(n)]; tb = tubes(v); e, D, k = propagate(f, v, ys[j], ys[j]-ys[j+1], e, tb, n, f, sub, lambda y, x: kretC(y, x, q)); K1 = K1.max(k); dm = max([dm]+[float(x/t.sup()) for i, (x, t) in enumerate(zip(D, v)) if i != 6])
        if not all(x < b for x, b in zip(e, tb)): return False, "tube left at step %d" % j
        vb = [at1(x) for x in v]
        if trace is not None: trace.append((ys[j+1], vb, e))
        if verbose == 2: print("  %2d y=%.4f relative error bounds" % (j, ys[j+1]), " ".join("%.0e" % float(x/t.sup()) for x, t in zip(e, vb)))
    # ---- y=0: W=0 (u=0), flat boundary metric (Z=1), amplitude (phi^2=a^2 Yh)
    Y, f1, f2, e1, e2, u, w, Z, k, tau = [TM(vb[i].c, up(vb[i].e+e[i])) for i in range(n)]; a = var_p(ac, ah); ok, dev = conditions([u, Z-1, (f1*f1+f2*f2-a*a*Y)*(1/arb(ac)**2)], r, 1)
    return ok, dict(dev=dev, rel=max(float(x/t.sup()) for x, t in zip(e, vb) if t.sup() > 1e-3), defect=dm, steps=len(cd['parts']), K=float(K0.max(K1).upper())*1.0000001, u_c=float(uc)*.9999999)
# ======================================================================== large amplitudes
def lo(x): return x.lower()
def hi(x): return x.upper()
def mx(*a):
    r = a[0]
    for x in a[1:]: r = r.max(x)
    return r
def cells(a, b, n): w = (b-a)/n; return [arb(a)+w*(i+arb(.5, .5)) for i in range(n)]
class Fail(Exception): pass
def need(c, s):
    if not c: raise Fail(s)
def core_lemma(q, dlo, dhi, b0, U, cmax, wref, xM, x1, theta=.95, tau=1e-3, eta=1e-9, n=128):
    """Lemma 8.1.  Uniform in 0<delta<=dhi (only the contraction factor uses delta>=dlo).  b0, U: balls containing the parameters b0=1/z0 and U=delta u(axis); cmax >= c0;
    wref >= |w| of the reference (vacuum) solution on [xM,x1].  z=1/beta=delta x.  Region II: 1<=z<=z0 (next to the axis), region I: delta xM<=z<=1.  Hatted quantities are multiplied by powers of delta.
    Returns bounds of the deviations from the vacuum data at x=xM."""
    th, ta, et = arb(theta), arb(tau), arb(eta); d = arb(dhi); xM = arb(xM); x1 = arb(x1); one = arb(1); z0 = 1/b0; C0 = b0-b0**3; z02 = hi(z0*z0); lz = hi(z0.log()); h0 = lambda z: 1-z*z+C0*z**3
    need(wref <= 1, "|w| <= 1 for the reference solution"); need(C0 > 0 and 9*C0 < 4 and z0 > 1 and z0*z0 < 2, "z0"); need(z0*C0*3 < 2, "h' < 0 on (0,z0]"); need(d*x1 < 1 and x1 > xM, "x1")
    Qm, Qp = lo(q*U)-q*et, hi(q*U)+q*et; Qm = lo(Qm); Qp = hi(Qp); need(Qm > 0, "Q"); lam = lo(th*Qm); a2 = lo(2*lam)          # delta Q in [Qm,Qp]; A=|f|^2 grows at least like exp(-a2 x)
    n2 = hi(Qp*(Qp*Qp+d*d).sqrt()); q1 = hi(d+Qp)                                                                         # delta^2 |nu|^2, delta (1+Q)
    need(n2 <= 4*Qp*Qp, "|N| <= 2 delta Q")
    zII = cells(one, hi(z0), n); hII = [h0(z).max(Z0) for z in zII]; km = lo((C0-et).sqrt()); k11 = hi((C0+et).sqrt())       # k2>=km in region I, k2<=k11 in region II
    K23 = arb(1.51); C3 = hi((1+ta)*n2/(th*Qm)); C4 = hi((1+ta)/(2*th)); CJ = hi(C3+Qp*C4); S0 = mx(hi(d*d+Qp*Qp), hi(C3*C3/(km*km)))
    low = lambda L: -mx(*[hi(-x) for x in L])
    g2 = low([3-z*z-2*h-3*et for z, h in zip(zII, hII)]); need(g2 > 0, "g2"); kap = low([z*z-arb(1.5)*C0*z**3-3*et for z in zII]); need(kap > 0, "k2' > 0 in region II"); s1 = hi((2*lz/kap).sqrt())
    g3 = low([(arb(4.5)-arb(1.5)*z*z-arb(3.5)*h-9*et)/hi((h+et).sqrt()) for z, h in zip(zII, hII)]); need(g3 > 0, "g3")
    L2 = hi((1+ta)*n2*z02/g2); L1 = hi((1+ta)*Qp*z02/g2); Ks = lo(g2/(2*th*Qp*z02)); need(d*Ks < km*km, "k_*")
    need(xM*a2 >= 4, "monotone envelope"); need(a2/d >= 10, "monotone in delta"); E = lambda m: hi(d**(-m)*(-(a2*(1/d-xM))).exp())        # sup over 0<delta<=dhi of delta^-m exp(-a2 (1/delta-xM)), m<=10
    I2 = hi(xM**2/a2+2*xM/a2**2+2/a2**3); I3 = hi(xM**3/a2+3*xM**2/a2**2+6*xM/a2**3+6/a2**4)                                  # int x^n exp(-a2 (x-xM)) dx
    def bounds(P):
        """P >= phi(x)^2 exp(a2 (x-xM)) for all x>=xM in the core, phi=|f|/x"""
        AII = z02*P; L3 = hi((q1+q*q*AII*E(1))*L2*L2/g3)
        SII = hi(AII*(arb(.5)*((d*d+Qp*Qp)*z02*E(4)+L2*L2*k11**2*E(6))+q1*L2*(k11**2+K23)*E(5))+arb(1.5)*q*q*L1*L1*k11**2*AII*AII*E(6)); muII = hi(2*AII*q1*L2*E(5)); BII = hi(q*q*L1*L1*k11**2*AII*AII*E(6)); dQII = hi(q*q*AII*L1*k11/Qm*E(2))
        BI = hi(q*q*C4*C4*xM**4*P*P/(km*km)); muI = hi(2*P*xM**3*CJ/km); SI = hi(arb(.5)*P*xM**4*S0+arb(1.5)*BI+P*xM**3*CJ*K23/(km*km)); SH = hi(P*xM**4*S0+BI); dQ = hi(q*q*C4*P*xM/(Qm*km))
        dU = hi(q*C4*P/(a2*km*km)+q*L1*AII*E(2)*lz); dC = hi(2*lz*SII); dh = hi(xM**3*P*((S0+3*q*q*C4*C4*P/(km*km))/a2+2*K23*CJ/(km*km*xM*a2))+(d*xM)**3*dC); dhmax = hi(dh+dC*z0**3)
        dE = hi(2*q*q*C4*C4*P*P*I3/km**4+2*CJ*K23*P*I2/km**4+2*q*q*L1*L1*AII*AII*E(6)*lz+2*K23*L3*AII*E(7)*s1); E1c = hi((d*d+Qp*Qp)*z02*AII*E(4)); mus = hi(2*L3*AII*E(7)*lz+2*CJ*P*I2/(km*km))
        return dict(AII=AII, SII=SII, SI=SI, BI=BI, muI=muI, SH=SH, dU=dU, dC=dC, dh=dh, dhmax=dhmax, dE=dE, E1c=E1c, mus=mus, dQ=dQ, muII=muII, BII=BII, dQII=dQII)
    # ---- first pass: the hypotheses hold as long as phi^2 < 8 cmax^2 exp(-a2 (x-xM)); the factor 1+1e-6 leaves room for c_+=(1+1e-7) cmax in the definition of 'good' data (Lemma 8.2)
    T2 = hi(8*cmax*cmax*(1+arb(1e-6))); b = bounds(T2); need(b['dU'] < et and b['dhmax'] < et and b['mus'] < arb(1e-7), "deviation")
    tiny = mx(hi(2*b['SI']+2*b['BI']+2*K23*b['muI']/km+b['dQ']), hi(2*b['SII']+2*b['BII']+b['muII']*(k11**2+K23)+b['dQII']), hi(b['muII']+b['SII']+b['SI']), b['E1c']); need(tiny < et, "tiny %s" % tiny)
    need((3+tiny)/(2-2*tiny) < K23, "K23"); need(3-z02-hi(C0)-4*et > 0, "k3 > 0"); need(Qm*z0 > th*d*(3+et), "start of the barrier for rho")
    for z in cells(arb(0), hi(z0), n): need(Qm*(1-th*th*(h0(z).max(Z0)+et)) > th*(d*(2*z-3*C0*z*z)+et), "rho barrier at z=%s" % z)
    lim = lo(ta*th*Qm/(4*(1+ta)*CJ*K23)); need(b['AII']*E(4)/Ks**2 < lim and xM**2*T2/km**4 < lim, "R barrier"); need(th/(1+ta) < 1/C4, "I barrier")
    # ---- Kretschmann scalar in the core: 24+12 C0^2 z^6 <= 24+12 (z0^2-1)^2 for the vacuum solution (D=z^2+h between 1 and z0^2, all other arguments 0); D deviates by less than 2 eta, the others by less than eta
    kv = [Dual(1+(z02-1)*arb(.5, .5)+arb(0, 2*et), ident(6)[:6])]+[Dual(arb(0, et), ident(6)[6*i:6*i+6]) for i in range(1, 6)]; dK = hi(sum((2*et*up(x) for x in _kr(*kv).g), Z0)); need(dK < arb(1e-6), "curvature in the core")
    # ---- contraction of w between x1 and xM:  d|dw|/dx >= (2 N1/sqrt(h)-2|h'/(4h)|) |dw| - pi
    L = x1-xM; G = Z0; am = Z0
    for x in cells(xM, x1, 64): hh = h0(d*x); ax = hi(abs(d*(-2*(d*x)+3*C0*(d*x)**2))/(4*lo(hh))); am = am.max(ax); G = G+L/64*lo(2*Qm/hi(h0(arb(dlo)*x)).sqrt()-2*ax)
    rho = lo(2*Qm-2*am); need(rho > 0 and G > 0, "contraction rate")
    def eps_w(P, b):
        dN = hi(q*(2*Qp+d)*b['dU']/(2*Qm)); dh = b['dhmax']; pi = 2*dN/km+2*Qp*2*dh/(2*km**3)+((arb(1.5)*dh+b['SI']+2*b['BI']+b['muI']*K23/km)/km**2+arb(1.5)*dh/km**4+b['muI']/km)/xM+arb(1.5)*b['dQ']/(km*xM); return hi((1+wref)*(-G).exp()+pi/rho), dN
    ew, _ = eps_w(T2, b); need(ew < arb(1e-6), "contraction %s" % ew)
    P1 = hi((cmax*(1+wref+ew))**2*(1+arb(1e-6))); b = bounds(P1); ew, dN = eps_w(P1, b)
    # ---- deviations of the data at xM
    dk2 = hi(b['dh']/(2*km)); dk3 = hi(b['dh']*(1/(2*km)+3/(4*km**3))+(b['SH']+b['muI'])/(2*km)*2+3*b['muI']/(2*km*km)*2); E0 = 2*b0/(3*b0*b0-1); rE = hi((b['dE']).exp()*(1+b['E1c']/(lo(3-z0*z0)))-1); dZ = hi((E0*(1+rE))**2*b['dh']+E0**2*(2*rE+rE**2))
    return dict(ew=ew, dN=dN, dU=b['dU'], W=hi(q*C4*P1/km), dZ=dZ, dkap=hi((2*dk2+b['muI']+dk3)/xM**2), dtau=hi(dk3/xM**3), G=lo(G), lam=lam, mus=b['mus'], tiny=tiny, dhmax=b['dhmax'], K=hi(24+12*(z02-1)**2+arb(1e-6)))
def strip(x): return TM(x.c)
def inv(A, x0, n=7):
    """1/A for a Taylor model: Newton iteration for the polynomial, then a rigorous bound of the residual"""
    B = TM([fmpz_poly([toint(x0)]), None, None, None])
    for _ in range(n): B = strip(B*(2-A*B))
    rho = (A*B-1).sup(); assert rho < arb(.5); return TM(B.c, up(B.sup()*rho/(1-rho)))
def verify_la(dc, dh, q, cd, r, tube=1e-5, sub=4, verbose=0, trace=None):
    q = arb(q[0])/q[1]; rt = arb(tube); floor = arb(2)**(34-SB); r = arb(r); g0, g1 = cd['g0'], cd['g1']; exact_steps(g0, cd['P0'], 6); exact_steps(g1, cd['P1'], 10); assert g0[-1] == g1[0] and g1[-1] == 0; xM, x1 = g0[-1], g0[0]
    dl = var_p(dc, dh); d2 = dl*dl; dball = arb(dc, dh); d2b = dball*dball; dlo = max(dc-dh, 0.0); dhi = dc+dh; assert Fraction(dc)+Fraction(dh) == Fraction(dhi) and Fraction(dc) >= Fraction(dh)
    b0, U = [cand(c) for c in cd['par'][:2]]; c0 = cand(cd['c0']); C0 = b0-b0*b0*b0; assert ball(c0) > 0
    # ---- stage 0: w on the vacuum background.  The reference solution starts at x1 with the candidate's own values of w; 1/sqrt(h), N1, N2, C0 start with their exact values
    v = [cand(c) for c in cd['P0'][0]]; w1, w2, p, N1, N2, C = [at0(x) for x in v]; hh = lambda x: 1-(dl*x)*(dl*x)+C0*((dl*x)*(dl*x)*(dl*x)); m = U*q
    hb = ball(hh(x1)); N1b = ball(N1); assert hb > 0 and N1b > 0 and ball(p) > 0; ep = up((p*p*hh(x1)-1).sup()/lo(hb).sqrt()); rN = up((N1*N1-N2*N2-m*m).sup()+(2*(N1*N2)+m*dl).sup()); eN = up(rN/lo(N1b)); eC = up((C-C0).sup())
    e = [Z0, Z0, ep, eN, eN, eC]; vb = [w1, w2, p, N1, N2, C]; wmax = Z0; F0_ = lambda y, x: rhs0(y, x, q, dl); J0_ = lambda y, x: rhs0(y, x, q, dball)
    for j, P in enumerate(cd['P0']):
        v = [cand(c) for c in P]; e = [up(e[i]+(at0(v[i])-vb[i]).sup()) for i in range(6)]; tb = [arb(1e-9)]*6; e, D, _ = propagate(F0_, v, g0[j], g0[j]-g0[j+1], e, tb, 6, J0_, sub); vb = [at1(x) for x in v]; wmax = wmax.max(up(v[0].sup()+v[1].sup()))
        if not all(x < b for x, b in zip(e, tb)): return False, "stage 0: tube left at step %d %s" % (j, [float(x) for x in e])
    if verbose: print("  stage 0: errors", " ".join("%.0e" % float(x) for x in e), "|w|<=%.3f" % float(wmax))
    w1, w2, p, N1, N2, C = [TM(vb[i].c, up(vb[i].e+e[i])) for i in range(6)]
    try: co = core_lemma(q, dlo, dhi, ball(b0), ball(U), c0.sup(), up(wmax+arb(1e-8)), xM, x1)
    except Fail as x: return False, "core lemma: "+str(x)
    if verbose: print("  core lemma:", {k: "%.1e" % float(x) for k, x in co.items()})
    # ---- data at xM: vacuum values as Taylor models, deviations of the true solution as errors.  f=c0(1-w) x, e=c0 N (1+w) x^2, Yh=1 (normalisation of x)
    h = hh(xM); k2 = h*p; z2 = (dl*xM)*(dl*xM); k3 = (p*(3-z2-h)).scale(.5); den = b0*b0*3-1; E0 = b0*2*inv(den, 1/float(ball(den).mid())); X = arb(xM); zero = TM([ZP, None, None, None]); cs = c0.sup(); Nb = up(N1.sup()+N2.sup()); ew, dN = co['ew'], co['dN']; e_ = up(cs*(Nb*ew+dN*(1+wmax+ew)))
    v0 = [zero+1, c0*(1-w1), -(c0*w2), c0*(N1*(w1+1)-N2*w2), c0*(N1*w2+N2*(w1+1)), U, zero, E0*E0*h, (k2*2+k3-3)*(1/X**2), (k3-1)*(1/X**3)-d2*(1/(2*X))]; pert = [Z0, up(cs*ew), up(cs*ew), e_, e_, co['dU'], co['W'], co['dZ'], co['dkap'], co['dtau']]
    vb = [TM(x.c, up(x.e+y)) for x, y in zip(v0, pert)]; e = [Z0]*10; dm = 0.0; K1 = Z0; trace.append((xM, vb, e)) if trace is not None else None; F1 = lambda y, x: rhsC(y, x, q, dl, d2); J1 = lambda y, x: rhsC(y, x, q, dball, d2b)
    for j, P in enumerate(cd['P1']):
        v = [cand(c) for c in P]; e = [up(e[i]+(at0(v[i])-vb[i]).sup()) for i in range(10)]; tb = [up(rt*x.sup()+floor) for x in v]; tb[6] = up(tb[6]+arb(1e-13)); e, D, k = propagate(F1, v, g1[j], g1[j]-g1[j+1], e, tb, 10, J1, sub, lambda y, x: kretC(y, x, q, d2b)); K1 = K1.max(k)
        dm = max([dm]+[float(x/t.sup()) for i, (x, t) in enumerate(zip(D, v)) if i != 6])
        if not all(x < b for x, b in zip(e, tb)): return False, "stage 1: tube left at step %d %s" % (j, ["%.0e" % float(x/t.sup()) for x, t in zip(e, v)])
        vb = [at1(x) for x in v]
        if trace is not None: trace.append((g1[j+1], vb, e))
        if verbose == 2: print("  %2d x=%.3f relative error bounds" % (j, g1[j+1]), " ".join("%.0e" % float(x/t.sup()) for x, t in zip(e, vb)))
    Y, f1, f2, e1, e2, u, w, Z, k, tau = [TM(vb[i].c, up(vb[i].e+e[i])) for i in range(10)]; ok, dev = conditions([u, Z-1, f1*f1+f2*f2-Y], r, .9)
    return ok, dict(dev=dev, rel=max(float(x/t.sup()) for x, t in zip(e, vb) if t.sup() > 1e-3), defect=dm, steps=len(cd['P0'])+len(cd['P1']), ew=float(co['ew']), pert=max(float(co[k]) for k in ('dU', 'W', 'dZ', 'dkap')), K=float(K1.max(co['K']).upper())*1.0000001, Kcore=float(co['K']))
