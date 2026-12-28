"""Certificate of hypothesis (H_N) for N = 4096 on I = [t_*-.57/N, t_*-.54/N] (Part 5).  Every number below is a decimal constant; each stage proves, in Arb ball
arithmetic, that the computed enclosure is strictly better than the constant, and the last stage uses only the constants.
Printed bounds are rounded outward.  Usage: certify_4096.py [stage ...]   stages: polynomials contact exterior interior overlap residual join   (default: all; 16 processes)"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from flint import arb
import flint
from arbring import dn, up
C = dict(CT="-0.3285", CV="-0.0570", PMIN="0.3700", H=("1.1750", "1.0045"), HMIN=("0.829", "0.968"), CC=("2.330", "4.830"), K0="0.4220", LOSS="0.9750", J1=("0.7020", "1.4600"), J2=("0.0456", "8.9000"),
         EXT="0.5", ERES="0.00125", LCU="0.98", EPS="0.0181", ETA="0.14", GAMMA="0.17", DELTA="0.03", BETA="1.1", CM="0.05", M="0.0537")
N = 4096; w = ("0.23284483", "0.08356263"); al = ("0.78", "0.90"); l = ("0.18", "0.30")
def check(name, ok, info=""):
    print("   %-62s %s  %s" % (name, "PROVED" if ok else "FAILED", info), flush=True)
    if not ok: raise RuntimeError("not proved: "+name)
def polynomials():
    """rebuild all exact polynomials from the metric of hep-th/0612005 and compare with the cached files"""
    import contextlib, io, ringpoly, ringadm
    old = ringpoly.load(), ringadm.load()
    with contextlib.redirect_stdout(io.StringIO()): new = ringpoly.build(), ringadm.build()
    norm = lambda P: {k: (e, {m: sorted(L) for m, L in T.items()}) for k, (T, e) in P.items()}
    check("exact polynomials rebuilt from the metric, identical to the files", all(norm(a) == norm(b) for a, b in zip(old, new)))
def contact():
    import contact as c; old = flint.ctx.prec; flint.ctx.prec = 200; x0, j0, t0 = c.newton(arb("-0.26627094"), arb("0.6349773"), arb("0.94585054")); r = arb(c.R_TIGHT); ok = c.krawczyk(x0, j0, t0, (r, r, r))[0]
    check("contact enclosed; .945850540797048463205 < t_* < ...2075", ok and bool(arb("0.9458505407970484632050") < t0-r) and bool(t0+r < arb("0.9458505407970484632075")), "t_* = "+c.printed(t0))
    ok, nb = c.unique_on_D(x0, j0, t0); check("no other zero of (P, P_x, P_j) in D for .9458505407970484632 <= t <= t_*", ok, "%d boxes" % nb)
    ok, wt = c.decreasing_on_D(x0, j0, t0); flint.ctx.prec = old; check("d_t p < 0 on D for t in [t_*-.57/N, t_*], Hess p > 0 near the contact", ok, "d_t p < "+up(wt, 4))
def exterior():
    import run_exterior as r; R = r.main(16, C['EXT'], N, 16); check("(A1) loss < 1/2 of ell P on {s_D >= 1}, ell >= 4096", all(q[5] < 0.5 for q in R))
def interior(grid=48):
    import run_interior as r; o = r.run(grid, 1, 16); print("   grid %d^2 on D" % grid)
    check("lambda_min tensor matrix (with and without Z0) > %s" % C['CT'], bool(o['cT'] > arb(C['CT'])) and bool(o['cT0'] > arb(C['CT'])), dn(o['cT'])+" "+dn(o['cT0']))
    check("lambda_min covector matrix (with and without Z0) > %s" % C['CV'], bool(o['cV'] > arb(C['CV'])) and bool(o['cV0'] > arb(C['CV'])), dn(o['cV'])+" "+dn(o['cV0']))
    check("N(P-V_alpha) > %s" % C['PMIN'], bool(o['pmin'] > arb(C['PMIN'])), dn(o['pmin']))
    for i in (0, 1):
        check("%s < H_%d < %s" % (C['HMIN'][i], i+1, C['H'][i]), bool(o['H%d' % i] < arb(C['H'][i])) and bool(o['Hmin%d' % i] > arb(C['HMIN'][i])), dn(o['Hmin%d' % i])+" "+up(o['H%d' % i]))
        check("|C_%d| < %s on the overlap (tensors and covectors)" % (i+1, C['CC'][i]), bool(o['CT%d' % i] < arb(C['CC'][i])) and bool(o['CV%d' % i] < arb(C['CC'][i])), up(o['CT%d' % i])+" "+up(o['CV%d' % i]))
def overlap():
    import run_overlap as r; o = r.overlap(32, 128, 16)
    check("%s < J_1 < %s" % C['J1'], bool(o['J1min'] > arb(C['J1'][0])) and bool(o['J1max'] < arb(C['J1'][1])), dn(o['J1min'])+" "+up(o['J1max']))
    check("%s < J_2 < %s" % C['J2'], bool(o['J2min'] > arb(C['J2'][0])) and bool(o['J2max'] < arb(C['J2'][1])), dn(o['J2min'])+" "+up(o['J2max']))
    check("4r+(12K0^2+2|Riem|)/N < %s on the overlap" % C['LOSS'], bool(o['loss'] < arb(C['LOSS'])), up(o['loss'])); check("K_0 < %s on the overlap" % C['K0'], bool(o['K0'] < arb(C['K0'])), up(o['K0']))
def residual(grid=48):
    import residual as r
    for side, sg in ((-1, "0.54"), (1, "0.57")):
        q = r.residual(os.path.join(HERE, "ring_packets_4096.txt"), side, grid); E = q['E']; lam = q['lam']; m = arb(C['ETA'])*arb(C['ERES'])/arb(C['CM'])
        check("sigma=%s: |E| < %s, l_c(u) > %s, eps < %s" % (sg, C['ERES'], C['LCU'], C['EPS']), bool(E < arb(C['ERES'])) and bool(q['lcu'] > arb(C['LCU'])) and bool(q['eps'] < arb(C['EPS'])), "|E|<%s l_c(u)>%s" % (up(E), dn(q['lcu'])))
        check("sigma=%s: lambda %s eta |E|/c_M" % (sg, "< -" if side < 0 else "> +"), bool(lam < -m) if side < 0 else bool(lam > m), "lambda=%s eta|E|/c_M<%s" % (lam.str(9, radius=False), up(m)))
def join(n=256):
    a = {k: (arb(v) if isinstance(v, str) else tuple(arb(q) for q in v)) for k, v in C.items()}; W, A, L = [arb(v) for v in w], [arb(v) for v in al], [arb(v) for v in l]; d = a['DELTA']
    osc = sum(((A[i]-d)*W[i] for i in (0, 1)), arb(0)); gap = [2*(A[i]-d)*W[i] for i in (0, 1)]
    check("lift eta <= gamma and eta <= 2(alpha_i-delta)w_i", bool(a['ETA'] <= a['GAMMA']) and all(bool(a['ETA'] < g) for g in gap))
    mT = a['CT']+osc+a['ETA']-2*a['ETA']*a['EPS']; m2 = a['CT']+osc+a['PMIN']; mV = a['CV']+osc; m = a['M']
    check("masses m1, m2, m3 > m = %s > c_M" % C['M'], bool(mT > m) and bool(m > a['CM']) and bool(m2 > m) and bool(mV > m), "%s %s %s ; c_M=%s" % (dn(mT), dn(m2), dn(mV), C['CM']))
    lo = a['BETA']*arb.min(a['J1'][0], a['J2'][0]); hi = a['BETA']*arb.max(a['J1'][1], a['J2'][1]); worst = None
    for i in (0, 1):
        for e in (lo, hi):
            for q in range(n):
                s = (arb(q)+arb("0.5"))/(2*n)+arb("0.5")+arb(0, arb(1)/(4*n)); y = 2*s-1; ps = y*y; ch = 1-ps; p = 4*y; v = N*(W[i]*L[i]*s)**2; k = a['H'][i]*p*p/(N*L[i]**2)
                I = ch*ch*(m+d*v)-k-a['CC'][i]*p*ch/(N*L[i]); O = ps*ps*(a['PMIN']+A[i]*v-a['LOSS'])-k-4*a['K0']*a['H'][i].sqrt()*p*ps/(N*L[i]); T = (I+e*O-a['CM']*(ch*ch+e*ps*ps)**2).lower()
                worst = T if worst is None else arb.min(worst, T)
    check("joining inequality on 1/2 <= s_D <= 1 (2 directions, 2 endpoints)", bool(worst > 0), "minimum > "+dn(worst))
if __name__ == "__main__":
    st = sys.argv[1:] or ["polynomials", "contact", "exterior", "interior", "overlap", "residual", "join"]; t0 = time.time()
    for s in st: print(s, flush=True); t1 = time.time(); globals()[s](); print("   (%.1f s)" % (time.time()-t1))
    print("all requested stages passed; total %.1f s" % (time.time()-t0))
