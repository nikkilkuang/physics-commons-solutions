"""Replay the four single-A5 certificates with direct interval tests on each line."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from math import isqrt
from flint import arb, arb_poly, ctx
import sympy as sp

from ambient import bounds
from check_perfect import alternate_counts
from check_section_functional import interval_poly
from flat_support import DATA
from verify_spectral import A, Functional, PI, scaled


def endpoints(k):
    # If one k-product is z, parameterize its equality case in AM-GM by u.
    d = F(3, 16)
    q = F(21, 16)

    def outside(u):
        return d * (k * u**5 + 5-k)**5 > (5/q)**5 * u**(5*k)

    def bound(u):
        v = F(1)
        assert outside(u) and not outside(v)
        for _ in range(62):
            middle = (u+v)/2
            if outside(middle):
                u = middle
            else:
                v = middle
        return A(d).root(5)**k * A(u)**(k*(5-k))

    return bound(F(1, 16)).lower(), bound(F(16)).upper()


def primitive(counts, b, p):
    # Invert the scalar-multiple relation by Dirichlet convolution.
    total = 0
    for n in range(1, isqrt(int(b/min(counts))) + 1):
        inv = int(sp.mobius(n))
        if p == 2:
            inv = sum(int(sp.mobius(n//m)*sp.mobius(m))*int(m) for m in sp.divisors(n))
        total += inv * counts.get(b/n**2, 0)
    return total


def line_test(fun, s, b, N, intercept, B, hi, lo_arg, hi_arg):
    p = 1 + (s >= 2)
    poly = arb_poly(fun.apol[s])
    ks = [j*j if p == 1 else j for j in range(1, 5)]
    weights = [1, 1, 1, 1] if p == 1 else [1, 3, 4, 7]
    stack = [(bounds(lo_arg)[0], bounds(hi_arg)[1], 0)]
    leaves = 0
    while stack:
        l, h, depth = stack.pop()
        left, right = arb(l), arb(h)
        upper = max((B*left**p).upper(), (B*right**p).upper())/(A(b)*hi) + intercept - B
        value = arb(0)
        if not upper <= 0:
            for multiple, w in zip(ks, weights):
                x0, x1 = p*PI*multiple*left, p*PI*multiple*right
                x = x0.union(x1)
                y = interval_poly(poly, x)
                for a, c in fun.ker[s].items():
                    y += c*scaled(a, bounds(x1)[1] if c > 0 else bounds(x0)[0])
                if y > 0:
                    value += N*w*y.lower()*(-x1).exp()/(multiple*right)**(p-1)
            if not value >= upper:
                if depth >= 46:
                    raise ArithmeticError((fun.obj, s, str(b), l, h, str(value), str(upper)))
                mid = (l+h)/2
                stack.extend([(l, mid, depth+1), (mid, h, depth+1)])
                continue
        leaves += 1
    return leaves


def replay(arg):
    path, vectors_only = arg
    ctx.prec = 170
    info = json.loads(path.read_text())
    chart_side = {'01': 0, '10': 1}[info['reflected']]
    stage = DATA/'perfect_conditional'
    f = Functional(stage/info['coefficients'])
    a = arb(69 if f.obj == 'E3' else 71)/64
    q = arb(21)/16
    assert list(map(float, info['systoles'])) == ([float(a), float(q)] if chart_side == 0 else [float(q), float(a)])
    floors = [a if i == chart_side else q for i in (0, 1)]
    floors += [max(arb(513)/512, arb(3).sqrt()*v/2) for v in floors]
    starts = [bounds(PI*(1+(i >= 2))*x)[0] for i, x in enumerate(floors)]
    signs = f.verify(starts)
    row = json.loads((DATA/'perfect_shells.json').read_text())['A5']
    P = sp.Matrix(row['matrix'])
    assert P.det() == sp.Rational(3, 16)
    if vectors_only:
        from certify import all_vectors
        import numpy as np
        g=P.inv();den=int(sp.ilcm(1,*[v.q for v in g]))
        raw=all_vectors(g*den,16*den)
        mat=np.array(g*den,np.int64)
        assert 25*int(abs(raw).max())**2*int(abs(mat).max())<2**60
        ns,ct=np.unique(((raw@mat)*raw).sum(axis=1),return_counts=True)
        counts=[[{F(int(v),den):int(n) for v,n in zip(ns,ct)}],None]
    else:
        counts = [alternate_counts(P.inv()), alternate_counts(P)]
    value = f.lower
    cells = []
    for s, record in enumerate(info['slots']):
        p = 1+(s >= 2)
        reflected = s%2 != chart_side
        if vectors_only and (reflected or p!=1):continue
        assert record['chart'] == 'A5' and record['mirror'] == reflected
        k, c = (5-p, arb(16)/3) if reflected else (p, arb(1))
        low, high = c*(arb(3)/16).root(5)**k, c/q**k
        el, eh = endpoints(k)
        I = arb(0)
        slope = arb(0)
        shells = set()
        cells_slot = 0
        for label, N, i0, b0 in record['primitive_shells']:
            ref = F(label)
            assert ref not in shells and N == primitive(counts[reflected][p-1], ref, p)
            shells.add(ref)
            # A second proof uses slightly relaxed lines to leave room at a tangency.
            i0, b0 = arb(i0)-arb(1)/(2**20 if vectors_only else 2**30), arb(b0)
            l = max(floors[s], (A(ref)*c*el).root(p).lower())
            h = (A(ref)*c*eh).root(p).upper()
            cells_slot += line_test(f, s, ref, N, i0, b0, high, l, h)
            I += i0
            slope += b0
        cells.append(cells_slot)
        value += max(arb(0), min(I.lower(), (I+slope*(low/high-1)).lower()))
    assert value > arb(68.831070127 if f.obj == 'E3' else 26.231529092)
    return dict(file=path.name, objective=f.obj, chart_side=chart_side, lower=bounds(value)[0],
                signs=[t['leaves'] for t in signs], interval_cells=cells)


if __name__ == '__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--vectors-only',action='store_true');args=ap.parse_args()
    files = sorted((DATA/'perfect_conditional').glob('*A5_A5*_11.json'))
    assert len(files) == 4
    with ProcessPoolExecutor(3) as pool:
        records = list(pool.map(replay, [(f,args.vectors_only) for f in files]))
    assert {(r['objective'],r['chart_side']) for r in records} == {(f,i) for f in ('E3','Wilson') for i in (0,1)}
    (DATA/('perfect_single_vector_review.json' if args.vectors_only else 'perfect_single_review.json')).write_text(json.dumps(records,indent=2)+'\n')
    print(records,flush=True)
