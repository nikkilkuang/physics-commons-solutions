"""Verify the integral type of every marked mirror and the comparison constants."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import gcd
from pathlib import Path
import json

from flint import arb, ctx, fmpz_mat
import numpy as np

from audit_reflection_ledger import rank_one
from embed_convex_heat import generate
from pivot_chart import OUT
from reflection_heat_input import TABLE, checked_constants


def bezout(a, b):
    d, e, s, t, x, y = a, b, 1, 0, 0, 1
    while e:
        q = d // e
        d, e, s, t, x, y = e, d-q*e, x, y, s-q*x, t-q*y
    if d < 0:
        return -d, -s, -t
    return d, s, t


@lru_cache(None)
def basis_for_covector(entries):
    row = list(entries)
    p = np.eye(5, dtype=np.int64)
    # Unimodular column operations sending the row to (0,0,0,0,1).
    for j in range(4):
        a, b = row[j], row[4]
        if a == b == 0:
            continue
        d, s, t = bezout(a, b)
        assert a*s+b*t == d
        c, x = p[:,j].copy(), p[:,4].copy()
        p[:,j] = (b//d)*c-(a//d)*x
        p[:,4] = s*c+t*x
        row[j], row[4] = 0, d
    assert row == [0, 0, 0, 0, 1]
    assert np.array_equal(np.array(entries)@p, row)
    m = fmpz_mat(p.tolist())
    assert abs(m.det()) == 1
    return p, np.array(m.inv(integer=True).tolist(), dtype=np.int64)


def integral_pairs():
    source = OUT/'14_0_0_least/input.txt'
    with source.open() as f:
        axes, cut, klein, n, _, _ = map(int, f.readline().split())
        assert axes == 10
        for j in range(2+axes+cut+klein):
            next(f)
        pairs = [[], []]
        for j in range(n):
            side, _, *u = f.readline().split()
            v = list(map(int, u))
            assert len(v) == 5 and gcd(*v) == 1
            pairs[int(side)].append(v)
    assert max(abs(x) for side in pairs for v in side for x in v) < 8
    target = np.array(rank_one()['reflection'], dtype=np.int64)
    count = largest = 0
    i5 = np.eye(5, dtype=np.int64)
    for vv in pairs[1]:
        v = np.array(vv)
        p, pinv = basis_for_covector(tuple(vv))
        for uu in pairs[0]:
            u = np.array(uu)
            a = int(v@u)
            if abs(a) != 2:
                continue
            u = u * (a//2)
            w = (pinv@u)[:4]
            j = next(i for i, k in enumerate(w) if k % 2)
            k = p[:,:4].copy()
            k[:,[j,3]] = k[:,[3,j]]
            w = w.copy()
            w[[j,3]] = w[[3,j]]
            # An integral primitive representative of the nonzero residue of w.
            k[:,3] += k[:,:3]@(w[:3] % 2)
            h = u-k[:,3]
            assert np.all(h % 2 == 0)
            x = h//2
            cols = np.column_stack((k[:,:3],x,x+k[:,3]))
            assert abs(fmpz_mat(cols.tolist()).det()) == 1
            r = i5-np.outer(u,v)
            assert np.array_equal(r@cols,cols@target)
            count += 1
            largest = max(largest,int(np.max(np.abs(cols))))
    return dict(probes=list(map(len,pairs)),pairing_two=count,max_coefficient=largest,
                input_sha256=sha256(source.read_bytes()).hexdigest())


def scalar():
    packet = OUT/'10_0_13_all_heatonly300/tube_300/packets.txt'
    geometry = packet.with_name('input.txt')
    with packet.open() as f:
        _, third, wilson = f.readline().split()
    with geometry.open() as f:
        fields = f.readline().split()
    assert len(fields) == 7 and int(fields[5]) == 0
    radius = F(3,10)
    base = list(map(F.from_float,checked_constants()))
    correction = [m*radius**4/24 for m in (399,149)]
    used = [F.from_float(float(t)) for t in (third,wilson)]
    assert all(b-u>c for b,u,c in zip(base,used,correction))
    r = arb(3)/10
    ch = (r/arb(2).sqrt()).cosh()
    trace = arb(float(fields[-1]))
    assert 6+(arb(119)/25)/ch > trace
    assert arb(39)/32/ch > arb(19)/16
    assert arb(151)/128/ch.sqrt() > arb(3).sqrt()*19/32 > 1
    # Arithmetic encoding of the strict mirror inequality and its sign.
    factor = F.from_float(float('4.09033749999'))
    assert factor < 4*(1+radius**2/4+radius**4/96)
    return dict(table_directory=TABLE.name,header_sha256=sha256(generate(TABLE).encode()).hexdigest(),
                correction=list(map(str,correction)),stored=list(map(str,used)),
                surplus_downward=[str(b-u-c) for b,u,c in zip(base,used,correction)],
                trace_threshold=fields[-1],mirror_factor=str(factor))


if __name__=='__main__':
    ctx.prec=180
    result = dict(involutions=integral_pairs(),scalar=scalar())
    path=OUT/'radius300_input_checks/reflection_transfer.json'
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,separators=(',',':')))
