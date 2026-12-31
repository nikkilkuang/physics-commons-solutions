"""Compare the enclosures of alpha(omega), alpha'(omega) stored by the program (all 348 cells) with the reference solution from dde_solver.py (time integration)."""
import json, numpy as np, sys
from dde_solver import branch
cert = json.load(open(sys.argv[1])); d = json.load(open(sys.argv[2])); nd = d['nodes']
om = [np.pi/2 if c['omega'] == 'pi/2' else float.fromhex(c['omega']) for c in nd]; tau = [float.fromhex(c['tau']) for c in nd]; s = [float.fromhex(c['s']) for c in nd]
ts = [0, .25, .5, .75, 1]; pts = []
for i in range(348):
    for t in ts:
        o = om[i]+t*(om[i+1]-om[i])
        if t == 0: o = om[i]
        if t == 1: o = om[i+1]
        pts.append((i, t, o))
real = sorted({o for i, t, o in pts if o < np.pi/2-1e-9}); sol = dict(zip(real, branch(real)))
print('number of reference orbits', len(real), ' largest residual', max(sol[o][2] for o in real))
worst = dict(alpha=1e9, dalpha=1e9); rt = 0; rr = 0; bad = 0; tight = []
for i, t, o in pts:
    a, da = (np.pi/2, 1-1.5*np.pi) if o not in sol else sol[o][:2]
    lo, hi = cert[i]['alpha']; l1, h1 = cert[i]['dalpha']
    if not (lo < a < hi and l1 < da < h1): bad += 1; print('OUTSIDE', i, t, o, a, da, lo, hi, l1, h1)
    worst['alpha'] = min(worst['alpha'], min(a-lo, hi-a)/(hi-lo)); worst['dalpha'] = min(worst['dalpha'], min(da-l1, h1-da)/(h1-l1))
    # sharper: |tau(omega)-taubar(t)| <= E/16 and |tau'(omega)-slope| <= rho/16
    tb = tau[i]+t*(tau[i+1]-tau[i]); sl = (tau[i+1]-tau[i])/(om[i+1]-om[i]); T = o/a; T1 = (a-o*da)/a**2
    rt = max(rt, abs(T-tb)/(cert[i]['E']/16)); rr = max(rr, abs(T1-sl)/(cert[i]['rho']/16)); tight.append((abs(T1-sl)/(cert[i]['rho']/16), i))
print('points outside the enclosures:', bad, 'of', len(pts))
print('smallest relative distance to the end points of the enclosures: alpha %.4f, alpha\' %.4f' % (worst['alpha'], worst['dalpha']))
print('max |tau-taubar|/(E/16) = %.4f,  max |tau\'-slope|/(rho/16) = %.4f' % (rt, rr))
al = [sol[o][0] for o in real]; print('alpha strictly decreasing in omega on the %d points:' % len(real), all(x > y for x, y in zip(al, al[1:])), ' alpha\' range [%.5f, %.5f]' % (min(sol[o][1] for o in real), max(sol[o][1] for o in real)))
# finite-difference check of alpha' of the reference solver
o1 = [1.2, 1.2+1e-4, 1.2-1e-4]; r = branch(o1); print('reference alpha\'(1.2): linearised %.9f, central difference %.9f' % (r[0][1], (r[1][0]-r[2][0])/2e-4))
