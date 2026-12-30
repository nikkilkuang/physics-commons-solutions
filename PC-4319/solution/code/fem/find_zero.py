"""Numerical example of Theorem 1.2: finds s with lambda(m,s) = 0 (mean over the holes in the octant) by the secant method.
Usage: find_zero.py CONFIG m s0 s1 order hhole grading maxh
Checks at the final s, all of which vanish for an exact solution of the Einstein equation:
 - lambda for each hole separately (the mean is zero by construction, the differences measure the discretisation error);
 - the L2 norm of the gauge field W = div_{gt} g;
 - the identity A_c + sum_a A_a/(4m) = 3 int_M N dmu_h, which is the integral of Delta_h N = -3N (surface gravities 1, 1/(4m)).
   It is not imposed anywhere in the method.
The areas of the holes are compared with 16 pi m^2, the value for a Schwarzschild black hole of mass m."""
import sys, time, math, json
t = time.time()
from static_fem import *
name = sys.argv[1]; m = float(sys.argv[2]); s0, s1 = float(sys.argv[3]), float(sys.argv[4]); order = int(sys.argv[5]); hh, gr, mh = map(float, sys.argv[6:9])
def run(s):
    bg = Background(name, m, s); P = Problem(bg, order=order, hhole=hh, grading=gr, maxh=mh); h = P.newton(tol=1e-9, chord=True, verbose=False); d = P.diagnostics()
    L = [P.lam[a]*d[f'ThT{a}']/(bg.B*bg.M)/(16*math.pi*bg.D) for a in P.keys]
    n = len(bg.cfg.p); Ah = [d[f'area{a}'] for a in bg.cfg.oct]; lhs = d['area_c'] + n*sum(Ah)/len(Ah)/(4*m); d['smarr'] = lhs/(3*d['vol']) - 1
    print(f'   s={s:.6f}  ne={P.ne}  c_* lambda/(16 pi D) = {[round(float(v), 6) for v in L]}  gamma formula {-bg.gamma/bg.A/bg.D:+.5f}  iterations {len(h)}  identity defect {d["smarr"]:+.1e}  time {time.time()-t:.0f}s', flush=True); return P, bg, d, L
mean = lambda v: sum(v)/len(v)
print(f'{name} m={m:g} order={order} hhole={hh} grading={gr} maxh={mh}', flush=True); _, _, _, La = run(s0); P, bg, d, Lb = run(s1); a, b, fa, fb = s0, s1, mean(La), mean(Lb)
for _ in range(3):
    c = b - fb*(b - a)/(fb - fa); a, fa = b, fb; P, bg, d, L = run(c); b, fb = c, mean(L)
    if abs(fb) < 2e-4: break
print('   RESULT ' + json.dumps(dict(config=name, m=m, order=order, ne=P.ne, ndof=P.ndof, s_m=round(b, 6), L=[round(v, 6) for v in L], W_L2=d['W_L2'], u_max=d['u_max'], N_volume=d['vol'], identity_defect=d['smarr'],
      hole_areas_over_16pi_m2=[round(d[f'area{k}']/(16*math.pi*m*m), 6) for k in bg.cfg.oct], cosm_area_over_4pi=round(d['area_c']/(4*math.pi), 6), R=bg.R, D=bg.D, time=round(time.time()-t))), flush=True)
