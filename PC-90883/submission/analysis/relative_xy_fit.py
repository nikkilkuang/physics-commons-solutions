"""Ablation 'positions only relative to the leading track': the final program with the transverse positions of the tracks as they stand in the file (relative to the leading track), instead of the absolute positions that features.py derives
from r . t = 0. To be used with vertex=false: then neither vertex fits nor resolutions are used, and each track has only its distance from the point of closest approach of the leading track.
The K_S candidates stay (their flight of more than 0.5 mm hardly depends on the choice of the origin).   python relative_xy_fit.py CODE_FOLDER fit_seed-arguments..."""
import os, runpy, sys
code = sys.argv[1]; sys.path.insert(0, code)
import numpy as np
import features
whole, X, Y, OK = features.load, features.TRK.index('x'), features.TRK.index('y'), features.TRK.index('xy_ok')

def load(*a, **k):
    out = whole(*a, **k); t, n = out['trk'], out['nt'].astype(np.int64); first = np.cumsum(n) - n; lead = np.repeat(first, n)          # row of the leading track for every track
    for i in (X, Y): t[:, i] -= t[lead, i].copy()
    t[:, OK] = 1; print(f'positions relative to the leading track: {len(t)} tracks, median distance {1e4 * np.median(np.hypot(t[:, X], t[:, Y])):.0f} micrometres', flush=True); return out

if __name__ == '__main__':
    features.load = load; sys.argv = ['fit_seed.py', *sys.argv[2:]]
    runpy.run_path(os.path.join(code, 'fit_seed.py'), run_name='__main__')
