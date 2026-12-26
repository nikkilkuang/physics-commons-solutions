"""Compare the run's finite-chart minors (verify_diring_three_directions.minors) at points
with the reviewer's independent IM-based matrix."""
import sys, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, '.')
sys.path.insert(0, '..')
from indep_B import *
from fastbg import solve_bg
from flint import arb, ctx
import verify_diring_three_directions as V3
mp.mp.dps = 50
ctx.prec = 200

def mine(s, f):
    (p, q, d), = solve_bg(s, f, (1, 1), tries=150)
    x = background(s, f, [mp.mpf(p), mp.mpf(q), mp.mpf(d)])
    keys = ['jL', 'jR', 'logsL', 'logsR', 'UL', 'UR']
    def F(y):
        c = charges(y)
        return [c[k] for k in keys] + [y[1], y[4], y[2] + y[3], y[5]]
    base, Jm = jac(F, x)
    # Solve for spacing rates giving prescribed (ldot,kdot,gdot,ddot) and zero spin rates.
    # Unknown: 6 spacing rates. Equations: jL,jR rates = 0, l,k,g,d rates prescribed.
    rows = [0, 1, 6, 7, 8, 9]
    A = mp.matrix([[Jm[i, j] for j in range(6)] for i in rows])
    Ainv = mp.inverse(A)
    l, k = x[1], x[4]
    ff = mp.mpf(f)
    targets = [[0, 0, l, 0, 0, 0], [0, 0, 0, k, 0, 0], [0, 0, 0, 0, 1, -ff]]
    M = mp.zeros(3, 3)
    for c, tvec in enumerate(targets):
        v = Ainv * mp.matrix(tvec)
        r = Jm * v
        M[0, c] = r[2]; M[1, c] = r[3]; M[2, c] = ff * r[5] - r[4]
    return [M[0, 0], mp.det(M[:2, :2]), mp.det(M)]

def agent(s, f):
    S = arb(s) if isinstance(s, int) else arb(str(s))
    Fr = arb(str(f))
    vals, three = V3.minors(S, Fr, False)
    return [vals[1], vals[2], three.v]

for s, f in [(2, 0.5), (1, 0.25), (3, 0.7), (0.8, 0.1), (3.9, 0.95)]:
    m = mine(s, f); a = agent(s, f)
    print(s, f, 'mine', [mp.nstr(v, 15) for v in m])
    print('      agent', [v.str(15) for v in a], flush=True)
