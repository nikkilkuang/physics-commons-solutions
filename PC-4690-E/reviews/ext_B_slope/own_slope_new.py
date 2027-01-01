"""Second certificate for Proposition S.1 of ../../solution/slope_bound.md (P'(alpha) > 4 for 0 <= c <= 4/5 and pi/2 < alpha <= a_1(c)) with the independent program of a referee.

The programs own.py, own_cert.py, own_strip.py of ../ext_B_all are used unchanged.  This driver was written by the author of the text.  Nothing is taken from certify_family.py or certify_slope.py.

c <= 0.06:          a_1 = a_0, and omega tau' > tau up to a_* >= a_0 is part of the result of ../ext_B_all/all_strips.jsonl (see part (a) of Section S2).
A, 0.06 <= c <= 0.32: own_strip.run continues the strips of ../ext_B_all from the Hopf point up to a_* >= a_1(c) (there: a_0(c)).  It verifies omega tau' > tau on the whole way.
                    So L' > 0, L > 4 and P' = L + alpha L' > 4 for pi/2 < alpha <= a_*, as in part (a).
B, 0.32 <= c <= 0.8: blocks [c0, c1] x [alpha_0, alpha_m], divided into cells [alpha_i, alpha_(i+1)].  For every cell own_cert.Cert (path parameter alpha) verifies (3.9), tau > 0, s > 0 (in a cell that
                    begins at pi/2: the Hopf point and s increasing) and supplies the radius E and the bound rho of (3.10).  Added here: omega < pi and the comparison (S2).
                    By Lemma S.2 the zeros are the slow orbits, so P' = -2 pi tau'/tau^2 > 4 on the cell; the cells of different blocks need not be connected.
The steps, the numbers of modes, the degrees of the Taylor polynomials and the division of the blocks are proposals without influence on the validity of these checks.
The folder first_start/ contains the first version of this driver and its output.  Its part A is the same, and the strips that it finished are used here.  Its part B was stopped: the start values of
sub-blocks were not exactly normalised (own_cert.Cert refused them), and its choice of the steps was inefficient.

usage: own_slope.py all OUT.jsonl PROCESSES        everything; continues an interrupted run, if the lines of OUT.jsonl were written by exactly these programs; the last line is the result
       own_slope.py check OUT.jsonl                only the test that the lines cover the region
       own_slope.py block C0 C1 ALPHA0 ALPHA1      one block with a line for every cell (ALPHA0 = 0: pi/2)"""
import sys, os, json, time, io, hashlib, contextlib
from concurrent.futures import ProcessPoolExecutor, wait, FIRST_COMPLETED
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.join(HERE, '..', 'ext_B_all'); sys.path.insert(0, BASE)
from flint import arb
import own, own_cert as oc
from own_cert import need
PM, HALF, PI = arb(0, 1), arb(1) / 2, arb.pi()
STRIPS = os.path.join(HERE, '..', '..', 'solution', 'data_extension', 'strips.json')
TABLE_A = [(0.06, 0.2, 3.75), (0.2, 0.28, 3.85), (0.28, 0.32, 4.0)]                                                        # (S1)
TABLE_B = [(0.32, 0.36, 4.3, 10), (0.36, 0.5, 4.7, 20), (0.5, 0.6, 4.85, 10), (0.6, 0.7, 5.1, 10), (0.7, 0.75, 5.35, 5), (0.75, 0.8, 5.7, 5)]  # (S1), number of blocks at the beginning

def version(driver=os.path.abspath(__file__)):
    return hashlib.sha256(b''.join(open(p, 'rb').read() for p in [os.path.join(BASE, f) for f in ('own.py', 'own_cert.py', 'own_strip.py')] + [driver])).hexdigest()
def right_version(r):
    """lines of this program; for part A, which only calls own_strip.run, also those of the first version of this driver"""
    return r['version'] == version() or (r['kind'] == 'A' and r['version'] == version(os.path.join(HERE, 'first_start', 'own_slope.py')))

# ---------------------------------------------------------------- the two conditions that are added to those of own_cert.py
def pieces(k): return [-HALF + arb(2 * i + 1) / (2 * k) + PM / (2 * k) for i in range(k)]
def value(a, T, R):
    """the values of the real polynomial a (class F with one mode) on the box T x R, with its remainder"""
    t = PM * a.r
    for (p, q), w in a.c.items():
        co = w.coeffs()
        if co: t += co[0].real * T**p * R**q
    return t
def slope(C):
    """omega < pi and P' - 4 on 12 x 4 boxes that cover the cell.  Returns whether the balls are all positive (this is the test), and for information the smallest lower bound and the value in the middle"""
    need(C.mode == 'alpha' and bool(C.d > 0), 'path parameter'); low, ok = [], True
    for T in pieces(12):
        for R in pieces(4):
            t = value(C.tau, T, R) + PM * C.E / 16; v = value(C.vt, T, R) + PM * C.rho / 16; a = C.par[0, 0] + T * C.par[1, 0]
            need(bool(t > 0), 'tau > 0'); need(bool(a * t < PI), 'omega < pi')
            x = -2 * PI * v / (C.d * t**2) - 4                                                                                  # (S2)
            ok = ok and bool(x > 0); low.append(float(x.lower()))
    return ok, min(low), float((-2 * PI * value(C.vt, arb(0), arb(0)) / (C.d * value(C.tau, arb(0), arb(0))**2)).mid()) - 4

# ---------------------------------------------------------------- proposals in floating point
def hopf(c):
    z = np.zeros(17, complex); z[7] = z[9] = 1; z[10] = (1 - c) * (2 - 1j) / 5; z[6] = np.conj(z[10]); return (1., 0., z)
def real(x): return float(x[0]), float(x[1]), x[2]
def follow(c, a):
    """solution at alpha = a by continuation from the Hopf point"""
    x = hopf(c); K = max(1, int((a - np.pi / 2) / .04) + 1)
    for i in range(1, K + 1):
        nn = len(x[2]) // 2
        if np.abs(x[2][-3:]).max() * nn > 1e-10: nn += 4
        x = own.newton(*x, 'alpha', np.pi / 2 + (a - np.pi / 2) * i / K, c, n=nn)[:3]
    return real(x)
def tolerance(a): return 2e-9 if a < 3.5 else 1e-9 if a < 4 else 4e-10 if a < 4.5 else 1.5e-10 if a < 5 else 8e-11 if a < 5.4 else 5e-11
def modes(x, tol):
    n = len(x[2]) // 2; k = np.where(np.abs(own.ks(n)) * np.abs(x[2]) > tol)[0]; return int(np.abs(k - n).max())
def parts(now, cs, par, N):
    """estimates of the contributions of the two directions to Z_0, for every column: |A D_alpha|, |A D_c|"""
    w = [own.newton(*x, 'alpha', par, c)[:3] for x, c in zip(now[1:3], cs[1:3])]; e = 1e-4; y = own.newton(*w[0], 'alpha', par + e, cs[1])[:3]
    D = lambda x, a, c: own.D(x[0], x[1], x[2], a * x[0], c, a, N, N)
    M, _, _, _, j = D(w[0], par, cs[1]); A = np.linalg.inv(M); wt = np.concatenate([[16, 8], np.abs(j)]).astype(float); f = lambda B: (wt[:, None] * np.abs(A @ B)).sum(0) / wt
    return f((D(y, par + e, cs[1])[0] - M) / e), f((D(w[1], par, cs[2])[0] - M) / (cs[2] - cs[1]))
def longest(cT, cR, w, goal, b):
    """longest step h for which the estimate p + b p^2 of Z_0, p = (cT h + cR w)/2, is below goal in every column, for blocks of width w"""
    r = 2 * goal / (1 + np.sqrt(1 + 4 * b * goal)) - cR * w / 2
    return 1e-9 if r.min() <= 0 else min(.12, float((2 * r / np.maximum(cT, 1e-9)).min()))

def estimate(parts_, h, w): return float((parts_[0] * h / 2 + parts_[1] * w / 2).max()) if parts_ else .3

# ---------------------------------------------------------------- part B
def interpolate(xs, cs, c):
    """proposal for the solution at c from those at the four numbers cs"""
    n = max(len(x[2]) // 2 for x in xs); w = [float(np.prod([(c - v) / (u - v) for v in cs if v != u])) for u in cs]
    z = sum(a * own.pad(x[2], n) for a, x in zip(w, xs)); z = (z + z[::-1].conj()) / 2; z[n] = 0; z[n - 1] = z[n + 1] = 1       # exactly symmetric and normalised
    return sum(a * x[0] for a, x in zip(w, xs)), sum(a * x[1] for a, x in zip(w, xs)), z
def block(c0, c1, a0, a1, seed=None, log=None, limit=600.):
    """cells from a0 (0: the Hopf point) upwards.  Returns the values of alpha between the accepted cells, the blocks that have to follow, start values for these, and information"""
    t0 = time.time(); cs = [c0 + (c1 - c0) * i / 3 for i in range(4)]; first = a0 == 0
    if first: now, par, pa, step, b = [hopf(c) for c in cs], np.pi / 2, PI / 2, .03, 0.
    elif seed: now, par, pa, step, b = [real(own.newton(*interpolate(seed['x'], seed['c'], c), 'alpha', a0, c)) for c in cs], a0, arb(a0), seed['step'], seed['b']
    else: now, par, pa, step, b = [follow(c, a0) for c in cs], a0, arb(a0), .05, .3
    al, deg, extra, fails, n, parts_, h, goal = [par], 6, 0, 0, 10, None, None, .8
    info = dict(low=9., Z=0., E=0., M=0., N=0, n=0, tries=0); k = 1
    while par < a1:
        if time.time() - t0 > limit and len(al) > 1: break                                                         # continued by another job, with the same width
        m = max(modes(x, tolerance(par)) for x in now); N = int(.8 * (m + 3)) + 4
        if not first:
            if parts_ is None: parts_ = parts(now, cs, par, N)
            h = [longest(*parts_, (c1 - c0) / i, goal, b) for i in (1, 2, 3)]; k = 1 + int(np.argmax([h[0] * 1.12, h[1] / 2, h[2] / 3]))      # the cost of an area is 1/(width * step)
            if k > 1: break
            step = min(step, h[0])
        if fails > 8 and c1 - c0 > 1e-5: k = 2; break
        new = par + step
        if new >= a1 - 1e-9: new = a1
        elif new > a1 - .5 * step: new = (par + a1) / 2
        why = None
        try:
            while True:                                   # the centre at the 4 x 4 nodes; the number of modes is increased if the last ones are not small
                nn = max(n, m + 3 + extra); rows = [now]
                for i in range(1, 4):
                    p = par + (new - par) * i / 3; old = rows[-2] if i > 1 else None
                    guess = [(x[0], x[1], own.pad(x[2], nn).copy()) if old is None else tuple(2 * (own.pad(u, nn) if np.ndim(u) else u) - (own.pad(v, nn) if np.ndim(v) else v) for u, v in zip(x, y)) for x, y in zip(rows[-1], old or rows[-1])]
                    r = [own.newton(*g, 'alpha', p, c, n=nn) for g, c in zip(guess, cs)]; need(bool(max(q[3] for q in r) < 1e-9), 'Newton'); rows.append([real(q) for q in r])
                m2 = max(modes(x, tolerance(new)) for x in rows[-1])
                if m2 <= nn - 1: break
                n = m2 + 3
            N = max(N, int(.8 * nn) + 4)
            C = oc.Cert('alpha', pa, arb(new), c0, c1, rows, N, first, degH=deg, degD=2); ok, low, mid = slope(C)
            need(ok, '(S2) %.4f' % low)
        except ArithmeticError as e: why = str(e)
        if why is not None:                               # the cell is not accepted
            fails += 1; info['tries'] += 1
            if log: log('   not accepted: [%.5f, %.5f] deg %d: %s' % (par, new, deg, why))
            if why.startswith('Z0'):                       # the quadratic term is larger than expected
                q = estimate(parts_, new - par, c1 - c0); b = max(1.3 * b + .05, min(3 * b + .5, (float(why.split()[1]) - q) / q**2)); step *= .9
            elif h and step < .55 * h[0] and c1 - c0 > 1e-4: k = 2; break                                            # the width in c is responsible
            else: step *= .75; extra = min(8, extra + 2 * (fails > 1))
            need(step > 1e-7, 'no progress'); continue
        pred = estimate(parts_, new - par, c1 - c0); ratio = (mid - low) / mid
        goal = .86 if ratio < .3 else .8
        if parts_: b = .4 * b + .6 * max(0., float(C.Z0) - pred) / pred**2
        if log: log('[%.5f, %.5f] n %d N %d E %.1e Z0 %.3f (%.3f) Z %.3f M %.0f: P\' - 4 >= %.5f (%.5f)  %.0f s' % (par, new, nn, N, float(C.E), float(C.Z0), pred, float(C.Z), float(C.M), low, mid, time.time() - t0))
        for q, v in (('Z', C.Z), ('E', C.E), ('M', C.M)): info[q] = max(info[q], float(v))
        info['low'] = min(info['low'], low); info['N'] = max(info['N'], N); info['n'] = max(info['n'], nn)
        now, par, pa, first, parts_, n = rows[-1], new, arb(new), False, None, 10; al.append(new)
        step = (al[-1] - al[-2]) * (min(1.5, max(.7, min((.5 / max(ratio, .01))**.25, (.05 / max(float(C.Z - C.Z0), 1e-9))**.25))) if fails == 0 else 1.1); fails = 0
    if par >= a1: return al, [], None, info
    e = [c0] + [c0 + (c1 - c0) * i / k for i in range(1, k)] + [c1]
    return al, [(x, y, par) for x, y in zip(e, e[1:])], dict(x=now, c=cs, step=step * (1 if k == 1 else 1.5), b=b), info

# ---------------------------------------------------------------- jobs, lines of the output, coverage
def strips_A():
    S = json.load(open(STRIPS)); S = S['strips'] if isinstance(S, dict) else S; J = []
    for s in S:
        c0, c1 = s['c']; a = [x for u, v, x in TABLE_A if c0 < v and u < c1]
        if a: J.append(('A', c0, c1, max(a)))
    return J
def blocks_B(): return [('B', u + (v - u) * i / k, u + (v - u) * (i + 1) / k if i < k - 1 else v, 0) for u, v, a1, k in TABLE_B for i in range(k)]
def end_B(c0, c1): return max(a1 for u, v, a1, k in TABLE_B if c0 < v and u < c1)
def job(j, seed=None):
    V = version(); kind, c0, c1, a0 = j; t = time.time(); r = dict(kind=kind, c=[c0, c1], a0=a0, ok=False, version=V)
    try:
        if kind == 'A':
            import own_strip
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): ok = own_strip.run('omega', c0, c1, a0)
            L = [l for l in buf.getvalue().splitlines() if l.strip()]; r.update(last=L[-1], before=L[-2][:200], ok=ok is True and L[-1].startswith('OWN CERTIFICATE omega [%r, %r]: VERIFIED,' % (c0, c1)))
        else:
            al, rest, seed, info = block(c0, c1, a0, end_B(c0, c1), seed); r.update(alpha=al, rest=rest, ok=True, seed=seed, **info)
    except BaseException as e: r.update(error=repr(e)[:300])
    r['seconds'] = round(time.time() - t, 1); return r
def check(b, what):
    if not b: sys.exit('NOT VERIFIED: ' + what)
def covered(R):
    """do the accepted lines cover the region of parts A and B?  (a line of part B with the numbers alpha_0 < ... < alpha_m: all cells between them were accepted; alpha_0 = pi/2 if a0 = 0)"""
    A = sorted(r['c'] + [r['a0']] for r in R if r['kind'] == 'A'); c = A[0][0]; check(c <= TABLE_A[0][0], 'A begins too late')
    for c0, c1, a in A:
        check(c0 <= c < c1 and all(a >= x for u, v, x in TABLE_A if c0 < v and u < c1), 'A has a gap at %r' % c); c = c1
    check(c >= TABLE_A[-1][1], 'A ends too early')
    B = [r for r in R if r['kind'] == 'B']
    for r in B:
        al = r['alpha']; check(len(al) >= 1 and all(x < y for x, y in zip(al, al[1:])) and (al[0] == np.pi / 2 if r['a0'] == 0 else al[0] == r['a0'] > np.pi / 2), 'numbers of a line')
    for u, v, a1, k in TABLE_B:
        cut = sorted({u, v} | {x for r in B for x in r['c'] if u < x < v})
        for p, q in zip(cut, cut[1:]):
            S = sorted((-1. if r['a0'] == 0 else r['alpha'][0], r['alpha'][-1]) for r in B if r['c'][0] <= p and q <= r['c'][1] and len(r['alpha']) > 1); cur = -1.
            for x, y in S:
                if x <= cur: cur = max(cur, y)
            check(cur >= a1, 'B does not reach alpha = %r for c in [%r, %r]' % (a1, p, q))
    return True
def result(path):
    R = [json.loads(l) for l in open(path)]; V = version(); check(R and all(right_version(r) for r in R), 'the lines were written by exactly these programs')
    check(all(r['ok'] is True for r in R), 'a job failed'); covered(R); A, B = [[r for r in R if r['kind'] == k] for k in 'AB']
    print('A: %d strips (%d of them from first_start/), %s cells, %.1f h' % (len(A), sum(r['version'] != V for r in A), sum(int(r['last'].split('VERIFIED, ')[1].split(' cells')[0]) for r in A), sum(r['seconds'] for r in A) / 3600))
    for u, v, a1, k in TABLE_B:
        S = [r for r in B if u <= (r['c'][0] + r['c'][1]) / 2 <= v and len(r['alpha']) > 1]
        print('B: c in [%g, %g], alpha from pi/2 to %g: %d blocks, %d cells, max Z %.3f, max E %.1e, max N %d, max n %d, P\' - 4 >= %.6f (lower bounds, rounded to nearest), %.1f h' % (u, v, a1, len(S), sum(len(r['alpha']) - 1 for r in S), max(r['Z'] for r in S), max(r['E'] for r in S), max(r['N'] for r in S), max(r['n'] for r in S), min(r['low'] for r in S), sum(r['seconds'] for r in S) / 3600))
    print('VERIFIED BY THE SECOND PROGRAM: P\' > 4 for 0.06 <= c <= 0.8, pi/2 < alpha <= a_1(c);', len(R), 'lines, programs', V[:16])
def main(path, processes):
    V = version(); R = [json.loads(l) for l in open(path)] if os.path.exists(path) else []; check(all(right_version(r) for r in R), 'the output file was written by other programs')
    key = lambda j: (j[0], j[1], j[2], j[3]); done = {(r['kind'], r['c'][0], r['c'][1], r['a0']) for r in R}; J = strips_A() + blocks_B()
    J += [('B', *x) for r in R for x in map(tuple, r.get('rest', []))]; todo = [j for j in J if key(j) not in done]; t = time.time(); n = 0
    todo.sort(key=lambda j: (j[0] == 'B', -j[1])); run, seeds = {}, {}
    with open(path, 'a') as f, ProcessPoolExecutor(processes) as ex:
        while todo or run:
            while todo and len(run) < processes: j = todo.pop(0); run[ex.submit(job, j, seeds.pop(j, None))] = j
            for q in wait(run, return_when=FIRST_COMPLETED).done:
                del run[q]; r = q.result(); n += 1; seed = r.pop('seed', None); f.write(json.dumps(r) + '\n'); f.flush(); follow_up = [('B', *x) for x in r.get('rest', [])]; todo[:0] = follow_up; seeds.update({x: seed for x in follow_up})
                print(n, len(todo), r['kind'], r['c'], r['a0'], 'ok' if r['ok'] else 'FAILED ' + str(r.get('error', r.get('last')))[:200], ('-> %.4f, %d cells, %d blocks follow, low %.4f Z %.3f n %d' % (r['alpha'][-1], len(r['alpha']) - 1, len(r['rest']), r['low'], r['Z'], r['n'])) if 'alpha' in r else '', r['seconds'], 's | total %.0f s' % (time.time() - t), flush=True)
    result(path)
if __name__ == '__main__':
    check(__debug__, 'do not use python -O')
    if sys.argv[1] == 'all': main(sys.argv[2], int(sys.argv[3]))
    elif sys.argv[1] == 'check': result(sys.argv[2])
    else:
        al, rest, seed, info = block(*[float(x) if float(x) else 0 for x in sys.argv[2:6]], log=lambda s: print(s, flush=True)); print(len(al) - 1, 'cells up to', al[-1], 'then', rest, info)
