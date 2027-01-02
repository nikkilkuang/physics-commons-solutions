"""Evaluator's driver for the agent's last stage (same calls as code/replay.py 'finish', CPU JAX).
usage: python -I replay_finish.py SANDBOX OUTDIR
SANDBOX = sandbox copy with code/ and repro/; writes OUTDIR/coils.json and OUTDIR/log.txt"""
import os, sys, json, time
sb, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
sys.path.insert(0, os.path.join(sb, 'code'))
import numpy as np
a = json.load(open(os.path.join(sb, 'repro', 'last_stage.json')))
x = np.array(a['x0'])
import finish, polish7 as p7, coilbase as cb
import jax
print('jax', jax.__version__, jax.devices(), flush=True)
finish.CFG.update(a.get('cfg') or dict(NS=800))
print('cfg', finish.CFG, flush=True)
t = time.time()
x, J, vio, H = finish.smooth(p7.Polisher(poly=False), x)
print('smooth contacts: %d iterations, J %.16e -> %.16e, %.0f s' % (len(H), H[0][0], J, time.time() - t), flush=True)
np.save(os.path.join(out, 'x_smooth.npy'), x)
y, Je, ok = finish.polygons(p7.Polisher(poly=True), x)
print('polygons of check.py: J %.16e, strictly feasible %s, %.0f s' % (Je, ok, time.time() - t), flush=True)
np.save(os.path.join(out, 'y_final.npy'), y)
cb.save_coils(os.path.join(out, 'coils.json'), y[:396].reshape(4, 3, 33), np.r_[1.0, y[396:]])
u = np.array(json.load(open(os.path.join(out, 'coils.json')))['coils'])
v = np.array(json.load(open(os.path.join(sb, 'submission', 'coils.json')))['coils'])
print('largest coefficient difference to the submission: %.3e m' % np.abs(u - v).max(), flush=True)
