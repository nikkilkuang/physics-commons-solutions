"""Change of the pattern of empty bins at fixed coarse-grained profile (used by swapstat.py).
B_l has a strong curvature in the local average of the weight (one bin more or less costs .01 to .03 at p = 800), but depends little on where within a few bins the weight sits. So a pattern is judged fairly only if the occupied bins near a changed one take over its weight."""
import numpy as np
def change(h, d, A, B, w=8):
    """h: values f_0..f_{p/2}; A: empty bins to refill, B: occupied bins to empty (all beyond the contact bin). The occupied bins are then multiplied by S[h]/S[new], S = mean over +-w bins (reflected at pi), except the first four bins at contact; a refilled bin starts from the mean of the occupied bins within +-w"""
    half = len(h)-1; g = h.copy(); o = np.flatnonzero(h > 0)
    for a in A: c = o[(abs(o-a) <= w) & (o >= d+4)]; g[a] = h[c].mean() if len(c) else h[o].mean()
    g[np.asarray(B, int)] = 0; a0 = d+4
    def S(x): y = x[a0:]; y = np.r_[y, y[-2:-w-2:-1]]; y = np.r_[y[:w][::-1], y]; k = np.ones(2*w+1); return np.convolve(y, k, "valid")[:half+1-a0]
    r = S(h)/np.maximum(S(g), 1e-12); g[a0:] *= np.clip(r, .3, 3); return g
