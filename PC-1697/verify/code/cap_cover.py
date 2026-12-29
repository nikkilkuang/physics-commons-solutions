"""Exact check that the certificates cover all amplitudes, and the summary table.   usage: cap_cover.py 8/5 lo cert/p16_*.json cert/l16.json"""
import sys, json, math
from fractions import Fraction as Fr
q = sys.argv[1]; lo = Fr(sys.argv[2]); fin = []; la = []
for fn in sys.argv[3:]:
    for z in json.load(open(fn)):
        assert Fr(z.get('q', q)) == Fr(q), "certificate for another charge"; assert z['dev'] <= (1 if 'a' in z else .9)
        if 'a' in z: fin.append((Fr(z['a'][0]), Fr(z['a'][1]), z))
        else: la.append((Fr(z['delta'][0]), Fr(z['delta'][1]), z))
def union(I, start, name):
    x = start; n = 0
    for a, b, z in sorted(I, key=lambda t: t[:2]):
        if a > x: return x
        x = max(x, b)
    return x
hi = union(fin, lo, 'a'); d = union(la, Fr(0), 'delta'); first = min(a for a, b, z in fin)
print("q=%s: finite part covers [%.7f, %s=%.6f] with %d intervals (first one starts at %.7f); large-amplitude part covers 0<1/a<=%s, i.e. a>=%.6f, with %d intervals" % (q, float(lo), hi, float(hi), len(fin), float(first), d, float(1/d) if d else float('inf'), len(la)))
print("ALL AMPLITUDES a>=%.7f COVERED" % float(lo) if d and 1/d <= hi else "NOT COMPLETE")
up1 = lambda x: math.ceil(x*10)/10          # upper bounds are rounded up
f = lambda L, k: max(z[k] for a, b, z in L) if L else float('nan')
print("largest |F-r xi|/r: finite %.2e, large %.2e;  Kretschmann scalar <= %.1f (finite), %.1f (large, core %.2f);  steps per solution %s" % (f(fin, 'dev'), f(la, 'dev'), up1(f(fin, 'K')), up1(f(la, 'K')), math.ceil(f(la, 'Kcore')*100)/100, "%d...%d" % (min(z['steps'] for a, b, z in fin+la), max(z['steps'] for a, b, z in fin+la))))
if all('u_c' in z for a, b, z in fin): print("smallest proved lower bound of u_c on the finite part %.4f;  largest deviation from the vacuum data at x_M %.2e;  curvature maximum %.1f in %s" % (min(z['u_c'] for a, b, z in fin), max([max(z['ew'], z['pert']) for a, b, z in la]+[0]), *max((up1(z['K']), "[%.5f, %.5f]" % (a, b)) for a, b, z in fin)))
