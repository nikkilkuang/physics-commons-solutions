"""Driver of the computer-assisted proof.
  python3 cap_run.py finite q=8/5 lo=.677 hi=8 out=cert/p16_a [w=.1]     covers the amplitudes lo<=a<=hi by intervals; every line PROVED is a theorem (cap_verify.verify returned True)
  python3 cap_run.py large q=8/5 cells=0,21,32,... out=cert/l16          delta=1/a in [n/4096, n'/4096] for consecutive entries of the list (cap_verify.verify_la)
  options of large: r = radius of the parameter box, xM = end of the vacuum core, x1 = start of the core integration in units of a
    used for the certificates: q=8/5 and 2: r=3e-8 (xM=29, x1=.96);  q=12/5: r=3e-8, x1=.90 for 1/a > 62/4096;  q=3/2: r=3e-11 xM=40 x1=.90, for 1/a > 62/4096 a shorter core (xM=38...35, x1=.93....97)
  environment: CAP_SB = number of bits of the polynomial coefficients (default 200)
  cap_recheck.py proves all intervals of existing certificate files again, in parallel"""
import sys, os, time, json, math
from fractions import Fraction as Fr
from cap_cand import *
from cap_verify import *
HERE = os.path.dirname(os.path.abspath(__file__))
def ceil1(x): return math.ceil(x*10)/10                 # bounds are printed rounded up
def one_finite(q, lo, hi, guess=None, tab=None, r=1e-12, K=16, NC=40, frac=1e-26):
    """one interval of amplitudes: (certificate record, text) or (None, reason)"""
    q = Fr(q); qq = (q.numerator, q.denominator); set_degrees(NC, K-1, 20, 8); ac, ah = (lo+hi)/2, (hi-lo)/2; A = float(ac); assert Fr(A) == ac and Fr(float(ah)) == ah; s0 = .125 if A < 4 else (1/16 if A < 12 else (1/32 if A < 24 else 1/64)); t = time.time()
    cd, X, err = candidate(A, float(ah), qq, guess or guess_from(np.array(tab)), r, s0=s0, NC=NC, K=K, frac=frac, prec=SB); tc = time.time()-t
    if not err < 1e-25: return None, "candidate residual %.1e" % err
    ok, info = verify(A, float(ah), qq, cd, r)
    if not ok: return None, str(info)
    val = [float(cd['A'][i][0][0, 0]) for i in (9, 6, 8)]; global LAST; LAST = (ac, ah, [np.array([float(z) for z in cd['A'][i][0][0]]) for i in (9, 6, 8)])
    return dict(q=str(q), a=[str(lo), str(hi)], X=val, r=r, SB=SB, s0=s0, **info), "q=%s a in [%.6f, %.6f]  Y_c=%.8f f_c=%.6e u_c=%.7f  |F-r xi|/r<=%.1e  K<=%.1f  defect %.0e error %.0e steps %d  %.0f+%.0fs" % (q, lo, hi, *val, info['dev'], ceil1(info['K']), info['defect'], info['rel'], info['steps'], tc, time.time()-t-tc)
def one_large(q, lo, hi, xM=29., x1=None, r=3e-8, x1f=.96):
    """one interval of delta=1/a"""
    q = Fr(q); qq = (q.numerator, q.denominator); K = 20 if lo == 0 else 16; set_degrees(40, K-1, 20, 8); dc, dh = float((lo+hi)/2), float((hi-lo)/2); assert Fr(dc) == (lo+hi)/2 and Fr(dh) == (hi-lo)/2; t = time.time()
    if x1 is None: x1 = int(min(x1f/float(hi), xM+28)*64)/64
    cd, X, err = candidate_la(dc, dh, qq, lambda d: guess_la(float(q), d, xM), r, xM, x1, n0=max(6, int((x1-xM)/1.2)), K=K, prec=SB); tc = time.time()-t; ok, info = verify_la(dc, dh, qq, cd, r)
    if not ok: return None, str(info)
    val = [float(cd['par'][i][0][0, 0]) for i in range(3)]
    return dict(q=str(q), delta=["%d/4096" % (lo*4096), "%d/4096" % (hi*4096)], X=val, r=r, SB=SB, xM=xM, x1=x1, **info), "q=%s delta=1/a in [%d,%d]/4096 (a>=%.3f)  b0=%.8f U=%.8f ln c0=%.4f  |F-r xi|/r<=%.1e  K<=%.1f (core %.3f)  contraction %.0e deviation %.0e steps %d  %.0f+%.0fs" % (q, lo*4096, hi*4096, 1/hi, *val, info['dev'], ceil1(info['K']), info['Kcore']+5e-4, info['ew'], info['pert'], info['steps'], tc, time.time()-t-tc)
def finite(o):
    q = Fr(o['q']); w = Fr(round(Fr(o.get('w', '.4'))*2**20), 2**20); wmax = Fr(o.get('wmax', '1000')); kw = dict(r=float(o.get('r', 1e-12)), K=int(o.get('K', 16)), NC=int(o.get('NC', 40)), frac=float(o.get('frac', 1e-26)))
    lo, hi = [Fr(int(Fr(o[k])*2**16+j), 2**16) for j, k in enumerate(('lo', 'hi'))]; tab = np.loadtxt(o.get('tab', os.path.join(HERE, 'cap_start_q%g.txt' % float(q)))); x = lo; rec = []; t0 = time.time(); last = None
    while x < hi:
        z = None
        while z is None:
            w1 = min(w, hi-x)
            try: z, msg = one_finite(q, x, x+w1, guess_from(tab) if last is None else (lambda z: extrap(last, z)), **kw)
            except Exception as ex: msg = repr(ex)[:150]
            if z is None:
                print("  failed on [%s,%s]: %s" % (float(x), float(x+w1), msg), flush=True); last = None; w = Fr(round(w1*2**20*Fr(3, 5)), 2**20)
                if w < Fr(1, 2**14): sys.exit("width underflow")
        last = LAST; rec.append(z); json.dump(rec, open(o['out']+'.json', 'w'), indent=0); print("PROVED %s (total %.0fs)" % (msg, time.time()-t0), flush=True)
        x += w1; w = min(wmax, Fr(int(w1*Fr(min(1.3, (0.05/max(z['dev'], 1e-9))**(1/14)))*2**20), 2**20))
    print("DONE q=%s [%s, %s] %d intervals, largest |F-r xi|/r = %.2e, K <= %.1f" % (q, float(lo), float(hi), len(rec), max(z['dev'] for z in rec), ceil1(max(z['K'] for z in rec))))
def large(o):
    q = Fr(o['q']); n = [int(z) for z in o['cells'].split(',')]; rec = []; t0 = time.time(); allok = True
    for a, b in zip(n[:-1], n[1:]):
        z, msg = one_large(q, Fr(a, 4096), Fr(b, 4096), xM=float(o.get('xM', 29)), r=float(o.get('r', 1e-7)), x1f=float(o.get('x1', .96))); allok &= z is not None
        if z is None: print("  failed on delta in [%d,%d]/4096: %s" % (a, b, msg), flush=True); continue
        rec.append(z); json.dump(rec, open(o['out']+'.json', 'w'), indent=0); print("PROVED %s (total %.0fs)" % (msg, time.time()-t0), flush=True)
    print("DONE q=%s delta in [%d,%d]/4096: %s" % (q, n[0], n[-1], "all proved" if allok else "NOT all proved"))
if __name__ == "__main__": o = dict(z.split('=', 1) for z in sys.argv[2:]); (finite if sys.argv[1] == 'finite' else large)(o)
