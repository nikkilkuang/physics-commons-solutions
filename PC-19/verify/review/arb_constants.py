"""Reviewer re-check of analytic constants used in the PC-000019 n>=8 tail arguments.

Rigorous parts use python-flint arb (ball arithmetic).  Cross-checks of the
hypergeometric closed form use an mpmath ODE integration (non-rigorous).
"""
from flint import arb, ctx
import mpmath as mp

ctx.prec = 200


def h14(d):
    v = d + 1
    h = arb(v) / 2
    gam = (h * h - 2 * v).sqrt()
    am, ap = h - gam, h + gam
    z = -arb(63) / 16
    ch = arb(65) / 16
    t = -z * z
    m0 = ch ** v
    a, b = -am / 2, -ap / 2
    E = t.hypgeom_2f1(a, b, arb(1) / 2)
    # dE/dz = (ab/(1/2)) 2F1(a+1,b+1;3/2;-z^2) * (-2z); dE/ds = cosh(s) dE/dz
    dEdz = (a * b / (arb(1) / 2)) * t.hypgeom_2f1(a + 1, b + 1, arb(3) / 2) * (-2 * z)
    P = E / m0
    Ep = ch * dEdz / m0
    L = 3 * arb(2).log()
    Astar = 16 * (d - 1) * arb(2) ** (-36)
    err = 2 * L * (5 + 2 * v) * ((v + 2) * (arb(3) / 2).sqrt() + (3 * arb(v)).sqrt()) * Astar
    return P, 4 * P + Ep, err


def ode_check(d):
    """Integrate E'' - v tanh(s) E' + 2 v E = 0 from s=0 to s=-log 8 (mpmath)."""
    mp.mp.dps = 30
    v = d + 1
    f = mp.odefun(lambda s, y: [y[1], v * mp.tanh(s) * y[1] - 2 * v * y[0]], 0, [mp.mpf(1), mp.mpf(0)])
    th = mp.log(8)          # F(theta)=E(-theta) solves the same equation
    E, dF = f(th)
    dE = -dF
    m0 = mp.cosh(th) ** v
    return E / m0, 4 * E / m0 + dE / m0


def main():
    print('(H14): for 8<=d<=24 need P(-L)>0 and 4P+E\'/m0 + err < 0 (claimed 4P+E\'/m0 < -0.00378, err < 0.000052)')
    worst = None
    for d in range(8, 25):
        P, inc, err = h14(d)
        ok = P > 0 and inc + err < 0
        Pm, incm = ode_check(d)
        print(f'd={d:2d} n={d+1:2d}: P={P.str(8)}  4P+E\'/m0={inc.str(8)}  err={err.str(5)}  ok={ok}  '
              f'ODE cross-check: P={mp.nstr(Pm, 8)} 4P+E\'/m0={mp.nstr(incm, 8)}')
        worst = inc if worst is None or inc.upper() > worst.upper() else worst
    print('max over d of 4P+E\'/m0:', worst.str(8))
    # d=8 closed form 1-9z^2+3z^4+z^6/5
    z = -arb(63) / 16
    E8 = 1 - 9 * z**2 + 3 * z**4 + z**6 / 5
    t = -z * z
    v = 9; h = arb(9) / 2; gam = (h * h - 18).sqrt()
    print('d=8 closed form vs 2F1:', E8.str(10), t.hypgeom_2f1(-(h - gam) / 2, -(h + gam) / 2, arb(1) / 2).str(10))
    # (H13) premise 4v/65 < v-8 for v>=9 and (H11) polynomial bounds on z=tanh s in [-1,0]
    mp.mp.dps = 20
    P4 = lambda z: (35 * z**4 - 30 * z**2 + 3) / 8
    P4s = lambda z: (1 - z * z) * (140 * z**3 - 60 * z) / 8
    B = lambda z: -35 * z**3 / 8 + 55 * z / 24
    Bs = lambda z: (1 - z * z) * (-105 * z**2 / 8 + 55 / 24)
    zs = [mp.mpf(-i) / 20000 for i in range(20001)]
    print('(H11) sup|P4|,|P4\'|,|B|,|B\'| on z in [-1,0]:',
          [mp.nstr(max(abs(f(z)) for z in zs), 6) for f in (P4, P4s, B, Bs)], 'claimed <= 1,3,3,4')
    # Wronskian of P4 and Q4 = s P4 + B in s (should be 1), and Q4 solves V''+20 sech^2 V = 0
    Q4 = lambda s: s * P4(mp.tanh(s)) + B(mp.tanh(s))
    V = lambda s: P4(mp.tanh(s))
    for s0 in (mp.mpf('-2.3'), mp.mpf('-0.4')):
        W = V(s0) * mp.diff(Q4, s0) - mp.diff(V, s0) * Q4(s0)
        res = mp.diff(Q4, s0, 2) + 20 * mp.sech(s0) ** 2 * Q4(s0)
        print(f'  s={s0}: Wronskian={mp.nstr(W, 12)}  residual of Q4 equation={mp.nstr(res, 3)}')


if __name__ == '__main__':
    main()
