"""Use the unrestricted local length, area and D-distance bounds before interpolation."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
import gzip
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx

from ambient import bounds
from check_four import check_centers, true_dist
from critical_three_cover import read, write
from hermitian_local_cover import OUT, charts, name
from hermitian_local_space import model


DIR = OUT / "pruned"


@lru_cache(4)
def centers(i, j):
    c = model(i, j)
    return check_centers(c, c.marks)


def direct_test(c, bank, marks, lo, hi):
    for k, m in enumerate(marks):
        rad = arb(5)/8 if c.marks[k]["dual"] else arb(19)/32
        if true_dist(c, lo, hi, m) < rad:
            return ["D", k]
    lower = []
    for s, row in enumerate(bank):
        l, h = c.enclose(row, c.factors(s, lo, hi, 0))
        pos = int(np.argmin(h[:, 0]))
        if h[pos, 0] < (73/64 if s < 2 else (17/16)**2):
            return ["short", s, pos]
        low = min(float(l[:, 0].min()), 3. if s < 2 else 4.)
        lower.append(low)
        if s < 2 and arb(low) > arb("1.4523"):
            return ["long", s]
        if s == 1 and min(lower) > 0 and arb(lower[0])*arb(lower[1]) > arb(199)/100:
            return ["product"]
    if min(lower[2:]) > (21/16)**2:
        return ["area"]
    return None


def classify(i, j, head, lo, hi, depth):
    c = model(i, j)
    low, _ = c.lower_metrics(lo, hi)
    packet = c.packet((lo+hi)/2, False, 2., 3., lower_pair=low)
    bank = [(lab, abs(lab), bounds(scale), wt, None) for lab, wt, _, _, scale, _ in packet]
    marks = centers(i, j)
    stack = [("", lo, hi)]
    ok = []
    while stack:
        key, a, b = stack.pop()
        decision = direct_test(c, bank, marks, a, b)
        if decision:
            ok.append([key, *decision])
            continue
        if len(key) == depth:
            return None
        for bit, (x, y) in enumerate(c.split(a, b)):
            stack.append((key+str(bit), x, y))
    return dict(head=head, box=[lo.tolist(),hi.tolist()], exits=ok)


def run(indices, depth, limit):
    ctx.prec = 140
    DIR.mkdir(exist_ok=True)
    for i, j in charts(indices):
        tic = perf_counter()
        path = DIR / (name(i,j)+".json.gz")
        if path.exists() and not limit:
            continue
        manifest = read(OUT/(name(i,j)+".json.gz"))
        jobs = [(k,np.array(l),np.array(h)) for k,kind,*d in manifest["rows"]
                if kind == "patch" for l,h in [d]]
        if limit and len(jobs)>limit:
            jobs = [jobs[k] for k in np.linspace(0,len(jobs)-1,limit,dtype=int)]
        records, live = [], []
        for head, a, b in jobs:
            cert = classify(i, j, head, a, b, depth)
            if cert is None:
                live.append(head)
            else:
                records.append(cert)
        tally = Counter(e[1] for v in records for e in v["exits"])
        if not limit:
            write(path, dict(i=i,j=j,depth=depth,closed=records,live=live,tally=dict(tally)))
        print(i,j,len(records),len(jobs),dict(tally),round(perf_counter()-tic,2),flush=True)


if __name__ == "__main__":
    p = ArgumentParser()
    p.add_argument("indices", nargs="+", type=int)
    p.add_argument("--depth", type=int, default=4)
    p.add_argument("--limit", type=int, default=0)
    a = p.parse_args()
    run(a.indices, a.depth, a.limit)
