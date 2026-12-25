"""Magnetic tide, temporal gauge, spins 0,1,2: order m^n B^2 part of F.   usage: python3 mag_driver.py spin eps aa,bb,kk [nworkers] [order]"""
import sys, json, os, time, sympy as sp, mpmath as mp
from concurrent.futures import ProcessPoolExecutor, as_completed
import loops, mag_vertices as mv
from integrals import Red
from flint import fmpq
from driver import AV, OUT
def job(a):
    spin, nk, wt, V, D, tag = a; t = time.time(); red = Red(loops.fq(D))
    x, y, n = loops.run_word(spin, nk, V, sp.Rational(D), red, tag, tide='B'); w = fmpq(*wt)
    return nk, str(w*x), str(w*y), n, time.time()-t
def vjob(a): spin, nm, par, tag = a; return nm, mv.vertex(spin, nm, par, tag)
def main(spin, eps, g, nw=6, order=(3,2), verbose=True):
    eps = sp.Rational(eps); D = 3-2*eps; g = tuple(sp.Rational(x) for x in g.split(','))
    tag = ('_B%s_%s' % (eps, '_'.join(map(str, g)))).replace('/','o').replace('-','m')
    par = mv.params(D, g); ws = loops.words(order, AV); need = sorted({v for w in ws for v in w}, reverse=True); res = {}; t0 = time.time()
    with ProcessPoolExecutor(nw) as ex:
        V = dict(ex.map(vjob, [(spin, nm, par, tag) for nm in need]))
        jobs = [(spin, nk, (int(wt.p), int(wt.q)), V, str(D), tag) for w in ws if not any(V[v] == '0' for v in w) for nk, wt in loops.necklaces(w)]
        jobs.sort(key=lambda j: -(len(j[1])*10+sum(v == (1,1) for v in j[1])*8+sum(v[0] > 0 for v in j[1])*6))
        for f in as_completed([ex.submit(job, j) for j in jobs]):
            nk, x, y, n, dt = f.result(); res[nk] = (x, y)
            if verbose: print(nk, n, '%.1fs' % dt, flush=True)
    P = lambda s: fmpq(*[int(q) for q in s.split('/')])
    num = loops.numeric({k: (P(v[0]), P(v[1])) for k, v in res.items()}, eps); os.makedirs(OUT, exist_ok=True)
    fn = 'magF%d%d_s%d_eps%s_g%s.json' % (order[0], order[1], spin, str(eps).replace('/','o'), '_'.join(map(str, g)).replace('/','o'))
    json.dump({'tide': 'magnetic', 'spin': spin, 'order': order, 'eps': str(eps), 'gauge aa,bb,kk': list(map(str, g)), 'F': mp.nstr(num, 40), 'words': {str(k): v for k, v in res.items()}}, open(os.path.join(OUT, fn), 'w'), indent=1)
    print('RESULT magnetic spin', spin, 'order', order, 'eps', eps, 'gauge', g, 'F =', mp.nstr(num, 30), '(%.0fs)' % (time.time()-t0), flush=True)
    return num
if __name__ == '__main__':
    a = sys.argv; main(int(a[1]), a[2], a[3], int(a[4]) if len(a) > 4 else 6, tuple(int(c) for c in a[5]) if len(a) > 5 else (3,2))
