"""Projective simplex domains for the remaining high-contact local-minimum faces."""
from argparse import ArgumentParser
from functools import lru_cache
from itertools import combinations, product
import json

import numpy as np
import sympy as sp
from flint import arb, arb_mat

from ambient import bounds, chol
from cone_marks import canonical, chart
from contact_cover import universe
from contact_sections import FOLDER, face_of, present
from ewald import compound

OUT = FOLDER / "local"


def prepare(threshold):
    OUT.mkdir(exist_ok=True)
    records = json.loads((FOLDER/"local_masks_10.json").read_text())
    groups = {}
    for collection in records:
        name = collection["vertex"]
        lines = chart(name)[3]
        for row in collection["decisions"]:
            if row["lines"] < threshold or row["kind"] != "open":
                continue
            vectors = lines[[i for i in range(len(lines)) if row["mask"] >> i & 1]]
            try:
                key, basis = present(vectors)
            except AssertionError:
                basis = next(vectors[list(ids)].T for ids in combinations(range(len(vectors)), 5)
                             if abs(round(np.linalg.det(vectors[list(ids)]))) == 1)
                inverse = np.rint(np.linalg.inv(basis)).astype(np.int64)
                key = tuple(sorted(canonical(v) for v in vectors @ inverse.T))
            b = sp.Matrix(basis)
            assert abs(b.det()) == 1
            changed = sp.Matrix(vectors) * b.inv().T
            assert key == tuple(sorted(canonical(v) for v in np.array(changed, np.int64)))
            groups.setdefault(key, []).append(dict(vertex=name, mask=row["mask"], basis=basis.tolist()))
    raw, matrices, types = universe()
    result = []
    for key, refs in sorted(groups.items(), key=lambda z: (-len(z[0]), z[0])):
        ids = face_of(key, raw)
        a = raw[ids].astype(np.int64)
        dim = sp.Matrix(a[1:]-a[0]).rank()
        cells = []
        for ix in combinations(range(len(ids)), dim+1):
            dif = a[list(ix[1:])]-a[ix[0]]
            if sp.Matrix(dif).rank() == dim:
                cells.append(list(ix))
        assert max(abs(4*matrices[ids]-np.rint(4*matrices[ids])).ravel()) == 0
        result.append(dict(lines=len(key), vectors=key, presentations=refs, dimension=dim,
                           ids=ids.tolist(), matrices4=np.rint(4*matrices[ids]).astype(int).tolist(),
                           types=types[ids].tolist(), simplices=cells))
    dest = OUT/f"domain_{threshold}.json"
    dest.write_text(json.dumps(result, separators=(",", ":"))+"\n")
    print([(r["lines"], r["dimension"], len(r["simplices"])) for r in result], flush=True)


def ball_matrix(array):
    return arb_mat([[arb(float(v)) for v in row] for row in np.asarray(array)])


def mix(vertices, coords):
    out = vertices[0]
    for alpha, vertex in zip(coords, vertices[1:], strict=True):
        out = (1-alpha)*out + alpha*vertex
    return out


def center_and_corners(vertices, low, high):
    corners = [mix(vertices, t) for t in product(*zip(low, high))]
    center = mix(vertices, [(a+b)/2 for a,b in zip(low, high)])
    return center, corners


def realfloats(a):
    return np.array([[float(v.mid()) for v in row] for row in a.tolist()])


def normalized(v):
    return v/v.det().root(5)


def signs(lo, hi, vertices, centers):
    _, corners = center_and_corners(vertices, lo, hi)
    for idx, (c, ci, radius) in enumerate(centers):
        kk = 25+5*radius**2
        if all((ci*v).trace()*(c*v.inv()).trace()<kk for v in corners):
            return ["center", idx]
    base = mix(vertices, [(a+b)/2 for a,b in zip(lo, hi)])
    tangent = base.inv()*base.det().root(5)/5
    top = max((tangent*v).trace().upper() for v in corners)
    if top*arb("1.4523") < 1:
        return ["systole"]
    return None


if __name__ == "__main__":
    p=ArgumentParser();p.add_argument("threshold", type=int);prepare(p.parse_args().threshold)
