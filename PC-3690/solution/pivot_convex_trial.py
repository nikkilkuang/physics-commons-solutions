"""Numerical feasibility of simultaneous trace inequalities on marked rank-five boxes."""
import argparse
import ctypes
import json
from itertools import combinations, product
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.optimize import linprog

from pivot_ball_trial import vertices
from pivot_chart import OUT


TRI = np.tril_indices(5)
SCALE = np.where(TRI[0] == TRI[1], 1., 2.)
AXES = list(combinations(range(5), 2))
ROOT = OUT.parents[2]
BOX_FOLDER = OUT / '14_0_0_least'


def flatten(m):
    return m[..., TRI[0], TRI[1]]


def expand(z):
    m = np.zeros(z.shape[:-1] + (5, 5))
    m[..., TRI[0], TRI[1]] = z
    m[..., TRI[1], TRI[0]] = z
    return m


def products(v):
    return v[:, TRI[0]] * v[:, TRI[1]] * SCALE


class Oracle:
    def __init__(self, folder):
        self.lib = ctypes.CDLL(str(ROOT / '.build/pivot/convex_api.so'))
        arr = np.ctypeslib.ndpointer(dtype=np.float64, flags='C_CONTIGUOUS')
        self.lib.setup_trial.argtypes = [ctypes.c_char_p]
        self.lib.tangent_trial.argtypes = [arr, arr, ctypes.c_int, arr]
        self.lib.center_trial.argtypes = [arr, arr]
        self.lib.setup_trial(str(folder).encode())
        lines = (folder / 'input.txt').read_text().splitlines()
        sh, nc, nk, npb, ncen, ns = map(int, lines[0].split())
        assert sh == 10 and ns == 0
        start = 3 + sh + nc + nk
        data = np.array([list(map(float, a.split())) for a in lines[start:start + npb]])
        self.vectors = [data[data[:, 0] == s, 2:] for s in (0, 1)]
        self.length = [products(v) for v in self.vectors]
        self.i, self.j = np.nonzero(np.abs(self.vectors[0] @ self.vectors[1].T) == 2)
        centers = np.array([list(map(float, a.split())) for a in lines[start + npb:]])
        assert len(centers) == ncen
        self.centers = (flatten(centers.reshape(-1, 2, 5, 5)) * SCALE).reshape(-1, 30)
        self.planes = []
        short = np.array([x for x in product((-1, 0, 1), repeat=5) if next((v for v in x if v), 0) == 1])
        seen = set()
        for a, b in combinations(short, 2):
            w = np.array([a[i]*b[j] - a[j]*b[i] for i,j in AXES])
            if w @ w > 6 or np.gcd.reduce(np.abs(w)) != 1:
                continue
            key = tuple(w * np.sign(next(v for v in w if v)))
            if key not in seen:
                self.planes.append((a, b))
                seen.add(key)
        u, v = np.array(self.planes).transpose(1, 0, 2)
        self.uu, self.vv = products(u), products(v)
        self.uv = ((u[:,TRI[0]] * v[:,TRI[1]] + u[:,TRI[1]] * v[:,TRI[0]]) / 2) * SCALE

    def support(self, coord, g, reversed):
        result = np.empty((2, 31))
        self.lib.tangent_trial(coord, g, int(reversed), result)
        return result

    def common(self, coord, g, qfloor, area):
        rows, bounds = [], []
        def add(r, ref):
            rows.extend(r)
            bounds.extend(np.broadcast_to(ref, (len(r),)))
        aux = np.empty((10,30))
        n = self.lib.center_trial(coord, aux)
        centers = np.vstack((self.centers, aux[:n]))
        add(centers[np.argsort(centers @ g)[:15]], 10.76)
        halves = g.reshape(2, 15)
        lens = [r @ x for r,x in zip(self.length, halves)]
        for side, l in enumerate(lens):
            ids = np.argsort(l)[:15]
            r = np.zeros((len(ids), 2, 15));r[:,side] = self.length[side][ids]
            add(r.reshape(-1,30), qfloor)
            gu,gv,gc = self.uu @ halves[side], self.vv @ halves[side], self.uv @ halves[side]
            a = np.sqrt(gu*gv-gc**2)
            ids = np.argsort(a)[:22]
            r = np.zeros((len(ids), 2, 15))
            r[:,side] = (gv[ids,None]*self.uu[ids]+gu[ids,None]*self.vv[ids]-2*gc[ids,None]*self.uv[ids])/(2*a[ids,None])
            add(r.reshape(-1,30), area)
        ix = np.argsort(lens[0][self.i]*lens[1][self.j])[:22]
        i, j = self.i[ix], self.j[ix]
        lam = np.sqrt(lens[0][i]/lens[1][j])
        add(np.column_stack((self.length[0][i]/lam[:,None], self.length[1][j]*lam[:,None])), 4.09033749999)
        return np.array(rows), np.array(bounds)


def box_data(lo, hi):
    p, n, inv = vertices(lo, hi, AXES)
    assert len(p)
    parts = []
    for m, t in ((n, p), (inv, 1/p)):
        row = m[:,:,TRI[0]] * m[:,:,TRI[1]]
        parts.append(t @ row)
    atoms = np.concatenate(parts, axis=-1).reshape(-1, 30)
    coord = (lo + hi)/2
    for i in range(4, -1, -1):
        coord[i] = np.clip(coord[i]/np.prod(coord[:5]), lo[i], hi[i])
    n0 = np.eye(5); n0[np.triu_indices(5,1)] = coord[5:]
    g = n0.T @ np.diag(coord[:5]) @ n0
    return np.ascontiguousarray(atoms), coord, np.r_[flatten(g), flatten(np.linalg.inv(g))]


def probe(oracle, lo, hi, objective, inverse, limit):
    atoms, c, g = box_data(lo, hi)
    floor = (79/64, 159/128)[objective]
    R, b = oracle.common(c, g, floor, max(151/128, np.sqrt(lo[0]*lo[1])))
    norm = np.maximum(.07, .08*b)
    R = R/norm[:,None];b = b/norm
    selected = [0, len(atoms)//2, len(atoms)-1]
    extras = 0
    upper = 1.e20
    for step in range(limit):
        z = oracle.support(c, g, inverse)[objective]
        scale = (1., .4)[objective]
        if step == 0 or (z[0] - z[1:] @ g) > 1.e-7:
            R = np.vstack((R, z[1:]/scale)); b = np.r_[b, z[0]/scale]
            extras += 1
        m = len(b)
        sub = atoms[selected] @ R.T - b
        lp = linprog(np.r_[np.zeros(m),1.], A_ub=np.column_stack((sub,-np.ones(len(selected)))),
                     b_ub=np.zeros(len(selected)), A_eq=np.r_[np.ones(m),0.][None,:],
                     b_eq=[1.], bounds=[(0,None)]*m+[(None,None)], method='highs')
        assert lp.success, lp.message
        w = np.maximum(0.,lp.x[:-1]);w /= w.sum()
        t = w @ R; cap = w @ b
        scores = atoms @ t - cap
        best = int(scores.argmax())
        upper = float(scores[best])
        if upper < -1.e-7:
            return dict(pass_test=True, steps=step+1, vertices=len(selected), supports=extras, margin=-upper)
        mixture = np.maximum(0., -lp.ineqlin.marginals)
        g = np.ascontiguousarray((mixture/mixture.sum()) @ atoms[selected])
        if best not in selected:
            selected.append(best)
        elif (oracle.support(c,g,inverse)[objective] @ np.r_[1.,-g]) < 1.e-7:
            return dict(pass_test=False, steps=step+1, vertices=len(selected), supports=extras, margin=-upper)
    return dict(pass_test=False, steps=limit, vertices=len(selected), supports=extras, margin=-upper)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('input',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--per-depth',type=int,default=8);p.add_argument('--limit',type=int,default=60)
    a = p.parse_args()
    oracle = Oracle(BOX_FOLDER); boxes = np.loadtxt(a.input,ndmin=2)
    with a.output.open('w') as out:
        for depth in np.unique(boxes[:,0]):
            subset = boxes[boxes[:,0] == depth]
            for k in np.linspace(0,len(subset)-1,min(len(subset),a.per_depth),dtype=int):
                lo,hi = subset[k,1:].reshape(2,15)
                for inv,objective in product((0,1), repeat=2):
                    tick=perf_counter()
                    answer=probe(oracle,lo,hi,objective,inv,a.limit)
                    answer.update(depth=int(depth), index=int(k), inverse=inv, objective=objective, seconds=perf_counter()-tick)
                    print(json.dumps(answer),file=out,flush=True)
