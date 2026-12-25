"""Test of the loop calculation on Schwarzschild-de Sitter (solution.md, Sec. 5): a mass plus an exactly solvable quadratic potential, order (GM)^3 h^2, h = Lambda/3 (same power counting as (GM)^3 T^2).
  dimensionally regularised loop (sds_loops.py, stored in data/sds_loops.json)
     = sum over the physical modes in D=4 (zeta-regularised) + part of r -> infinity (sds_outer.py) + what is left at r -> 0 (only for a scalar: l=0 mode, sds_ddim_modes.py).
No FORM needed; 40 s."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mpmath as mp
from fractions import Fraction as Fr
import sds_background, sds_modes, sds_outer, sds_ddim_modes
mp.mp.dps = 40
assert all(sds_background.on_shell(sds_background.make(d)) for d in ('7/2', '2999999/1000000')); print('background solves the field equations with Lambda exactly (orders M^2 h^2, d = 7/2 and 2.999999)')
B2 = lambda a: a*a-a+Fr(1, 6); B4 = lambda a: a**4-2*a**3+a*a-Fr(1, 30)
def zsum(c, l0): a = l0+Fr(1, 2); return 8*(-B4(a)/4)+2*(c-1)*(-B2(a)/2)          # sum_{l>=l0} (2l+1)(4 l(l+1)+c), zeta-regularised
num = lambda x: mp.mpf(x.mid().str(35, radius=False)); C = {'scalar': Fr(-11, 6), 'photon': Fr(-5, 6), 'RW': Fr(-59, 6), 'Zerilli': Fr(-59, 6)}; first = {'scalar': 1, 'photon': 1, 'RW': 2, 'Zerilli': 2}
for k, c in C.items():
    dev = max(abs(num(sds_modes.lndet(k, l))-4*l*(l+1)-mp.mpf(c.numerator)/c.denominator) for l in range(first[k], first[k]+5)); assert dev < mp.mpf(10)**-20
    print('D=4, %-8s ln det_l = 4 l(l+1) + (%s) for l = %d..%d , largest deviation %s' % (k, c, first[k], first[k]+4, mp.nstr(dev, 2)))
s0 = num(sds_modes.lndet('scalar', 0)); s0d = num(sds_ddim_modes.limit('scalar', 0)); assert abs(s0+mp.mpf(11)/10) < 1e-20 and abs(s0d+mp.mpf(67)/30) < 1e-18
print('scalar l=0: D=4 %s , limit from D dimensions %s , left at r -> 0: %s = -17/15' % (mp.nstr(s0, 15), mp.nstr(s0d, 15), mp.nstr(s0d-s0, 15)))
for kind, l, ref in (('Maxwell V', 1, 'photon'), ('Maxwell S', 1, 'photon'), ('gravity V', 2, 'RW'), ('gravity S', 2, 'Zerilli')):
    x = num(sds_ddim_modes.limit(kind, l))-num(sds_modes.lndet(ref, l)); assert abs(x) < 1e-18; print('%s l=%d: limit from D dimensions minus D=4: %s' % (kind, l, mp.nstr(x, 2)))
modes = {'scalar': zsum(C['scalar'], 1)+Fr(-11, 10), 'photon': 2*zsum(C['photon'], 1), 'graviton': zsum(C['RW'], 2)+zsum(C['Zerilli'], 2)}
outer = {'scalar': Fr(-29, 36), 'photon': Fr(-4, 9), 'graviton': Fr(-449, 18)}; left = {'scalar': Fr(-17, 15), 'photon': Fr(0), 'graviton': Fr(0)}; const = {'scalar': 'scalar', 'photon': 'photon', 'graviton': 'RW'}
data = json.load(open(os.path.join(HERE, '..', '..', '..', 'data', 'sds_loops.json')))
for i, k in enumerate(('scalar', 'photon', 'graviton')):
    o, c0, det = sds_outer.outer(k); assert abs(o-mp.mpf(outer[k].numerator)/outer[k].denominator) < 1e-15 and abs(c0) < 1e-30
    assert all(abs(c[0]-4) < 1e-15 and abs(c[1]+1-mp.mpf(C[const[k]].numerator)/C[const[k]].denominator) < 1e-15 and abs(c[2]) < 1e-30 for w, c in det.items() if w != 'gravity T')      # 4 nu^2+c-1
    p = modes[k]+outer[k]+left[k]; d = data[str(i)]
    for e in [e for e in d if e[0] != '-']:
        a, b = mp.mpf(d[e]), mp.mpf(d['-'+e]); dev = abs((a+b)/2-mp.mpf(p.numerator)/p.denominator); assert dev < 1e-8
        print('%-8s modes %s, r->oo %s, r->0 %s, sum %s = %s ;  loop: %s, %s (eps = +-%s), mean minus sum: %s' % (k, modes[k], outer[k], left[k], p, mp.nstr(mp.mpf(p.numerator)/p.denominator, 12), mp.nstr(a, 14), mp.nstr(b, 14), e, mp.nstr(dev, 2)))
print('all agree')
