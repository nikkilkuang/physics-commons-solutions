import sys, os, glob
os.environ['CUDA_VISIBLE_DEVICES'] = ''
sys.path.insert(0, 'code')
import numpy as np, coilbase as cb, topo
rows = []
for f in sorted(glob.glob('runs/explore0_*.npz')):
    d = np.load(f)
    o = np.argsort(d['F'])[:8]
    for i in o:
        x = d['x'][i]; c = np.zeros((4, 3, 33)); c[:] = x[:396].reshape(4, 3, 33); cur = np.concatenate([[1], x[396:]])
        ds = topo.describe(c, cur)
        print(os.path.basename(f)[9:-4], '%.3f' % d['F'][i], '%.2e' % d['J'][i], ' '.join('%s=%s' % (k, v) for k, v in ds.items()))
