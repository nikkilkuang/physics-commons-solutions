"""referee: exact test that rectangles cover the region of parts A and B (own algorithm: every point of a finite grid that contains a point of every open cell of the arrangement and every end point; the numbers are compared as doubles, which is exact).
usage: cover.py OUT.jsonl       the lines of own_slope.py, every pair of consecutive numbers of 'alpha' being one cell"""
import sys, json, bisect
def line(segs, top):
    """do the closed segments [x, y] (x = None: the open end at pi/2) cover (pi/2, top]?"""
    ys = sorted({y for x, y in segs} | {x for x, y in segs if x is not None} | {top}); ys = [y for y in ys if y <= top]; begin = [y for x, y in segs if x is None]
    if not begin: return False
    pts = ['first'] + [(y, 0) for y in ys] + [(y, 1) for y in ys[:-1]]         # (y, 0): the point y; (y, 1): a point between y and the next number
    for p in pts:
        if p == 'first': ok = True                                             # a neighbourhood of pi/2: some cell begins there
        else:
            y, r = p; nxt = ys[bisect.bisect_right(ys, y)] if r else y; ok = any((x is None or x <= y) and nxt <= z for x, z in segs)
            if y < min(begin): ok = True
        if not ok: return False
    return True
def region(S, TA, TB):
    """S: lists ['A', c0, c1, a] (the whole curve up to a) and ['B', c0, c1, s0 or 'pi/2', s1]"""
    ok = True
    for kind, rows in (('A', TA), ('B', [r[:3] for r in TB])):
        R = [(s[1], s[2], None if kind == 'A' or s[3] == 'pi/2' else s[3], s[-1]) for s in S if s[0] == kind]
        for u, v, top in rows:
            Q = [r for r in R if r[0] < v and u < r[1]]; cs = sorted({u, v} | {x for r in Q for x in r[:2] if u <= x <= v})
            for p, q in zip(cs, cs[1:]): ok = ok and line([(x, y) for c0, c1, x, y in Q if c0 <= p and q <= c1], top)        # covers the closed interval [p, q]
    return ok
def rows(path):
    S = []
    for l in open(path):
        r = json.loads(l); assert r['ok'] is True, 'a job failed'
        if r['kind'] == 'A': assert ': VERIFIED,' in r['last'] and r['last'].startswith('OWN CERTIFICATE omega [%r, %r]' % tuple(r['c'])); S.append(['A', *r['c'], r['a0']])
        else:
            a = r['alpha']; assert (r['a0'] == 0 and a[0] == 1.5707963267948966) or a[0] == r['a0'] > 1.5707963267948966
            S += [['B', *r['c'], 'pi/2' if r['a0'] == 0 and i == 0 else a[i], a[i + 1]] for i in range(len(a) - 1)]; assert all(x < y for x, y in zip(a, a[1:]))
    return S
S1 = [(0.06, 0.2, 3.75), (0.2, 0.28, 3.85), (0.28, 0.32, 4.0)], [(0.32, 0.34, 4.3), (0.34, 0.36, 4.3), (0.36, 0.5, 4.7), (0.5, 0.6, 4.85), (0.6, 0.7, 5.1), (0.7, 0.75, 5.35), (0.75, 0.8, 5.7)]      # copied from (S1) of slope_bound.md
if __name__ == '__main__': S = rows(sys.argv[1]); print('cells and strips', len(S), 'cover the region of (S1) for 0.06 <= c <= 0.8:', region(S, *S1))
