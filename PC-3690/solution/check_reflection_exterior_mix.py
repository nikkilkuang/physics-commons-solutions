"""Select and check positive combinations of physical and geometric reflection inequalities."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx, fmpq_mat
from scipy.optimize import linprog

from check_deep_reflection_values import (
    EDGES, GRID, NAMES, OUT, PAIRS, UNIT, basis, centers, exact_extrema, inputs,
    lower, minor2, proposals, rational, tensors, upper, vertices,
)


def geometric_rows(chart, lo, hi):
    b, h, packet = proposals(chart, lo, hi)
    inv = np.linalg.inv(h)
    cosh = (arb(3) / (10 * arb(2).sqrt())).cosh()
    center_threshold = lower(UNIT * (6 + (arb(119) / 25) / cosh))
    qfloor = [lower(UNIT * (arb(q) / d) / cosh) for q,d in ((79,64),(159,128))]
    area_floor = lower(UNIT * (arb(151) / 128)**2 / cosh)
    rows = []
    nearest = sorted(centers(chart).items(), key=lambda item:
                     np.trace(np.linalg.solve(item[1][0], h)) + np.trace(inv @ item[1][0]))[:12]
    for label, (_, mats) in nearest:
        rows.append((['center', int(label[0]), list(label[1])], mats, [center_threshold] * 2))
    root = arb(4).root(5)
    for side, (metric, bank) in enumerate(packet):
        transform = b if side == 0 else 2 * b.inv().transpose()
        factor = 1 / root if side == 0 else root / 4
        for rank, (labels, _) in enumerate(bank, 1):
            slot = 2 * (rank - 1) + side
            exterior = transform if rank == 1 else minor2(transform)
            physical_metric = metric if rank == 1 else np.asarray([
                [metric[i,a]*metric[j,d]-metric[i,d]*metric[j,a] for a,d in PAIRS]
                for i,j in PAIRS])
            norms = ((labels @ physical_metric) * labels).sum(axis=1)
            for selected in np.argsort(norms, kind='stable')[:10]:
                z = labels[selected]
                y = exterior * fmpq_mat([[int(val)] for val in z])
                mats = [None] * 4
                mats[slot] = upper(UNIT * factor**rank) * (y * y.transpose())
                threshold = qfloor if rank == 1 else [area_floor] * 2
                rows.append((['length' if rank==1 else 'area', side, z.tolist()], mats, threshold))
    return rows


def numeric_columns(lo, hi, pivots, rows):
    """Corner evaluations for proposing feasible multipliers. Acceptance uses FLINT."""
    diags = []
    for piv in np.asarray(pivots, dtype=float):
        inv = 1 / piv
        diags.append(np.r_[piv, inv, [piv[i]*piv[j] for i,j in PAIRS],
                           [inv[i]*inv[j] for i,j in PAIRS]])
    diag = np.asarray(diags)
    matrices = []
    for slot, n in enumerate((5,5,10,10)):
        matrices.append(np.array([np.zeros((n,n)) if m[slot] is None else
                                  np.asarray(m[slot].tolist(), float) / UNIT for _,m,_ in rows]))
    ind = tuple(np.asarray(EDGES).T)
    result = []
    for endpoint in product(*zip(lo[5:], hi[5:], strict=True)):
        n = np.eye(5)
        n[ind] = endpoint
        v = np.linalg.inv(n).T
        def wedge(a):
            u,w = np.array(PAIRS).T
            return a[np.ix_(u,u)]*a[np.ix_(w,w)]-a[np.ix_(u,w)]*a[np.ix_(w,u)]
        coeff = np.concatenate([np.einsum('ij,rjk,ik->ri', t, m, t, optimize=True)
                                for t,m in zip((n,v,wedge(n),wedge(v)), matrices, strict=True)], axis=1)
        result.append(diag @ coeff.T)
    return np.concatenate(result)


def find_weights(slack, return_mixture=False):
    """Propose nonnegative weights for a separating inequality with variable constraint rows."""
    scales = np.maximum(.02, np.abs(slack).max(axis=0))
    normalized = slack / scales
    samples = {int(i) for i in np.argmin(normalized, axis=0)} | {int(i) for i in np.argmax(normalized, axis=0)}
    n = slack.shape[1]
    for _ in range(40):
        use = sorted(samples)
        solve = linprog(np.r_[np.zeros(n),1.], A_ub=np.c_[normalized[use],-np.ones(len(use))],
                        b_ub=np.zeros(len(use)), A_eq=[np.r_[np.ones(n),0.]], b_eq=[1.],
                        bounds=[(0.,1.)]*n+[(None,None)], method='highs')
        if not solve.success:
            return None
        w = np.maximum(solve.x[:-1], 0.)
        values = normalized @ w
        if values.max() < -1e-8:
            w /= scales
            return np.rint(w / w.max() * 2**20).astype(np.int64)
        if solve.fun > -1e-8:
            if return_mixture:
                dual = np.maximum(-solve.ineqlin.marginals, 0.)
                assert abs(dual.sum()-1.)<1e-6
                return {i: float(w/dual.sum()) for i,w in zip(use,dual,strict=True) if w>1e-12}
            return None
        nxt = int(values.argmax())
        if nxt in samples:
            return None
        samples.add(nxt)
    return None


def mixed_test(chart,lo,hi):
    piv = vertices(lo,hi)
    if not piv:
        return 'determinant', []
    mats, constants, _ = tensors(chart,lo,hi)
    levels = [arb('68.831070127')+arb(10773)/80000, arb('26.231529092')+arb(4023)/80000]
    geo = geometric_rows(chart, lo, hi)
    rows = geo + [([n],mats[n],[constants[n]-upper(UNIT * b)] * 2)
                  for n,b in zip(NAMES, levels, strict=True)]
    corners = numeric_columns(lo,hi,piv,rows)
    passed = {}
    for k,name in enumerate(NAMES):
        subset = list(range(len(geo))) + [len(geo)+k]
        thresholds = [rows[i][2][k] for i in subset]
        slack = corners[:,subset] - np.asarray(thresholds) / UNIT
        w = find_weights(slack)
        if w is None:
            continue
        mix = [None]*4
        intercept = 0
        witnesses = []
        for i,t,weight in zip(subset,thresholds,w,strict=True):
            if not weight:
                continue
            weight = int(weight)
            witnesses.append([rows[i][0],weight])
            intercept += t*weight
            for slot,a in enumerate(rows[i][1]):
                if a is not None:
                    term = fmpq_mat(a) * weight
                    mix[slot] = term if mix[slot] is None else mix[slot]+term
        maximum = exact_extrema(lo,hi,{'mix':mix})['mix']
        diff = intercept*GRID-maximum
        if diff>0:
            passed[name] = dict(weights=witnesses,positive_integer_gap=diff)
    return ('mixed' if len(passed)==len(NAMES) else 'open'), passed


def main():
    p=ArgumentParser()
    p.add_argument('--indices',type=int,nargs='*')
    p.add_argument('--pilot',type=int,default=0)
    p.add_argument('--depth',type=int,default=0)
    a=p.parse_args();ctx.prec=148
    boxes=inputs();ids=list(range(len(boxes))) if a.indices is None else a.indices
    if a.pilot:ids=np.linspace(0,len(boxes)-1,a.pilot,dtype=int).tolist()
    save=OUT/'mixtures';save.mkdir(parents=True,exist_ok=True)
    for idx in ids:
        chart,gen,src,signature,row,lo,hi=boxes[idx]
        path=save/f'box_{idx:03d}.json'
        doc=json.loads(path.read_text()) if path.exists() else {}
        if not doc or ('open' in doc['counts'] and doc['depth']<a.depth):
            leaves=[]; splits={}
            def visit(key,l,h):
                kind,detail=mixed_test(chart,l,h)
                if kind!='open' or len(key)>=a.depth:
                    leaves.append([key,kind,detail]);return
                span=np.r_[(h[:5]-l[:5])/l[:5],h[5:]-l[5:]]
                axis=int(np.argmax(span));mid=float((h[axis]+l[axis])/2)
                assert l[axis]<mid<h[axis]
                splits[key]=[axis,mid]
                high=h.copy();high[axis]=mid;low=l.copy();low[axis]=mid
                visit(key+'0',l,high);visit(key+'1',low,h)
            visit('',lo,hi)
            doc=dict(chart=chart,generation=gen,file=src,row=row,source_sha256=signature,
                     depth=a.depth,splits=splits,leaves=leaves,counts=dict(Counter(q[1] for q in leaves)))
            tmp=path.with_suffix('.new');tmp.write_text(json.dumps(doc,separators=(',',':'))+'\n');tmp.replace(path)
        print(idx,chart,doc['counts'],flush=True)


if __name__=='__main__':main()
