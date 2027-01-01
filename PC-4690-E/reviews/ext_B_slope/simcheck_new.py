"""test of covered() and of the book-keeping of main() with a replacement for the computation"""
import random, json, os, numpy as np, own_slope_new as o
random.seed(5)
def fake(c0, c1, a0, a1, seed=None, **kw):
    par = np.pi / 2 if a0 == 0 else a0; al = [par]; rest = []
    while par < a1:
        if len(al) > 1 and random.random() < .15 and c1 - c0 > 1e-3:
            k = random.choice([1, 2, 3]); e = [c0] + [c0 + (c1 - c0) * i / k for i in range(1, k)] + [c1]; rest = [(x, y, par) for x, y in zip(e, e[1:])]; break
        par = min(a1, par + random.uniform(.05, .5)); al.append(par)
    return al, rest, dict(x=0), dict(low=.1, Z=.5, E=.1, M=1., N=1, n=1, tries=0)
def lines():
    V = o.version(); R = [dict(kind='A', c=[c0, c1], a0=a, ok=True, version=V, last='OWN CERTIFICATE omega [%r, %r]: VERIFIED, 3 cells' % (c0, c1), seconds=1) for _, c0, c1, a in o.strips_A()]
    todo = o.blocks_B()
    while todo:
        j = todo.pop(); al, rest, _, info = fake(*j[1:], o.end_B(j[1], j[2])); todo += [('B', *x) for x in rest]
        R.append(dict(kind='B', c=[j[1], j[2]], a0=j[3], ok=True, version=V, alpha=al, rest=[list(x) for x in rest], seconds=1, **info))
    return R
def verdict(R):
    try: return o.covered(R) is True
    except SystemExit as e: return False
R = lines(); print(len(R), 'lines; complete:', verdict(R)); B = [i for i, r in enumerate(R) if r['kind'] == 'B']; A = [i for i, r in enumerate(R) if r['kind'] == 'A']
import copy
bad = {k: 0 for k in ('B removed', 'B ends early', 'B starts late', 'B one ulp narrower', 'A removed', 'A too short', 'Hopf cell missing')}; tot = dict(bad)
for t in range(300):
    for kind in bad:
        S = copy.deepcopy(R); i = random.choice(B if kind[0] in 'BH' else A); r = S[i]
        if kind == 'B removed':
            if len(r['alpha']) < 2: continue
            S.pop(i)
        elif kind == 'B ends early':
            if len(r['alpha']) < 2: continue
            r['alpha'][-1] = float(np.nextafter(r['alpha'][-1], 0))
        elif kind == 'B starts late':
            if r['a0'] == 0 or len(r['alpha']) < 2: continue
            r['alpha'][0] = r['a0'] = float(np.nextafter(r['a0'], 9))
        elif kind == 'B one ulp narrower':
            if len(r['alpha']) < 2: continue
            r['c'][0] = float(np.nextafter(r['c'][0], 1))
        elif kind == 'A removed': S.pop(i)
        elif kind == 'A too short': r['a0'] = 3.7
        else:
            if r['a0'] != 0: continue
            r['a0'] = r['alpha'][0]
        tot[kind] += 1; bad[kind] += verdict(S)
print('planted defects (number, wrongly accepted):', {k: (tot[k], bad[k]) for k in bad})
