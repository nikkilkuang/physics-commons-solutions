# (1) the two orbits of t3 with equal labels: where do they cross N=N_0, what is the sign of a there, are they inside an arc?
# (2) the same count with starting points deep inside U_0, so that both ends reach the arcs before N=N_0
import sys, collections
sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
src = open('reviews/scratch_M/t1_lemma2.py').read().split('ok = True')[0]
exec(src)
rng2 = np.random.default_rng(141)
def setup(c, l, amp):
    f, L = make(c, l, amp); names, pos = [], []
    for i, ci in enumerate(c):
        t0 = brentq(lambda t: np.sin(t) - ci*np.cos(t)**2, -np.pi/2+1e-9, np.pi/2-1e-9)
        for nm, tt in ((f'{i+1}+', t0), (f'{i+1}-', np.pi-t0)):
            names.append(nm); pos.append(tt % (2*np.pi))
    return f, names, pos
def follow(f, t, N, N0):
    out = []
    for sg in (-1, 1):
        ev = lambda s, y: y[1] - np.log(N0); ev.terminal = True; ev.direction = 1
        rhs = lambda s, y: [sg*v for v in rates(f, y[0], np.exp(y[1]))[::-1]]
        r = solve_ivp(rhs, (0, 80), [t, np.log(N)], events=ev, rtol=1e-7, atol=1e-9)
        out.append((r.status, r.y[0][-1]))
    return out
N0 = 0.03
f, names, pos = setup((0,1,3), (3,1,4), 0.8)
lab = lambda te: (lambda d: (names[int(np.argmin(d))], round(float(min(d)), 3)))([min(abs(te % (2*np.pi)-p), 2*np.pi-abs(te % (2*np.pi)-p)) for p in pos])
print('(1)')
for _ in range(150):
    t, N = rng2.uniform(0, 2*np.pi), N0*np.exp(-rng2.uniform(0.05, 1.5)); e = follow(f, t, N, N0)
    if lab(e[0][1])[0] == lab(e[1][1])[0]:
        print('  start theta=%.3f, N/N0=%.3f' % (t, N/N0), '| entry theta=%.3f' % (e[0][1] % (2*np.pi)), lab(e[0][1]), 'a=%.3f' % rates(f, e[0][1], N0)[0],
              '| exit theta=%.3f' % (e[1][1] % (2*np.pi)), lab(e[1][1]), 'a=%.3f' % rates(f, e[1][1], N0)[0])
print('   zeros:', {n: round(float(p), 3) for n, p in zip(names, pos)})
print('(2)')
allok = True
for c, l in [((0,1,3),(3,1,4)), ((-2,-0.5,1),(1.5,1,1.7)), ((-1,0.3,1.4),(4,1,3))]:
    f, names, pos = setup(c, l, 0.8); order = [names[k] for k in np.argsort(pos)]
    kind = {nm: ('out' if rates(f, p, 1e-7)[0] > 0 else 'in') for nm, p in zip(names, pos)}
    pairs, stuck, far = collections.Counter(), 0, 0.0
    for _ in range(80):
        e = follow(f, rng2.uniform(0, 2*np.pi), N0*np.exp(-rng2.uniform(4, 6)), N0)
        stuck += sum(s != 1 for s, _ in e); q = [lab(te) for _, te in e]; far = max(far, q[0][1], q[1][1]); pairs[(q[0][0], q[1][0])] += 1
    neigh = {(order[k], order[(k+1) % 6]) for k in range(6)} | {(order[(k+1) % 6], order[k]) for k in range(6)}
    good = stuck == 0 and len(pairs) == 6 and all(p in neigh and kind[p[0]] == 'in' and kind[p[1]] == 'out' for p in pairs)
    allok &= good
    print('  ', c, l, 'not leaving:', stuck, '| largest distance of the ends from a zero of b: %.3f' % far, '| pairs:', dict(pairs), 'OK' if good else 'CHECK')
print('ALL OK' if allok else 'CHECK')
