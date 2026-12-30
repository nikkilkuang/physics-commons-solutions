"""lambda(m,s) of Proposition 7.2 from the full nonlinear finite-element solution, compared with the balancing formula.
Usage: lambda_test.py CONFIG m s order hhole grading maxh [tol].   CONFIG = two, square, octa.
Prints L = lambda * int<Theta_a,T_a>dv / (B M_*) (this is c_* lambda) divided by 16 pi D, against s - s^-2 and -gamma/(A D)."""
import sys, time, math, json
t = time.time()
from static_fem import *
name = sys.argv[1]; m, s = float(sys.argv[2]), float(sys.argv[3]); order = int(sys.argv[4]); hh, gr, mh = map(float, sys.argv[5:8]); tol = float(sys.argv[8]) if len(sys.argv) > 8 else 1e-8
bg = Background(name, m, s); P = Problem(bg, order=order, hhole=hh, grading=gr, maxh=mh)
print(f'{name} m={m:g} s={s} order={order} ne={P.ne} ndof={P.ndof} D={bg.D:.4f} R={bg.R:.4f} mu/2={bg.mu/2:.2e} rho0={bg.rho0:.2e} half distance={bg.dmin/2:.3f} setup {time.time()-t:.1f}s', flush=True)
h = P.newton(tol=tol, chord=True); d = P.diagnostics(); L = {a: P.lam[a]*d[f'ThT{a}']/(bg.B*bg.M) for a in P.keys}; u16 = 16*math.pi*bg.D
out = dict(config=name, m=m, s=s, order=order, ne=P.ne, ndof=P.ndof, L=[L[a]/u16 for a in P.keys], leading=s - s**-2, gamma_form=-bg.gamma/bg.A/bg.D, cstar=[d[f'ThT{a}']/(bg.B*bg.M) for a in P.keys], u_max=d['u_max'],
           area=[d[f'area{a}']/(16*math.pi*bg.M**2) for a in P.keys], W=d['W_L2'], its=len(h), last=h[-1], time=time.time()-t)
print('   RESULT ' + json.dumps({k: (round(v, 6) if isinstance(v, float) and abs(v) > 1e-3 else [round(x, 6) for x in v] if isinstance(v, list) else v) for k, v in out.items()}), flush=True)
