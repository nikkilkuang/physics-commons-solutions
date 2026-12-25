"""Parallel driver: evaluates every word at given spin, order, eps, gauge e (and radial gauge g20); stores exact rationals.
usage: python3 driver.py spin eps e [nworkers] [order] [g20]
"""
import sys, json, os, time, sympy as sp, mpmath as mp
from concurrent.futures import ProcessPoolExecutor, as_completed
import loops, vertices, bgcache
from integrals import Red
from flint import fmpq
AV = [(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(2,2)]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
def job(a):
    spin, nk, wt, V, D, tag = a
    t = time.time(); red = Red(loops.fq(D))
    x, y, n = loops.run_word(spin, nk, V, sp.Rational(D), red, tag)
    w = fmpq(*wt); return nk, str(w*x), str(w*y), n, time.time()-t
def main(spin, eps, e, nw=6, order=(3,2), g20=0):
    eps = sp.Rational(eps); D = 3-2*eps
    tag = ('_d%d_%s_%s_%s' % (spin, eps, e, g20)).replace('/','o').replace('-','m')
    par = vertices.params(D, sp.Rational(e), bgcache.load(), g20)
    ws = loops.words(order, AV); need = sorted({v for w in ws for v in w})
    V = {nm: vertices.vertex(spin, nm, par, tag) for nm in need}
    jobs = [(spin, nk, (int(wt.p), int(wt.q)), V, str(D), tag) for w in ws if not any(V[v] == '0' for v in w) for nk, wt in loops.necklaces(w)]
    cost = lambda nk: -(len(nk)*10 + sum(v == (1,1) for v in nk)*8 + sum(v[0] > 0 for v in nk)*6)
    jobs.sort(key=lambda j: cost(j[1]))
    res = {}; t0 = time.time()
    with ProcessPoolExecutor(nw) as ex:
        for f in as_completed([ex.submit(job, j) for j in jobs]):
            nk, x, y, n, dt = f.result(); res[nk] = (x, y)
            print(nk, n, '%.1fs' % dt, flush=True)
    P = lambda s: fmpq(*[int(q) for q in s.split('/')])
    num = loops.numeric({k: (P(v[0]), P(v[1])) for k, v in res.items()}, eps)
    os.makedirs(OUT, exist_ok=True)
    fn = 'F%d%d_s%d_eps%s_e%s_g%s.json' % (order[0], order[1], spin, str(eps).replace('/','o'), str(e).replace('/','o'), g20)
    json.dump({'spin': spin, 'order': order, 'eps': str(eps), 'e': str(e), 'g20': str(g20), 'F': mp.nstr(num, 40),
               'words': {str(k): v for k, v in res.items()}}, open(os.path.join(OUT, fn), 'w'), indent=1)
    print('RESULT spin', spin, 'eps', eps, 'e', e, 'g20', g20, 'F =', mp.nstr(num, 30), '(%.0fs)' % (time.time()-t0), flush=True)
    return num
if __name__ == '__main__':
    a = sys.argv
    main(int(a[1]), a[2], a[3], int(a[4]) if len(a) > 4 else 6, tuple(int(c) for c in a[5]) if len(a) > 5 else (3,2), int(a[6]) if len(a) > 6 else 0)
