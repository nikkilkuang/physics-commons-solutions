"""Near-zone coefficients at eps = +-1e-15 (exact rational arithmetic at each eps): the average of the two values has an error O(eps^2) ~ 1e-28,
so the rational values are identified to about 27 digits.   usage: sharpen.py [nworkers] [E|B] [spins: 0,1,3,2,12]      results: ../data/sharpened.json"""
import sys, os, json, io, contextlib, mpmath as mp, sympy as sp
import driver, mag_driver, spinor
mp.mp.dps = 60; P = 10**15; target = {('E', 0): '1/6', ('E', 12): '31/120', ('E', 1): '-1/15', ('E', 2): '121/5', ('E', 3): '173/30', ('B', 0): '1/45', ('B', 12): '-1/144', ('B', 1): '0', ('B', 2): '-16/15', ('B', 3): '-89/45'}
nw = int(sys.argv[1]) if len(sys.argv) > 1 else 6; tides = sys.argv[2] if len(sys.argv) > 2 else 'EB'; spins = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0, 12, 1, 3, 2]
OUT = driver.OUT; tmp = __import__('formrun').WORK; driver.OUT = mag_driver.OUT = spinor.OUT = os.path.join(tmp, 'sharpen')
fn = os.path.join(OUT, 'sharpened.json'); res = json.load(open(fn)) if os.path.exists(fn) else {}
for tide in tides:
    for s in spins:
        v = []
        for sg in (1, -1):
            with contextlib.redirect_stdout(io.StringIO()):
                e = '%d/%d' % (sg, P); v.append(spinor.main(tide, e, '0' if tide == 'E' else '0,0,0', nw) if s == 12 else driver.main(s, e, '0', nw) if tide == 'E' else mag_driver.main(s, e, '0,0,0', nw, verbose=False))
        a = (v[0]+v[1])/2; t = sp.Rational(target[tide, s]); d = a-mp.mpf(int(t.p))/int(t.q); res['%s_s%d' % (tide, s)] = dict(average=mp.nstr(a, 32), rational=target[tide, s], difference=mp.nstr(d, 3), plus=mp.nstr(v[0], 40), minus=mp.nstr(v[1], 40))
        json.dump(res, open(fn, 'w'), indent=1); print(tide, 'spin', '1/2' if s == 12 else s, ' average =', mp.nstr(a, 32), '  -', target[tide, s], '=', mp.nstr(d, 3), flush=True)
