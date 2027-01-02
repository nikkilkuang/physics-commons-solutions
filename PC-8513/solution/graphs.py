"""Simple graphs as tuples of integer neighbor masks and exact coloring polynomials."""
from functools import lru_cache
from itertools import combinations
from math import comb
from flint import fmpz_poly

X = fmpz_poly([0, 1])


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def graph(n, edges):
    rows = [0] * n
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n and u != v):
            raise ValueError("edges must have two distinct vertices in range")
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return tuple(rows)


def edges(g):
    return [(v, w) for v, row in enumerate(g) for w in bits(row >> (v + 1) << (v + 1))]


def complete(n):
    return graph(n, combinations(range(n), 2))


def biclique(m, n):
    return graph(m + n, ((i, m + j) for i in range(m) for j in range(n)))


def graph6(g):
    n = len(g)
    if n <= 62:
        codes = [n + 63]
    elif n <= 258047:
        codes = [126] + [63 + ((n >> shift) & 63) for shift in (12, 6, 0)]
    elif n < 1 << 36:
        codes = [126, 126] + [63 + ((n >> shift) & 63) for shift in (30, 24, 18, 12, 6, 0)]
    else:
        raise ValueError("graph order outside graph6 format")
    word = length = 0
    for v in range(1, n):
        for u in range(v):
            word = 2 * word + ((g[v] >> u) & 1)
            length += 1
            if length == 6:
                codes.append(63 + word)
                word = length = 0
    if length:
        codes.append(63 + (word << (6 - length)))
    return bytes(codes)


def from_graph6(code):
    data = code.strip()
    if not data or any(value < 63 or value > 126 for value in data):
        raise ValueError("invalid graph6 data")
    n = data[0] - 63
    start = 1
    if n == 63:
        long_header = data[1:2] == b"~"
        start = 8 if long_header else 4
        if len(data) < start:
            raise ValueError("truncated graph6 header")
        n = 0
        for value in data[2 if long_header else 1:start]:
            n = (n << 6) + value - 63
        if n < (258048 if long_header else 63):
            raise ValueError("noncanonical graph6 header")
    if len(data) != start + (n * (n - 1) // 2 + 5) // 6:
        raise ValueError("invalid graph6 length")
    rows = [0] * n
    pos = 0
    for v in range(1, n):
        for u in range(v):
            if (data[start + pos // 6] - 63) & (32 >> (pos % 6)):
                rows[u] |= 1 << v
                rows[v] |= 1 << u
            pos += 1
    return tuple(rows)


def remove_vertex(g, v):
    low = (1 << v) - 1
    return tuple((row & low) | ((row >> 1) & ~low)
                 for u, row in enumerate(g) if u != v)


def identify(g, vertices):
    """Identify an independent nonempty vertex set and remove duplicate edges."""
    rep = vertices[0]
    rows = list(g)
    merged = 0
    for i in vertices:
        merged |= g[i]
    rows[rep] = merged
    for i in bits(merged):
        rows[i] |= 1 << rep
    result = tuple(rows)
    for v in sorted(vertices[1:], reverse=True):
        result = remove_vertex(result, v)
    return result


@lru_cache(maxsize=200_000)
def polynomial(g):
    """Inclusion-exclusion on the colors seen by one deleted vertex."""
    if not g:
        return fmpz_poly([1])
    v = min(range(len(g)), key=lambda u: g[u].bit_count())
    neighbors = list(bits(g[v]))
    sub = remove_vertex(g, v)
    result = (X - len(neighbors)) * polynomial(sub)
    for size in range(2, len(neighbors) + 1):
        for subset in combinations(neighbors, size):
            mask = sum(1 << u for u in subset)
            if any(g[u] & mask for u in subset):
                continue
            reduced = tuple(u - (u > v) for u in subset)
            term = polynomial(identify(sub, reduced))
            result = result - term if size % 2 else result + term
    return result


def partition_polynomial(g):
    """Independent check. Count partitions into k nonempty independent sets."""
    counts = [0] * (1 + len(g))
    classes = []
    def visit(v):
        if v == len(g):
            counts[len(classes)] += 1
            return
        for i, block in enumerate(classes):
            if not block & g[v]:
                classes[i] ^= 1 << v
                visit(v + 1)
                classes[i] ^= 1 << v
        classes.append(1 << v)
        visit(v + 1)
        classes.pop()
    visit(0)
    return from_falling(counts)


def from_falling(counts):
    result = fmpz_poly([])
    factor = fmpz_poly([1])
    for k, value in enumerate(counts):
        result += value * factor
        factor *= X - k
    return result


def biclique_polynomial(m, n):
    stirling = [1]
    for _ in range(m):
        values = [0] * (len(stirling) + 1)
        for k, s in enumerate(stirling):
            values[k] += k * s
            values[k + 1] += s
        stirling = values
    return from_falling([s * (X-k)**n for k, s in enumerate(stirling)])
