"""Exact rank-five polytopes for the comparison at large systole product."""
from functools import lru_cache
from itertools import combinations, permutations, product

from flint import fmpq as Q, fmpq_mat


PAIRS = tuple(combinations(range(5), 2))
SIGNS = [s + (1,) for s in product((-1, 1), repeat=4)]
FACETS = tuple(tuple(-s[i] * s[j] for i, j in PAIRS) for s in SIGNS)
IDENTITY = fmpq_mat([[int(i == j) for j in range(5)] for i in range(5)])
ROOT = fmpq_mat([[int(i == j) if i < 5 else -1 for j in range(5)] for i in range(6)])
TRIPLES = fmpq_mat([[Q(1 if j in subset else -1, 2) for j in range(6)]
                     for subset in combinations(range(6), 3) if 0 in subset]) * ROOT


def diagonal(x):
    return fmpq_mat([[t if i == j else 0 for j in range(len(x))] for i, t in enumerate(x)])


def full_d(x):
    matrix = fmpq_mat(IDENTITY)
    for (i, j), z in zip(PAIRS, x):
        matrix[i, j] = matrix[j, i] = z
    return matrix


def sign_classes():
    index = {pair: j for j, pair in enumerate(PAIRS)}
    actions = [tuple(index[tuple(sorted((p[i], p[j])))] for i, j in PAIRS)
               for p in permutations(range(5))]
    remaining = set(product((-1, 1), repeat=10))
    representatives = []
    while remaining:
        u = min(remaining)
        orbit = {tuple(u[k] * s[i] * s[j] for (i, j), k in zip(PAIRS, order))
                 for order in actions for s in SIGNS}
        assert orbit <= remaining
        representatives.append((u, len(orbit)))
        remaining.difference_update(orbit)
    assert sum(n for _, n in representatives) == 1024
    return representatives


def d_vertices():
    vertices = set()
    for s in SIGNS:
        vertices.add(tuple(Q(s[i] * s[j], 4) for i, j in PAIRS))
        for active in combinations(range(5), 3):
            vertices.add(tuple(Q(s[i] * s[j], 2) if i in active and j in active else Q(0)
                               for i, j in PAIRS))
    assert len(vertices) == 56
    return tuple(sorted(vertices))


def extension_vertices():
    ans = [[Q(2, 3)] * 6, [Q(1, 4)] + [Q(3, 4)] * 5]
    for k in range(2, 6):
        ans.append([Q(1, 2)] * k + [Q(8-k, 2*(6-k))] * (6-k))
    return tuple(map(tuple, ans))


class DPoly:
    def __init__(self, vertices, active):
        self.vertices = vertices
        self.active = active

    @classmethod
    def initial(cls):
        vertices = d_vertices()
        active = tuple(sum(1 << j for j, row in enumerate(FACETS)
                           if sum(x*c for x, c in zip(v, row)) == Q(1, 2)) for v in vertices)
        return cls(vertices, active)

    def clip(self, axis, edge, side):
        # The smallest face containing an old pair is obtained by keeping
        # every tight inequality common to the two vertices.
        delta = [side * (v[axis] - edge) for v in self.vertices]
        if all(z <= 0 for z in delta):
            return self
        mask = 1 << max(16, max(self.active).bit_length())
        out = {v: f | (mask if z == 0 else 0) for v, f, z in zip(self.vertices, self.active, delta)
               if z <= 0}
        outside = [j for j, z in enumerate(delta) if z > 0]
        for i, z in enumerate(delta):
            if z >= 0:
                continue
            for j in outside:
                common = self.active[i] & self.active[j]
                if common.bit_count() < 9:
                    continue
                if any(k != i and k != j and (f & common) == common for k, f in enumerate(self.active)):
                    continue
                t = z / (z - delta[j])
                v = tuple(a + t * (b-a) for a, b in zip(self.vertices[i], self.vertices[j]))
                assert v[axis] == edge and v not in out
                out[v] = common | mask
        assert out
        return DPoly(tuple(out), tuple(out.values()))


def halves(simplex, i, j):
    assert 0 <= i < len(simplex) and 0 <= j < len(simplex) and i != j
    mid = tuple((a+b)/2 for a, b in zip(simplex[i], simplex[j]))
    l = list(simplex)
    r = list(simplex)
    l[i] = r[j] = mid
    return tuple(l), tuple(r)


@lru_cache(maxsize=16000)
def physical(chart, m, d):
    total = sum(d)
    if chart == 'D':
        A = full_d(m) * (1 + total) + diagonal(d) - IDENTITY * total
    else:
        S = ROOT.transpose() * diagonal(m) * ROOT
        C = TRIPLES.transpose() * diagonal(d) * TRIPLES / 2
        A = S * (1 + total) + C - ROOT.transpose() * ROOT * (Q(3, 4)*total)
    return A


@lru_cache(maxsize=16)
def centers(chart):
    if chart == 'D':
        return tuple([(IDENTITY, Q(9, 16))] +
                     [(full_d(v), Q(1, 2) if sum(x != 0 for x in v) == 10 else Q(9, 16))
                      for v in d_vertices()])
    vertices = extension_vertices()
    return tuple((ROOT.transpose()*diagonal(vertices[i])*ROOT, Q(9, 16) if i == 5 else Q(1, 2))
                 for i in (0, 1, 5))


def bases(chart):
    if chart == 'D':
        B = fmpq_mat([[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[-1,-1,-1,-1,2]])
    else:
        E = fmpq_mat([[3,0,0,0,2],[0,3,0,0,2],[0,0,3,0,-1],[0,0,0,3,-1],[0,0,0,0,-1],[-3,-3,-3,-3,-1]])/3
        B = ROOT.transpose()*E
    assert abs(B.det()) == 2
    return B.inv().transpose(), B


class Section:
    def __init__(self, chart, index, p):
        self.chart = chart
        if chart == 'D':
            pattern = sign_classes()[index][0]
            self.mod = DPoly.initial()
            for i, sign in enumerate(pattern):
                self.mod = self.mod.clip(i, Q(0), -sign)
            self.m = self.mod.vertices
            n = 5
        else:
            assert chart == 'Aext' and index == -1
            self.mod = None
            self.m = extension_vertices()
            n = 10
        step = n*(2-p)/p
        self.d = (tuple([Q(0)]*n),) + tuple(tuple(step if k == j else Q(0) for k in range(n)) for j in range(n))

    def children(self, split):
        kind, i, value = split
        if kind == 'coordinate':
            edge = Q(value)
            left = self.mod.clip(i, edge, 1)
            right = self.mod.clip(i, edge, -1)
            return [(left, left.vertices, self.d), (right, right.vertices, self.d)]
        if kind == 'm':
            assert self.mod is None
            return [(None, v, self.d) for v in halves(self.m, i, value)]
        assert kind == 'd'
        return [(self.mod, self.m, v) for v in halves(self.d, i, value)]

    @classmethod
    def from_child(cls, chart, child):
        obj = object.__new__(cls)
        obj.chart = chart
        obj.mod, obj.m, obj.d = child
        return obj
