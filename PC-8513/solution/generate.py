"""Independent simple-graph enumeration by adjoining a vertex of minimum degree."""
import argparse
import gzip
from itertools import combinations
from pathlib import Path
import pynauty
from graphs import bits, graph6


def nauty_graph(g):
    return pynauty.Graph(len(g), adjacency_dict={v: list(bits(row)) for v, row in enumerate(g)})


def relabel(g, order):
    """Use the given permutation explicitly. Equal rows then imply isomorphism."""
    assert sorted(order) == list(range(len(g)))
    new = [0] * len(g)
    inverse = {old: new for new, old in enumerate(order)}
    for i, old in enumerate(order):
        for neighbor in bits(g[old]):
            new[i] |= 1 << inverse[neighbor]
    return tuple(new)


def canonical(g):
    return relabel(g, pynauty.canon_label(nauty_graph(g)))


def extend(g):
    n = len(g)
    degrees = [r.bit_count() for r in g]
    for k in range(min(n, 4) + 1):
        if any(d < k-1 for d in degrees):
            continue
        forced = [u for u,d in enumerate(degrees) if d < k]
        optional = [u for u,d in enumerate(degrees) if k <= d < 4]
        if len(forced) > k:
            continue
        for extra in combinations(optional, k-len(forced)):
            neighbors = forced + list(extra)
            rows = list(g)
            for u in neighbors:
                rows[u] |= 1 << n
            rows.append(sum(1 << u for u in neighbors))
            yield tuple(rows)


def generate(limit, out):
    out.mkdir(parents=True, exist_ok=True)
    parents = {()}
    for n in range(1, limit+1):
        current = {canonical(child) for g in parents for child in extend(g)}
        with gzip.open(out / f"own-{n}.g6.gz", "wb") as handle:
            for rep in sorted(graph6(rep) for rep in current):
                handle.write(rep + b"\n")
        print(n, len(current), flush=True)
        parents = current


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    generate(args.limit,args.out)
