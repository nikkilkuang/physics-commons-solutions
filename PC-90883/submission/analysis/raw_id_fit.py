"""Ablation 'raw identification': the final program with the identification as the probabilities p that stand in the file, instead of the logarithms ln(p / (1 - p)) of the likelihood ratios. Everything else unchanged.
A 32-bit p also loses what the last digits of a probability close to 1 say.   python raw_id_fit.py CODE_FOLDER fit_seed-arguments..."""
import os, runpy, sys
code = sys.argv[1]; sys.path.insert(0, code)
import numpy as np
import features
from data import PIDS
whole, at = features.load, [features.TRK.index(k) for k in PIDS]

def load(*a, **k):
    out = whole(*a, **k); t = out['trk']
    for i in at: t[:, i] = 1 / (1 + np.exp(-t[:, i]))
    print('identification as probabilities:', ', '.join(f'{features.TRK[i]} {t[:, i].min():.3g}..{t[:, i].max():.3g}' for i in at[:3]), flush=True); return out

if __name__ == '__main__':
    features.load = load; sys.argv = ['fit_seed.py', *sys.argv[2:]]
    runpy.run_path(os.path.join(code, 'fit_seed.py'), run_name='__main__')
