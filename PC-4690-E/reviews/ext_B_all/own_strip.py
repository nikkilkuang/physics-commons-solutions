"""Referee: own certificate for a whole strip with own mesh.  usage: own_strip.py MODE c0 c1 a0 [maxcells]"""
import sys, time, numpy as np
from flint import arb
import own, own_cert as oc
def check_chain(chain, mode, sg, a0, start):
    """the accepted cells follow each other without a gap, with the same nodes on the common edges, and begin at pi/2 (added after review5_second_program.md, finding 6)"""
    same = lambda u, v: all(x[0] == y[0] and x[1] == y[1] and np.array_equal(x[2], y[2]) for x, y in zip(u, v))
    oc.need(start is not None or (chain[0][0] is True and chain[0][1] == np.pi / 2), 'the first cell begins at pi/2')
    oc.need(all(not q[0] for q in chain[1:]) and all(bool(p[2] == q[1] and same(p[4], q[3])) for p, q in zip(chain, chain[1:])), 'no gap between the cells')
    oc.need(all(bool(sg * (q[2] - q[1]) > 0) for q in chain) and (mode == 'omega' or bool(chain[-1][2] == a0)), 'direction and end')
def run(mode, c0, c1, a0, maxcells=None, verbose=True, start=None):
    t0 = time.time(); cs = [c0 + (c1 - c0) * i / 3 for i in range(4)]
    def hopf(c):
        z = np.zeros(17, complex); z[7] = z[9] = 1; z[10] = (1 - c) * (2 - 1j) / 5; z[6] = np.conj(z[10]); return (1., 0., z)
    now = [hopf(c) for c in cs]; par, pa = np.pi / 2, arb.pi() / 2; sg = -1 if mode == 'omega' else 1; step = .003 if mode == 'omega' else .035
    chain = []; first = True; prev = None; n = 10; cnt = 0; fails = 0; worstZ = 0; maxE = 0
    al = lambda x, p: p / x[0] if mode == 'omega' else p
    if start is not None:
        for i in range(1, 121):
            p = np.pi / 2 + (start - np.pi / 2) * i / 120; nn = len(now[0][2]) // 2
            if max(np.abs(x[2][-3:]).max() for x in now) * nn > 1e-10: nn += 4
            now = [own.newton(*x, mode, p, c, n=nn)[:3] for x, c in zip(now, cs)]
        par, pa, first, n = start, arb(start), False, len(now[0][2]) // 2
    while True:
        new = par + sg * step; last = False
        if mode == 'alpha' and new >= a0 - 1e-9: new, last = a0, True
        rows = [now]
        for i in range(1, 4):
            p = par + (new - par) * i / 3
            old = rows[-2] if i > 1 else None
            guess = [(x[0], x[1], own.pad(x[2], n).copy()) if old is None else tuple(2 * (own.pad(u, n) if np.ndim(u) else u) - (own.pad(v, n) if np.ndim(v) else v) for u, v in zip(x, y)) for x, y in zip(rows[-1], old or rows[-1])]
            r = [own.newton(*g, mode, p, c, n=n) for g, c in zip(guess, cs)]
            assert max(q[3] for q in r) < 1e-9, 'Newton'
            rows.append([(float(q[0]), float(q[1]), q[2]) for q in r])
        m = max(int(np.abs(np.where(np.abs(own.ks(n)) * np.abs(x[2]) > 2e-9)[0] - n).max()) for x in rows[-1])
        if m > n - 1: n = m + 4; continue
        # cutoff N from the size of the far columns
        x = max(rows[-1], key=lambda x: 1 / x[0]); k = own.ks(n); O, V, ss = np.abs(x[2])[k % 2 != 0].sum(), np.abs(x[2])[k % 2 == 0].sum(), abs(x[1]); cm = (c0 + c1) / 2
        G = (1 + 2 * (1 - cm) * (O + ss * V) + 3 * cm * ss * (O * O + 2 * O * V + ss * V * V)) / x[0]
        N = int(max(1.1 * max(n, len(now[0][2]) // 2), G / .6 - n / 2, 12))
        try:
            C = oc.Cert(mode, pa, arb(new), c0, c1, rows, N, first)
            good = True
        except ArithmeticError as e: good, why = False, str(e)
        if not good:
            fails += 1; step *= .6
            if verbose: print('   failed:', why, flush=True)
            assert step > 1e-6; continue
        chain.append((first, par, new, rows[0], rows[-1]))
        cnt += 1; worstZ = max(worstZ, float(C.Z)); maxE = max(maxE, float(C.E))
        if verbose and (cnt % 10 == 1 or last): print('cell %d: %.5f -> %.5f alpha %.4f n %d N %d Y %.1e E %.1e Z0 %.3f Z %.3f M %.1f rho/d %.3f  %.0f s' % (cnt, par, new, al(rows[-1][0], new), n, N, float(C.Y), float(C.E), float(C.Z0), float(C.Z), float(C.M), float(C.rho / abs(C.d)), time.time() - t0), flush=True)
        now, par, pa, first = rows[-1], new, arb(new), False; n = max(8, int(1.05 * m) + 2)
        if mode == 'omega' and min(al(x, new) for x in now) > a0 + 1e-4: last = True
        if last:
            w = C.end(a0); check_chain(chain, mode, sg, a0, start)
            print('OWN CERTIFICATE' + (' (part)' if start is not None else '') + ' %s [%r, %r]: VERIFIED, %d cells, %d failed tries, max Z %.3f, max E %.1e, margin of (3.12) >= %.4f, %.0f s' % (mode, c0, c1, cnt, fails, worstZ, maxE, w, time.time() - t0), flush=True); return True
        if maxcells and cnt >= maxcells: print('OWN CERTIFICATE (part) %s [%r, %r]: %d cells ok up to %.5f (alpha %.4f), %d failed tries, max Z %.3f, %.0f s' % (mode, c0, c1, cnt, par, al(now[0], par), fails, worstZ, time.time() - t0), flush=True); return True
        step *= min(1.5, max(.5, min(.78 / max(float(C.Z0), .2), (.04 / max(float(C.Z - C.Z0), 1e-9))**.25)))
if __name__ == '__main__':
    a = sys.argv; run(a[1], float(a[2]), float(a[3]), float(a[4]), int(a[5]) if len(a) > 5 and a[5] != '-' else None, start=float(a[6]) if len(a) > 6 else None)
