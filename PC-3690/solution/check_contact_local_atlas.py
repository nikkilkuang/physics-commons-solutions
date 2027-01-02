"""Verify the shortest systems, the projective domains and both orientations of each tree."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import gzip
import json

import numpy as np
import sympy as sp
from flint import fmpz_mat

from check_contact_atlas import closed_sets
from cone_marks import canonical, chart
from equal_basis_domain import EDGES, FOLDER as BASIS
from minimal_faces import FOLDER
from ryshkov_vertices import all_facets

OUT = FOLDER / "local"


def rank(a):
    return fmpz_mat(np.asarray(a, dtype=np.int64).tolist()).rank()


def get(p):
    b = p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix == ".gz" else b)


def check_atlas(cutoff, domains):
    decisions = get(FOLDER / "local_masks_10.json")
    references = {}
    for i, s in enumerate(domains):
        if s["lines"] < cutoff:
            continue
        for r in s["presentations"]:
            key = r["vertex"], r["mask"]
            assert key not in references
            references[key] = (i, r["basis"])
    used = set()
    summary = {}
    for group in decisions:
        name = group["vertex"]
        _, autom, _, lines = chart(name)
        edges = all_facets(name)
        forms = np.einsum("vi,kij,vj->kv", lines, edges, lines)
        zero = (forms == 0) @ (1 << np.arange(len(lines)))
        labelled = closed_sets(len(lines), cutoff, zero)
        seen = np.zeros_like(labelled)
        lookup = {canonical(row): k for k, row in enumerate(lines)}
        perm = np.array([[lookup[canonical(g @ v)] for v in lines] for g in autom])
        fixed = np.array([np.all(autom.transpose(0, 2, 1) @ e @ autom == e, axis=(1, 2))
                          for e in edges])
        counts = Counter()
        for row in group["decisions"]:
            mask = row["mask"]
            if mask.bit_count() < cutoff:
                continue
            indices = np.flatnonzero((mask >> np.arange(len(lines))) & 1)
            system = {canonical(x) for x in lines[indices]}
            assert len(system) == row["lines"] == mask.bit_count()
            orbit = np.unique((1 << perm[:, indices]).sum(1))
            assert labelled[orbit].all() and not seen[orbit].any()
            seen[orbit] = True
            method, data = row["kind"], row["witness"]
            counts[method] += 1
            if method == "symmetry":
                g = autom[fixed[(zero & mask) == mask].all(0)]
                twice = (np.trace(g, axis1=1, axis2=2)**2 + np.einsum("nij,nji->n", g, g)).sum()
                assert twice == 2 * len(g) * (data + 1) and 0 <= data <= 3
            elif method == "A4":
                v = np.array(data, dtype=np.int64)
                assert rank(v) == 4 and len(v) == 4
                checks = {canonical(x) for x in v} | {canonical(x-y) for x, y in combinations(v, 2)}
                assert len(checks) == 10 and checks <= system
            elif method == "four_glue":
                v = lines[data]
                assert set(data) <= set(indices) and rank(v) == len(v) == 4
                assert not (v.sum(0) % 2).any()
            else:
                key = name, mask
                assert method == "open" and key in references
                sec, basis = references[key]
                B = sp.Matrix(basis)
                assert abs(B.det()) == 1
                changed = sp.Matrix(lines[indices]) * B.inv().T
                assert sorted(canonical(v) for v in np.array(changed, np.int64)) == [
                    tuple(v) for v in domains[sec]["vectors"]]
                used.add(key)
        assert np.array_equal(labelled, seen)
        summary[name] = dict(labelled=int(seen.sum()), methods=dict(counts))
    assert used == set(references)
    return summary


def check_domain(s):
    known = np.load(BASIS / "vertices.npz")
    ids = known["orbits"]
    types = [z["type"] for z in get(BASIS / "domain.json")["orbits"]]
    v = np.tile(4 * np.eye(5, dtype=np.int64), (len(ids), 1, 1))
    for j, (h, k) in enumerate(EDGES):
        v[:, h, k] = v[:, k, h] = known["points"][:, j]
    charges = np.array(s["vectors"], dtype=np.int64)
    norms = np.einsum("vi,kij,vj->kv", charges, v, charges)
    keep = np.flatnonzero(np.all(norms == 4, axis=1))
    assert keep.tolist() == s["ids"]
    assert v[keep].tolist() == s["matrices4"]
    assert s["types"] == [{"D5": 0, "A5plus2": 1, "A5": -1}[types[ids[i]]] for i in keep]
    points = v[keep].reshape(len(keep), 25)
    dim = rank(points[1:] - points[0])
    assert dim == s["dimension"]
    all_cells = []
    for ids0 in combinations(range(len(keep)), dim+1):
        face = points[list(ids0)]
        if rank(face[1:] - face[0]) == dim:
            all_cells.append(list(ids0))
    assert all_cells == s["simplices"]


def tree(f, s):
    doc = get(f)
    src = f.read_bytes()
    assert s["simplices"][doc["cell"]] == doc["vertices"]
    rows = {v[0]: v[1:] for v in doc["records"]}
    assert len(rows) == len(doc["records"])
    found, models, examples = set(), set(), []
    saddle = None
    saddles_used = set()
    if any(row[0] == "open" for row in rows.values()):
        saddle = get(OUT/f"saddles_{doc['section']}_{doc['cell']}.json")
        assert saddle['sha256'] == sha256(src).hexdigest()
        assert set(saddle['physical']) == {'gauss','plucker'}
        for name, record in saddle['physical'].items():
            assert record['sha256'] == sha256((OUT/f'a5_negative_{name}.json').read_bytes()).hexdigest()
            assert max(record['upper']) < 0
    d = s["dimension"]
    stack = [("", [0.] * d, [1.] * d, {0, 1})]
    while stack:
        key, lo, hi, live = stack.pop()
        assert key not in found and live
        found.add(key)
        kind, *args = rows[key]
        if kind in ("split", "polynomial_split"):
            j, = args
            assert 0 <= j < d
            m = (lo[j] + hi[j]) / 2
            l1, h0 = lo.copy(), hi.copy()
            l1[j], h0[j] = m, m
            stack.extend([(key+"0", lo, h0, live), (key+"1", l1, hi, live)])
        elif kind == "model":
            j, = args
            assert doc["patches"][j][0] == key and j not in models
            models.add(j)
            stack.append((key+"m", lo, hi, live))
        elif kind == "refine":
            stack.append((key+"r", lo, hi, live))
        elif kind == "sign":
            cert, = args
            passed = {o for o, j, g in cert}
            assert len(passed) == len(cert) and passed <= live
            assert all(0 <= j < 24 and g > 0 for o, j, g in cert)
            examples.append([key, lo, hi, cert])
            if live - passed:
                stack.append((key+"s", lo, hi, live-passed))
        elif kind == "open":
            assert saddle is not None and args == [lo,hi,sorted(live)]
            assert np.all(np.array(saddle['lo']) <= lo) and np.all(np.array(saddle['hi']) >= hi)
            assert [key, sorted(live)] in saddle['open_cells']
            saddles_used.add(key)
        else:
            assert kind == "geometry" and args[0] in ("center", "systole")
    if saddle is not None:
        assert len(saddles_used) == len(saddle['open_cells']) and saddles_used == {r[0] for r in saddle['open_cells']}
    assert found == set(rows) and models == set(range(len(doc["patches"])))
    assert Counter(r[0] for r in rows.values()) == doc["tally"]
    return dict(file=f.name, sha256=sha256(src).hexdigest(), tally=doc["tally"],
                patches=len(models), weakest=min((q[2] for v in examples for q in v[3]), default=None),
                examples=examples)


def run(cutoff):
    domains = get(OUT / "domain_13.json")
    atlas = check_atlas(cutoff, domains)
    results = []
    for i, s in enumerate(domains):
        if s["lines"] < cutoff:
            continue
        check_domain(s)
        for j in range(len(s["simplices"])):
            results.append(tree(OUT / "n10_13" / f"{i:03d}_{j:03d}.json.gz", s))
    out = dict(cutoff=cutoff, atlas=atlas, roots=results)
    (OUT / f"joined_{cutoff}.json").write_text(json.dumps(out, separators=(",", ":"))+"\n")
    print(atlas, len(results), sum(v["patches"] for v in results), flush=True)


if __name__ == "__main__":
    p = ArgumentParser()
    p.add_argument("cutoff", choices=(13, 14), type=int)
    run(p.parse_args().cutoff)
