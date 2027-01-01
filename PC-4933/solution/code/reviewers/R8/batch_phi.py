"""R8: phi_lattice.test on random codes; SEED SECONDS; one line per finished code ('PASS ...'); a failed assertion is printed as 'FAIL ...'; a case is abandoned after 25 s ('SLOW ...')."""
import sys, time, signal, re
A = sys.argv[1:]; sys.argv = sys.argv[:1]
from run_helpers import *
class Slow(Exception): pass
def h(*a): raise Slow()
signal.signal(signal.SIGALRM, h); seed, sec = int(A[0]), float(A[1]); rnd = random.Random(seed); t0 = time.time(); tot = 0
while time.time() - t0 < sec:
    n, gs, hs = random_code(rnd, 12); tors = any(quotient_map(g, h_)[1] != (1, 1) for g in gs for h_ in hs); signal.alarm(25)
    try:
        r = test(n, gs, hs, random.Random(tot), Ns=(1, 2), verbose=False); signal.alarm(0)
        print('PASS', n, len(gs)*len(hs), 'torsion' if tors else 'free', re.search(r'\((\d+) nonzero', r).group(1), r.count('form nondegenerate: True'), r.count('skipped'), (gs, hs), flush=True)
    except AssertionError as e: signal.alarm(0); print('FAIL', n, gs, hs, e, flush=True)
    except Slow: print('SLOW', n, gs, hs, flush=True)
    tot += 1
