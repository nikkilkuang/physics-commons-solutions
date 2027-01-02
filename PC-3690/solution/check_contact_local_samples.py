"""Check ambient sign directions at dyadic points by Gauss pairs and incomplete gamma."""
from argparse import ArgumentParser
from pathlib import Path
import json

import numpy as np
import sympy as sp
from flint import arb, ctx
from numba import njit
from kernel_table import FILE as RADIAL_TABLE, phi

from ambient import am, bounds, charges, symm, wedge
from certify import X4, X5, integer_multiple
from check_contact_local_atlas import OUT, get, tree
from check_hermitian_samples import signed_sum
from check_three_directions import enclose, kernels_at
from tail_bounds import split_upper


@njit(cache=True)
def directed_derivatives(table, kind, low, high):
    lo = np.empty(len(low)); hi = np.empty(len(low))
    for i in range(len(low)):
        lo[i] = phi(table,kind,1,high[i],False)
        hi[i] = phi(table,kind,1,low[i],True)
    return lo,hi


def generating(k):
    off = [(i, j) for i in range(5) for j in range(5) if i != j]
    m = sp.zeros(5)
    if k < 20:
        m[off[k]] = 1
    else:
        m[k-20, k-20], m[4, 4] = 1, -1
    return am(m)


def evaluate(vertices, lo, hi, verify, tight):
    matrix = vertices[0]
    for a, b, q in zip(lo, hi, vertices[1:], strict=True):
        t = (sp.Rational(a) + sp.Rational(b))/2
        matrix = (1-t)*matrix + t*q
    base = integer_multiple(matrix)
    h = am(base) / arb(int(base.det())).root(5)
    inv = symm(h.inv())
    totals = [arb(0) for _ in verify]
    moments = [arb(0), arb(0)]
    fine = min(w[2] for w in verify)<.05
    vc, radius = (17, 7.5) if fine else (13, 6)
    table = np.load(RADIAL_TABLE,mmap_mode='r') if fine else None
    for du, m in enumerate((h, inv)):
        bank = charges(m, vc, radius, denominator=1024 if tight else None)
        directions = [generating(j) for _, j, _ in verify]
        ds = [g.transpose()*m + m*g for g in ([-v.transpose() for v in directions] if du else directions)]
        for p, (y, w) in enumerate(bank, 1):
            metrics = ds if p == 1 else [(wedge(m+z)-wedge(m-z))/2 for z in ds]
            low, high = enclose(m if p == 1 else wedge(m), y)
            assert low.min() > 0 and len(w)*int(w.max()) < 2**50
            bins = np.frexp(low)[1]-1
            moments[p-1] += sum(arb(int(w[bins == k].sum()))*arb(2)**(-3*int(k))/6 for k in np.unique(bins))
            radial = {}
            for i, ((o, _, _), D) in enumerate(zip(verify, metrics, strict=True)):
                side = du ^ o
                terms = ([(0, -.25 if side else 1.), (1, 1. if side else -.25)]
                         if p == 1 else [(2+side, 1.)])
                diff = enclose(D, y)
                for kind, coef in terms:
                    if kind not in radial:
                        if fine:
                            radial[kind] = directed_derivatives(table,(1,2,4,5)[kind],low,high)
                        else:
                            a, _ = kernels_at(kind, high)
                            _, b = kernels_at(kind, low)
                            radial[kind] = a[:, 0], b[:, 0]
                    a, b = signed_sum(diff, *radial[kind], w)
                    totals[i] -= arb(coef)*arb(a).union(arb(b))/(6*X4*X5)
    v, a = split_upper(*moments, vc, radius)
    condition = (h.trace()*inv.trace()).sqrt()
    tail = 24*condition*(arb(5)*v/4+a)/(X4*X5)
    results = []
    for (o, j, margin), g in zip(verify, totals, strict=True):
        val = g+arb(0, tail.upper())
        assert abs(val) > arb(margin), (o, j, val, margin)
        results.append([o, j, margin, *bounds(val)])
    return results


def run(section, tight=False):
    domains = get(OUT/"domain_13.json")
    s = domains[section]
    ms = list(map(sp.Matrix, s["matrices4"]))
    checked = []
    for j, cell in enumerate(s["simplices"]):
        src = OUT / "n10_13" / f"{section:03d}_{j:03d}.json.gz"
        r = tree(src, s)
        ex = r["examples"]
        if not ex:
            continue
        select = sorted({0, len(ex)-1, len(ex)//2, *[
            min((i for i,z in enumerate(ex) if any(w[0] == o for w in z[3])),
                key=lambda i: min(w[2] for w in ex[i][3] if w[0] == o))
            for o in (0, 1) if any(w[0] == o for z in ex for w in z[3])]})
        for i in select:
            key, lo, hi, directions = ex[i]
            vals = evaluate([ms[k] for k in cell], lo, hi, directions, tight)
            checked.append(dict(cell=j, key=key, lower=lo, upper=hi, checks=vals,
                                source=r["sha256"]))
    suffix = '_tight' if tight else ''
    (OUT/f"samples_{section}{suffix}.json").write_text(json.dumps(checked, separators=(",", ":"))+"\n")
    print(section, len(checked), sum(len(v["checks"]) for v in checked), flush=True)


if __name__ == "__main__":
    p = ArgumentParser()
    p.add_argument("sections", nargs="+", type=int)
    p.add_argument("--tight", action="store_true")
    ctx.prec = 152
    args = p.parse_args()
    for section in args.sections:
        run(section, args.tight)
