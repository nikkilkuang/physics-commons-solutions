"""Near-zone part of Tr log D_xi (xi=1) on Schwarzschild-de Sitter at order (GM)^3 h^2 in dimensional regularisation: word code of ../../loops.py with the vertices of sds_vertices.py.
usage: python3 sds_loops.py [eps] [workers]      (default 1/1000000, 6; needs FORM; runs +eps and -eps for spins 0, 1, 2; writes ../../../data/sds_loops.json)"""
import sys, os, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..', '..')]
import sympy as sp, mpmath as mp
from concurrent.futures import ProcessPoolExecutor, as_completed
from flint import fmpq
import loops, sds_background, sds_vertices
from integrals import Red
AV = [(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(2,2)]; OUT = os.path.join(HERE, '..', '..', '..', 'data', 'sds_loops.json')
def vj(a): s, nk, D, tag = a; return nk, sds_vertices.vertex(s, nk, sds_background.make(D), tag)
def job(a):
    s, w, wt, V, D, tag = a; x, y, n = loops.run_word(s, w, V, sp.Rational(D), Red(loops.fq(D)), tag); wt = fmpq(*wt); return w, str(wt*x), str(wt*y)
def total(spin, eps, order=(3, 2), nw=6):
    eps = sp.Rational(eps); D = 3-2*eps; tag = ('_sds%d_%s' % (spin, eps)).replace('/', 'o').replace('-', 'm'); ws = loops.words(order, AV); t0 = time.time()
    with ProcessPoolExecutor(nw) as ex:
        V = dict(ex.map(vj, [(spin, nk, str(D), tag) for nk in sorted({v for w in ws for v in w})]))
        jobs = [(spin, w, (int(wt.p), int(wt.q)), V, str(D), tag) for ms in ws if not any(V[v] == '0' for v in ms) for w, wt in loops.necklaces(ms)]
        jobs.sort(key=lambda j: -(len(j[1])*10+sum(v[0] > 0 for v in j[1])*6+sum(v[1] > 0 for v in j[1])*4)); res = {}
        for f in as_completed([ex.submit(job, j) for j in jobs]): w, x, y = f.result(); res[w] = (x, y)
    P = lambda s: fmpq(*[int(q) for q in s.split('/')]); F = loops.numeric({k: (P(v[0]), P(v[1])) for k, v in res.items()}, eps)
    print('spin', spin, ' eps', eps, ' order', order, ' F =', mp.nstr(F, 30), ' (%.0fs)' % (time.time()-t0), flush=True); return mp.nstr(F, 40)
if __name__ == '__main__':
    eps = sp.Rational(sys.argv[1] if len(sys.argv) > 1 else '1/1000000'); nw = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    old = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for s in (0, 1, 2):
        for e in (eps, -eps): old.setdefault(str(s), {})[str(e)] = total(s, e, nw=nw)
    json.dump(old, open(OUT, 'w'), indent=1)
