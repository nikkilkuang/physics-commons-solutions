import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import mpmath as mp
import ps_indep as ps
mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 40

def Pxy(t, x, y):
    return ps.Pfun(t, x, y)

def grad(t, x, y):
    return (mp.diff(lambda s: Pxy(t, s, y), x), mp.diff(lambda s: Pxy(t, x, s), y))

# step 1: at t = 0.9459 minimise P in (x,y) by Newton on gradient
t = mp.mpf('0.94585')
x, y = mp.mpf(0), mp.mpf(-2.8)
# coarse scan at this t
best = None
u = ps.params(t)[0]
for i in range(1, 40):
    for j in range(1, 40):
        xx = -1 + 2*mp.mpf(i)/40
        yy = -1 - (1/u - 1)*mp.mpf(j)/40
        v = Pxy(t, xx, yy)
        if best is None or v < best[0]:
            best = (v, xx, yy)
print('coarse min at t=0.94585:', [mp.nstr(b, 8) for b in best])
x, y = best[1], best[2]
f = lambda tt, xx, yy: [Pxy(tt, xx, yy), mp.diff(lambda s: Pxy(tt, s, yy), xx), mp.diff(lambda s: Pxy(tt, xx, s), yy)]
sol = mp.findroot(f, (t, x, y))
ts, xs, ys = sol
print('t_* =', mp.nstr(ts, mp.mp.dps - 5))
print('x_* =', mp.nstr(xs, 30), ' y_* =', mp.nstr(ys, 30), ' u y_* =', mp.nstr(ps.params(ts)[0]*ys, 30))
print('residuals', [mp.nstr(v, 5) for v in f(ts, xs, ys)])
print('run bracket: 0.94585054079704846320 < t_* < 0.94585054079704846321')
