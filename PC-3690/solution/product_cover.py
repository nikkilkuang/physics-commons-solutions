"""Propose finite convexity certificates for the two rank-five product charts."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from flint import fmpq as Q

from product_geometry import Section, bases, centers, physical


CAP = Q(11313, 8000)
DATA = Path(__file__).parent / 'data'


def array(m):
    return np.array(m.tolist(), dtype=float)


class Bounds:
    def __init__(self, chart, floor):
        self.chart = chart
        self.p = float(floor)
        self.high = float(CAP)
        self.low = self.p/self.high
        self.min_det = 4/self.high**5
        self.max_det = 4/self.low**5
        self.rows = []
        self.axes = []
        self.centers = []
        euclidean = np.eye(5) if chart == 'D' else np.eye(5)+np.ones((5, 5))
        for s, (frame, ref) in enumerate(zip(bases(chart), (euclidean, np.linalg.inv(euclidean)))):
            coords = np.array([w for w in product(range(-3, 4), repeat=5) if any(w) and next(z for z in w if z)>0])
            probes = coords @ array(frame).T
            take = np.einsum('bi,ij,bj->b', probes, ref, probes) < (3.7 if s == 0 else 5.1)
            self.axes.append(probes[take])
            kind = 'vector' if s == 0 else 'dual'
            self.rows.extend([[kind, list(map(int, w))] for w in coords[take]])
        self.rows.append(['volume'])
        for i, (C, R) in enumerate(centers(chart)):
            self.centers.append((array(C), float(R)))
            self.rows.append(['away', i])
        if chart == 'D':
            self.rows.append(['shape'])
        self.C = np.stack([c for c, _ in self.centers])
        self.Ci = np.linalg.inv(self.C)
        self.radii = np.array([r for _, r in self.centers])

    @lru_cache(maxsize=16000)
    def ordinate(self, m, d):
        V = array(physical(self.chart, m, d))
        inv = np.linalg.inv(V)
        det = np.linalg.det(V)
        roots, dual = self.axes
        z0 = np.einsum('bi,ij,bj->b', roots, V, roots) - 1
        # The reciprocal quadratic inverse form is concave, so this row is convex.
        z1 = 1/self.p - 1/np.einsum('bi,ij,bj->b', dual, inv, dual)
        a = np.einsum('cij,ji->c', self.Ci, V)
        b = np.einsum('cij,ji->c', self.C, inv)
        away = a-(5+self.radii**2/2)**2/b
        res = np.r_[z0,z1,self.max_det**.2-det**.2,away]
        if self.chart == 'D':
            mu = 4**.2
            res = np.r_[res, self.high*np.trace(V)/mu + mu*np.trace(inv)/self.low - 10.68]
        assert len(res) == len(self.rows) and det > 0
        return V, inv, res

    @staticmethod
    def witness(weights, mat, selectors):
        support = np.flatnonzero(weights > 1.e-12*weights.max())
        y = weights[support]/weights.max()
        ints = np.asarray(np.rint(y*2**33), np.int64)
        nz = np.flatnonzero(ints)
        loss = np.max(ints[nz].astype(float) @ mat[support[nz]])/2**33
        if loss >= -1.e-9:
            return None
        return [[int(v), selectors[support[k]]] for k, v in zip(nz, ints[nz])], float(loss)

    def check(self, section, rounds):
        records = [self.ordinate(m, d) for m in section.m for d in section.d]
        V, inv, raw = (np.stack(w) for w in zip(*records))
        raw = raw.T
        rows = self.rows.copy()
        for it in range(rounds+1):
            maxima = raw.max(axis=1)
            j = int(np.argmin(maxima))
            if maxima[j] < -1.e-8:
                return [[1, rows[j]]], float(maxima[j]), None
            select = np.flatnonzero(raw.min(axis=1)<1.e-9)
            scales = np.maximum(np.max(abs(raw[select]), axis=1), .0001)
            M = raw[select]/scales[:, None]
            LP = linprog(np.r_[np.zeros(len(V)), -1.], A_ub=np.column_stack([-M,np.ones(len(M))]),
                         b_ub=np.zeros(len(M)), A_eq=np.r_[np.ones(len(V)),0.][None], b_eq=[1.],
                         bounds=[(0, None)]*len(V)+[(None,100.)], method='highs')
            if not LP.success:
                return None, LP.message, None
            w = LP.x[:-1]
            if LP.x[-1] < -1.e-9:
                out = self.witness(-LP.ineqlin.marginals/scales,raw[select],[rows[k] for k in select])
                if out is not None:
                    return *out, None
            if it >= rounds:
                return None, float(LP.x[-1]), w
            added = []
            for s, mats, lower in [(0,V,self.min_det),(1,inv,1/self.max_det)]:
                center = w @ mats.reshape(len(mats),-1)
                center = center.reshape(5,5)
                if np.linalg.det(center) < lower*(1-1.e-7):
                    Z = np.linalg.inv(center)
                    ints = np.asarray(np.rint((Z+Z.T)*(2**20)/2), np.int64)
                    Z = ints.astype(float)/2**20
                    z = np.einsum('ij,vji->v',Z,mats)-5*(lower*np.linalg.det(Z))**.2
                    added.append(z)
                    rows.append(['det_lower',s,ints.tolist()])
            if not added:
                return None, float(LP.x[-1]), w
            raw = np.vstack([raw, *added])
        raise AssertionError


def split_cell(section, weights, adaptive):
    m = np.array(section.m, dtype=float)
    d = np.array(section.d, dtype=float)
    dd = ((d[:,None]-d[None,:])**2).sum(axis=2)
    i, j = np.unravel_index(np.argmax(dd),dd.shape)
    dw = dd[i,j]**.5*.72
    if section.mod is None:
        mm = ((m[:,None]-m[None,:])**2).sum(axis=2)
        a,b = np.unravel_index(np.argmax(mm),mm.shape)
        if mm[a,b]**.5*.7 >= dw:
            return ['m',int(a),int(b)]
    else:
        width = np.ptp(m,axis=0)
        k = np.argmax(width)
        if adaptive and weights is not None:
            w = weights.reshape(len(m),len(d)).sum(axis=1)
            variance = np.maximum(0, w @ (m*m) - (w @ m)**2)
            k = np.argmax(.15*width + np.sqrt(variance))
        if width[k] >= dw:
            edge = (min(r[k] for r in section.m)+max(r[k] for r in section.m))/2
            return ['coordinate',int(k),str(edge)]
    return ['d',int(i),int(j)]


def cover(chart, index, p, depth, rounds, adaptive):
    bounds = Bounds(chart,p)
    counts = Counter()
    start = perf_counter()
    def visit(section, level):
        proof, score, w = bounds.check(section, rounds)
        if proof is not None:
            counts['closed'] += 1
            return {'w':proof,'proposal':score}
        if level >= depth:
            counts['open'] += 1
            return {'open':score}
        split = split_cell(section,w,adaptive)
        children = [visit(Section.from_child(chart, v), level+1) for v in section.children(split)]
        return {'split':split,'children':children}
    tree = visit(Section(chart,index,p),0)
    bounds.ordinate.cache_clear()
    return dict(chart=chart,index=index,floor=str(p),cap=str(CAP),depth=depth,rounds=rounds,
                adaptive=adaptive,tree=tree,counts=dict(counts),seconds=perf_counter()-start)


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('chart',choices=['D','Aext'])
    a.add_argument('--index',type=int,nargs='+')
    a.add_argument('--floor',default='49/25')
    a.add_argument('--depth',type=int,default=30)
    a.add_argument('--rounds',type=int,default=6)
    a.add_argument('--adaptive',action='store_true')
    a.add_argument('--out',type=Path,required=True)
    args = a.parse_args()
    args.out.mkdir(exist_ok=True)
    for i in args.index or (range(7) if args.chart=='D' else [-1]):
        z = cover(args.chart,i,Q(args.floor),args.depth,args.rounds,args.adaptive)
        (args.out/f'{args.chart}_{i}.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
        print(args.chart,i,z['counts'],round(z['seconds'],3),flush=True)
