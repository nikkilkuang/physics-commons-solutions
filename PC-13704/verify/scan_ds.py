"""Intersection numbers of the continued DHL contours C_R, C_L in dS (u<0, path l->+iL (phi=-pi)) on a list of (|u|,b).
Usage: python3 scan_ds.py part nparts [edge]   (splits the grid so that parts can run in parallel)"""
import sys, numpy as np
from pl import *
part, nparts = int(sys.argv[1]), int(sys.argv[2])
us = [3., 10., 30., 100., 1000.]
bs = [0.5, 1.5, 3.0, 3.5, 3.7, 4.5, 6.0, 9.0, 15.0]
if len(sys.argv) > 3: us, bs = [1.36, 1.5, 2., 5.], [3.63, 3.8, 5., 9., 20.]       # 'edge': points near the edges of the region of Theorem 3(c), |u|>4/3 and b>=b_c=3.6276
grid = [(u, b) for u in us for b in bs][part::nparts]
def classify(m):
    """name the five saddles in dS: fifth = largest |r_+|; others by time branch (sign Re n) and by Re r_+ (b>bc) or |r_+| (b<bc)."""
    S = list(m.saddles); r = {i: m.horizon(s)*np.sqrt(abs(m.u)) for i, s in enumerate(S)}
    five = max(r, key=lambda i: abs(r[i])); lab = {five: '5'}
    for sgn, tag in ((-1, ''), (1, 'bar')):
        idx = [i for i in r if i != five and np.sign(S[i].real) == sgn]
        if len(idx) != 2: return None
        i, j = idx
        if abs(r[i].real-r[j].real) > 0.02*abs(r[i]-r[j]) and max(abs(r[i].real), abs(r[j].real)) > 0.05 and abs(abs(r[i])-abs(r[j])) < 0.5*max(abs(r[i]), abs(r[j])):
            a, c = (i, j) if r[i].real > r[j].real else (j, i)
        else:
            a, c = (i, j) if abs(r[i]) < abs(r[j]) else (j, i)
        lab[a] = '1'+tag; lab[c] = '2'+tag
    return lab
for (ua, b) in grid:
    m = Model(-ua, b); CR, CL = dhl_contours(ua, b, -PI); lab = classify(m)
    res = {}; stokes = []
    for i, s in enumerate(m.saddles):
        t = thimbles(m, s); nm = lab[i] if lab else f'n={s:.3f}'
        res[nm] = (intersect(CR, t['K']), intersect(CL, t['K']), m.horizon(s)*np.sqrt(ua), m.F(s))
        if any(e[0] in ('saddle', 'maxit') for e in t['Jends']+t['Kends']): stokes.append(nm)
    order = [x for x in ('1', '2', '1bar', '2bar', '5') if x in res] or list(res)
    print(f'u={-ua:8.1f} b={b:5.2f} | ' + ' '.join(f'{x}:({res[x][0]:+d},{res[x][1]:+d})' for x in order) + f' | r1/L={res[order[0]][2]:.3f} r2/L={res[order[1]][2]:.3f} ReF1={res[order[0]][3].real:.3g} ReF2={res[order[1]][3].real:.3g}' + (f'  STOKES:{stokes}' if stokes else ''), flush=True)
