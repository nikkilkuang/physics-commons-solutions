"""pool of all passed designs of the scans (runs/ss_*/pass.npz) that were not followed yet: skel_deep.py OUTDIR FMAX     -> OUTDIR/pool.npz (x, F, src, kind)
Designs that look the same (descriptor distance below 0.05) are represented by the one with the lowest value; the others are listed in OUTDIR/pool.npz as `skip` and not followed later either.
Designs with a ring around the machine axis are left out since 14:00 UTC on 1 Jan: the closings of their lowest minima end at log J above -22.33 (runs/th_calib/semi_close_ring.npz), seven of eight above -20.7 (RINGS=1: followed all the same)."""
import os, sys, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, gather
d, fmax = sys.argv[1], float(sys.argv[2]); old = set()
for f in glob.glob('/workspace/runs/%s_k*/pool.npz' % os.environ.get('SM', 'sm')):
    if os.path.dirname(f) != os.path.abspath(d): z = np.load(f); old |= set(z['src'].tolist()) | (set(z['skip'].tolist()) if 'skip' in z.files else set())
X, F, S, K = [], [], [], []
for f in sorted(glob.glob('/workspace/runs/%s_skel*/pass.npz' % os.environ.get('SS', 'ss')) + glob.glob('/workspace/runs/%s_hop*/pass.npz' % os.environ.get('SS', 'ss')) + glob.glob('/workspace/runs/%s_cross*/pass.npz' % os.environ.get('SS', 'ss')) + glob.glob('/workspace/runs/%s_mix*/pass.npz' % os.environ.get('SS', 'ss'))):
    z = np.load(f); k = [i for i in range(len(z['F'])) if z['F'][i] < fmax and z['src'][i] not in old]; X.append(z['x'][k]); F.append(z['F'][k]); S.append(z['src'][k]); K.append(z['kind'][k])
X, F, S, K = (np.concatenate(v) for v in (X, F, S, K)); m = np.array([bool(os.environ.get('RINGS')) or '0,1' not in a and '0,2' not in a for a in (gather.label(X) if len(X) else [])], bool); nr = int((~m).sum()); X, F, S, K = X[m], F[m], S[m], K[m]; o = np.argsort(F); X, F, S, K = X[o], F[o], S[o], K[o]; D = gen.desc(X); R, skip = [], []
for a in range(len(F)):
    if R and gen.ddist(D[a], D[R]).min() < 0.05: skip.append(a)
    else: R.append(a)
os.makedirs(d, exist_ok=True); np.savez(d + '/pool.npz', x=X[R], F=F[R], src=S[R], kind=K[R], skip=S[skip]); print(nr, 'designs with rings left out;', len(F), 'designs,', len(R), 'different ones, best', np.round(F[R][:5], 2))
