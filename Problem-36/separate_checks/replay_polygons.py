"""Evaluator: last sub-stage only (check.py polygons + restore), from the recorded smooth end point of runs/finish_t/p_0.npz.
usage: python -I replay_polygons.py SANDBOX P0_NPZ OUTDIR"""
import os, sys, json, time
sb, p0, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
sys.path.insert(0, os.path.join(sb, 'code'))
import numpy as np
z = np.load(p0, allow_pickle=False)
a = json.load(open(os.path.join(sb, 'repro', 'last_stage.json')))
print('recorded start xs == repro/last_stage.json x0:', bool(np.array_equal(z['xs'], np.array(a['x0']))), '| cfg', str(z['cfg']), '| J smooth %.16e, Je %.16e' % (float(z['J']), float(z['Je'])), flush=True)
import finish, polish7 as p7, coilbase as cb
finish.CFG.update(json.loads(str(z['cfg'])))
t = time.time()
y, Je, ok = finish.polygons(p7.Polisher(poly=True), np.array(z['x']))
print('polygons of check.py: J %.16e, strictly feasible %s, %.0f s' % (Je, ok, time.time() - t), flush=True)
print('difference to the recorded exact end xe: %.3e (max abs)' % np.abs(y - z['xe']).max(), flush=True)
cb.save_coils(os.path.join(out, 'coils.json'), y[:396].reshape(4, 3, 33), np.r_[1.0, y[396:]])
u = np.array(json.load(open(os.path.join(out, 'coils.json')))['coils']); v = np.array(json.load(open(os.path.join(sb, 'submission', 'coils.json')))['coils'])
print('largest coefficient difference to the submission: %.3e m' % np.abs(u - v).max(), flush=True)
