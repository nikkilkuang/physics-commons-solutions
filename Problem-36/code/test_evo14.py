"""check of evo14.py: the staged search's LM engine with the switch per pair, started at converged minima of the semi-ghost landscape (semi_minima.py), must stay there: its value (log J + violation, coarse exploration grid) has to agree with the
value of semi.py; with the limit off for all pairs the value has to fall, with the limit on for all pairs it has to rise.       CUDA_VISIBLE_DEVICES=g python test_evo14.py SEMI.npz"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, evo14, gen, lm_engine3 as le
from evo14 import *
z = np.load(sys.argv[1]); x, p, v = z['x'], z['phi'], z['viol']; o = [i for i in np.argsort(p) if v[i] < 3e-3]; sel = []; D = gen.desc(x)
for i in o:
    if not sel or gen.ddist(D[i], D[sel]).min() > 0.1: sel.append(i)
    if len(sel) == 24: break
E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); st = evo14.make_step(E); B = 96; P = evo5.Pool(E, B); n = len(sel)
items = [(x[i], dict(gh=1, tr=[], k=0), 0) for i in sel]; P.load(list(range(3 * n)), items * 3); P.con[n:2 * n] = 0.0; P.con[2 * n:3 * n] = 1.0
for k in range(30): P.dispatch(st); F = P.collect()
print('semi.py value | evolution engine: limit between small coils, no limit, all limits'); 
for a, i in enumerate(sel): print('%.3f | %.3f  %.3f  %.3f' % (p[i], F[a], F[n + a], F[2 * n + a]))
