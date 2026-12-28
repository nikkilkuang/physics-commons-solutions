"""d_t P_t < 0 on the closed rectangle D for all t in [t_*-0.57/4096, t_*] (contains I).
Taylor arithmetic of P(z,t) with one t-derivative: centre (degree 3) + Lagrange remainder on the box (degree 4).
Consequence: for t in I,  P_t >= P_{t_2}, t_2=t_*-0.54/4096."""
import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from multiprocessing import Pool
from box_d import *
set_prec(80)
DT0 = arb(fmpq(57, 200))/N
T0 = tstar()-DT0+UNIT*DT0
assert T0.contains(tstar()) and T0.contains(t_of_sigma(fmpq(57, 100)))

def dtP_jets(z1, z2, deg, Tb):
    R = Ring(2, deg, 1)
    x = R.var(0, arb(XC)+arb(F33)*z1, one=arb(F33))
    j = R.var(1, arb(JC)+arb(F44)*z2, one=arb(F44))
    return P_raw(x, j, params_jet(R, Tb)).part(1)

def bound(args):
    a, b, r1, r2 = args
    z1, z2, h = arb(a), arb(b), (arb(r1), arb(r2))
    c = dtP_jets(z1, z2, 3, T0)
    t = dtP_jets(z1+UNIT*h[0], z2+UNIT*h[1], 4, T0)
    b = recenter(c, t, h, UNIT, ZERO1).c[0]
    return b
def work(a):
    b = bound([fmpq(*v) for v in a])
    if not b.is_finite():
        return (False, None, None)
    return (bool(b < 0), dec_hi(b, 4), dec_lo(b, 4))

if __name__ == '__main__':
    n1, n2 = 24, 24
    boxes = [((18*(2*i+1-n1), 100*n1), (30*(2*j+1-n2), 100*n2), (18, 100*n1), (30, 100*n2)) for i in range(n1) for j in range(n2)]
    t0 = time.time()
    with Pool(8) as p:
        out = p.map(work, boxes, chunksize=8)
    ok = all(o[0] for o in out)
    print('d_t P_t < 0 on closed D x [t_*-0.57/4096, t_*]: %s   (%d boxes, %.1f s);  range of d_t P in (%s, %s)' % (
        'PROVED' if ok else 'NOT PROVED', len(boxes), time.time()-t0, min(float(o[2]) for o in out), max(float(o[1]) for o in out)))
    sys.exit(0 if ok else 1)
