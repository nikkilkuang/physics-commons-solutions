"""Test 4: the residual vector e of (C7) against the brute force operator applied to the actual field phi_N p."""
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from c7 import *
from test_operator import nabla_op, cj, I
from test_ops import bigmetric
from flint import acb
import geom
ctx.dps = 50
def refresh():
    for sd in SIDES:
        p, lam = pol(sd); d1, d2 = dop(p, 0), dop(p, 1)
        POLS[sd].update(p=cmat(p), d=[cmat(d1), cmat(d2)], dd=[cmat(dop(d1, 0)), cmat(dop(d2, 1))])
if __name__ == '__main__':
    refresh()
    Lm, Li = slots.Larb()
    for side, z1, z2 in ((-1, 0.031, -0.047), (1, -0.052, 0.083)):
        z1, z2 = arb(z1), arb(z2)
        t = t_of_sigma(SIDES[side]); p = params(t, asqrt)
        # e from the code
        x, jj = xj_jets(z1, z2, 2)
        g0 = Geo(z1, z2, p, 2); g0.riemann()
        ec, pc = residual_jets(g0, P_raw(x, jj, p), z1, z2, 1, side, 0)
        e = ec[0]+(Li*Z0_slots_jets(g0, 0)[0]*Lm*colm(pc, 0))*(arb(1)/N)
        # brute force
        g = bigmetric(z1, z2, p, 2); gi, det = geom.mat_inv_block(g)
        Gam = geom.christoffel(g, gi); Rm = geom.lower_first(g, geom.riemann_up(Gam))
        R = Ring(2, 2)
        Z = [R.var(0, z1), R.var(1, z2)]
        w1, w2 = arb(W1), arb(W2)
        q = (Z[0]*Z[0]*w1+Z[1]*Z[1]*w2)*(-arb(N)/2)
        q0 = q.c[0]; dq = q-q0
        ph = (dq+dq*dq*(arb(1)/2)+1)*q0.exp()
        pj = vec_jets(cmat(pol(side)[0]), z1, z2, 2)
        f = [Jet(R, [pj[r, k] for k in range(R.nc)])*ph for r in range(15)]
        gf = [sum((f[s]*Lm[r, s] for s in range(15)), f[0]*0) for r in range(15)]
        U = [[None]*5 for _ in range(5)]
        for r, (a, b) in enumerate(SLOTS):
            v = cj(gf[r])*(I if phase(a, b) else acb(1)); U[a][b] = v; U[b][a] = v
        k = kframe()+[arb(0), arb(0)]
        ref = nabla_op(U, N, g, gi, Gam, Rm, k, 2)
        vec = arb_mat(15, 1, [(ref[a][b]*(-I if phase(a, b) else acb(1))).real for (a, b) in SLOTS])
        im = max(float(abs((ref[a][b]*(-I if phase(a, b) else acb(1))).imag).abs_upper()) for (a, b) in SLOTS)
        amp = (Li*vec)*(arb(1)/N)*(1/q0.exp())
        amp[0, 0] = amp[0, 0]-arb(POLS[side]['lam'])
        dv = max(float((amp-e)[r, 0].abs_upper()) for r in range(15))
        print('side %d: max |e_code - e_brute| <= %.1e, |e| = %.3e, imaginary part <= %.1e' % (side, dv, sum(float(e[r, 0])**2 for r in range(15))**.5, im))
        assert dv < 1e-14 and im < 1e-14
