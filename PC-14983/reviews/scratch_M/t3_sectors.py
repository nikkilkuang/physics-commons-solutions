# v_0 = v* + random terms of degree 4,5: random points of U_0 are followed in both time directions (time divided by N^3);
# expected: both ends leave U_0; the pairs (arc of entry, arc of exit) are exactly the six pairs of neighbouring zeros of b
import sys, collections
sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
src = open('reviews/scratch_M/t1_lemma2.py').read().split('ok = True')[0]
exec(src)
rng2 = np.random.default_rng(141)
allok = True
for c, l, amp in [((0,1,3),(3,1,4),0.8), ((-2,-0.5,1),(1.5,1,1.7),0.8)]:
    f, L = make(c, l, amp); N0 = 0.03
    names, pos = [], []
    for i, ci in enumerate(c):
        t0 = brentq(lambda t: np.sin(t) - ci*np.cos(t)**2, -np.pi/2+1e-9, np.pi/2-1e-9)
        for nm, tt in ((f'{i+1}+', t0), (f'{i+1}-', np.pi-t0)):
            names.append(nm); pos.append(tt % (2*np.pi))
    kind = {nm: ('out' if rates(f, p, 1e-6)[0] > 0 else 'in') for nm, p in zip(names, pos)}
    order = [names[k] for k in np.argsort(pos)]
    pairs = collections.Counter(); stuck = 0
    for _ in range(150):
        t, N = rng2.uniform(0, 2*np.pi), N0*np.exp(-rng2.uniform(0.05, 1.5)); ends = []
        for sg in (-1, 1):
            ev = lambda s, y: y[1] - np.log(N0); ev.terminal = True; ev.direction = 1
            def rhs(s, y):
                a, b = rates(f, y[0], np.exp(y[1])); return [sg*b, sg*a]
            r = solve_ivp(rhs, (0, 60), [t, np.log(N)], events=ev, rtol=1e-7, atol=1e-9)
            if r.status != 1: stuck += 1; ends.append('stays'); continue
            te = r.y[0][-1] % (2*np.pi); d = [min(abs(te-p), 2*np.pi-abs(te-p)) for p in pos]; ends.append(names[int(np.argmin(d))])
        pairs[tuple(ends)] += 1
    neigh = {(order[k], order[(k+1) % 6]) for k in range(6)} | {(order[(k+1) % 6], order[k]) for k in range(6)}
    good = stuck == 0 and len(pairs) == 6 and all(p in neigh and kind[p[0]] == 'in' and kind[p[1]] == 'out' for p in pairs)
    allok &= good
    print(c, l, 'order', order, kind); print('   not leaving:', stuck, ' (entry, exit) pairs:', dict(pairs), 'OK' if good else 'CHECK')
print('ALL OK' if allok else 'CHECK')
