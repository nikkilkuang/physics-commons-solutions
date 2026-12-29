"""Separate check for Lemma 8.2: the affine map T: xi -> (b0, U, c0) is invertible for every |p| <= 1.
For every large-amplitude interval of the certificates the candidate is built again; its xi-derivatives are polynomials in p with integer
coefficients (common factor 2^-SB), so det T(p) is computed exactly.  Then det T is bounded away from zero with balls on 256 pieces of [-1,1].
usage: python3 cap_det.py [n=14]      (n processes; 52 intervals, about 30 s each)"""
import sys, os, json
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"
from fractions import Fraction as Fr
from multiprocessing import Pool
from flint import fmpz_poly, arb
import cap_run as cr
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
def job(z):
    q = Fr(z['q']); lo, hi = Fr(z['delta'][0]), Fr(z['delta'][1]); xM, x1, r = z['xM'], z['x1'], z['r']; K = 20 if lo == 0 else 16; cr.set_degrees(40, K-1, 20, 8)
    cd = cr.candidate_la(float((lo+hi)/2), float((hi-lo)/2), (q.numerator, q.denominator), lambda d: cr.guess_la(float(q), d, xM), r, xM, x1, n0=max(6, int((x1-xM)/1.2)), K=K, prec=cr.SB)[0]
    M = [[x if x is not None else fmpz_poly([0]) for x in cr.cand(c).c[1:4]] for c in (cd['par'][0], cd['par'][1], cd['c0'])]
    det = sum((M[0][i]*(M[1][(i+1) % 3]*M[2][(i+2) % 3]-M[1][(i+2) % 3]*M[2][(i+1) % 3]) for i in range(3)), fmpz_poly([0])); c = [arb(x) for x in det.coeffs()]; n = 256; low = None; sg = set()
    for k in range(n):
        b = arb((2*k+1)/n-1, 1/n); v = arb(0)
        for x in reversed(c): v = v*b+x
        m = abs(v).lower(); low = m if low is None else low.min(m); sg.add(1 if v > 0 else -1 if v < 0 else 0)
    return z['q'], z['delta'], len(sg) == 1 and 0 not in sg, float(low/abs(c[0])) if c[0] != 0 else 0.
if __name__ == "__main__":
    o = dict(z.split('=', 1) for z in sys.argv[1:]); L = sum((json.load(open(os.path.join(DATA, 'cap_q%s_large.json' % f))) for f in ('1.5', '1.6', '2', '2.4')), []); bad = 0; worst = 1.
    with Pool(int(o.get('n', 14)), maxtasksperchild=4) as P:
        for q, d, ok, m in P.imap(job, L):
            bad += not ok; worst = min(worst, m); print("q=%-5s 1/a in [%s, %s]:  det T %s 0,  min|det T|/|det T(p=0)| >= %.3f" % (q, d[0], d[1], "never" if ok else "MAY BE", m), flush=True)
    print("DONE: %d intervals, %d without proof, smallest ratio %.3f" % (len(L), bad, worst))
