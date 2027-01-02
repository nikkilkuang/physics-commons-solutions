"""Predict every biclique occurrence in the 33-edge marked archive from tiny seeds."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import subprocess

from edge_profile_count import inventory
from finite_reference import DATA, biclique, components, decode, induced, isomorphic


def invariant(g):
    degree = [row.bit_count() for row in g]
    return tuple(sorted((degree[v], tuple(sorted(degree[u] for u in range(len(g)) if row >> u & 1)),
                         sum((row & g[u]).bit_count() for u in range(len(g)) if row >> u & 1))
                        for v, row in enumerate(g)))


class Representatives:
    def __init__(self):
        self.by_key = defaultdict(list)
        self.graphs = []

    def identify(self, graph, add=False):
        bucket = self.by_key[invariant(graph)]
        for index in bucket:
            if isomorphic(self.graphs[index], graph):
                return index
        if not add:
            raise ValueError(f'Unpredicted graph with adjacency {graph}')
        index = len(self.graphs)
        bucket.append(index)
        self.graphs.append(graph)
        return index


def seeds(degrees):
    """Within each interchangeable group of future vertices use a prefix as neighbors."""
    n = len(degrees)
    reps = Representatives()
    def visit(v, rows):
        if v == n:
            assert tuple(row.bit_count() for row in rows) == degrees
            reps.identify(rows, add=True)
            return
        wanted = degrees[v] - rows[v].bit_count()
        if wanted < 0 or wanted > n-1-v:
            return
        groups = defaultdict(list)
        for u in range(v+1,n):
            if rows[u].bit_count() < degrees[u]:
                groups[degrees[u],rows[u]].append(u)
        choices = tuple(groups.values())
        def select(at, left, mask):
            if at == len(choices):
                if left:
                    return
                child = list(rows)
                child[v] |= mask
                for u in range(v+1,n):
                    if mask >> u & 1:
                        child[u] |= 1 << v
                    if degrees[u] - child[u].bit_count() > n-2-v:
                        return
                visit(v+1,tuple(child))
                return
            group = choices[at]
            select(at+1,left,mask)
            for used,u in enumerate(group,1):
                if used > left:
                    break
                mask |= 1 << u
                select(at+1,left-used,mask)
        select(0,wanted,0)
    visit(0,(0,)*n)
    return reps


def adjacency(n, edges):
    rows = [0]*n
    for a,b in edges:
        assert 0 <= a < b < n
        rows[a] |= 1 << b
        rows[b] |= 1 << a
    return tuple(rows)


def edge(a,b):
    return (a,b) if a < b else (b,a)


def expand(g, kind, target):
    """Choose actual edges and unordered pairs of neighbors in the residual graph."""
    n = len(g)
    edges = frozenset((a,b) for a,b in combinations(range(n),2) if g[a] >> b & 1)

    def adjacent(n, edges, u, v, origin):
        if n == target:
            yield origin, adjacency(n, edges)
            return
        if n+1 == target:
            yield 4, adjacency(n+1, edges | {(u,n),(v,n)})
        for cut, other in ((u,v),(v,u)):
            # Either assignment of the two other neighbors gives isomorphic children.
            moved = max(x for x in range(n) if x != other and edge(x,cut) in edges)
            child = (edges - {edge(cut,moved)}) | {(moved,n),(cut,n),(other,n)}
            yield from adjacent(n+1,child,cut,n,origin)

    if kind == 'D':
        x,y = (i for i,row in enumerate(g) if row.bit_count()==2)
        pairs = {(i,j) for i in (x,y) for j in (n,n+1)} | {(n,n+1)}
        yield from adjacent(n+2,edges | pairs,n,n+1,3)
        return
    if n >= target-1:
        for a,b in sorted(edges):
            child = edges - {(a,b)}
            if n == target:
                yield 0, adjacency(n,child)
            else:
                yield 1, adjacency(n+1,child | {(a,n),(b,n)})
    if n == target:
        return
    for v,row in enumerate(g):
        neighbors = [u for u in range(n) if row >> u & 1]
        assert len(neighbors) == 4
        for single in neighbors[1:]:
            moved = set(neighbors) - {neighbors[0],single}
            child = (edges - {edge(v,u) for u in moved}) | {(u,n) for u in moved} | {(v,n)}
            yield from adjacent(n+1,child,v,n,2)


def extract(g):
    copies = [vs for vs in components(g) if len(vs)==8 and biclique(induced(g,vs))]
    assert len(copies)==1
    return induced(g,[v for v in range(len(g)) if v not in copies[0]])


def predicted(geng):
    reps = Representatives()
    marked = Counter()
    counts = {}
    for kind in ('Q','D'):
        for n in range(5,10 if kind=='Q' else 8):
            degrees = (4,)*n if kind=='Q' else (2,2)+(4,)*(n-2)
            found = seeds(degrees)
            m = sum(degrees)//2
            expected = inventory(n,m).get(f'{degrees.count(2)},0,{degrees.count(4)}',0)
            assert len(found.graphs) == expected
            if geng:
                raw = subprocess.check_output([geng,'-qd2D4',str(n),f'{m}:{m}'])
                observed = [decode(s.decode()) for s in raw.splitlines()]
                ids = [found.identify(h) for h in observed if sorted(v.bit_count() for v in h)==list(degrees)]
                assert sorted(ids)==list(range(expected))
            counts[f'{kind}{n}']=expected
            for g in found.graphs:
                special = kind=='Q' and biclique(g)
                partial = Counter((reps.identify(h,add=True),origin) for origin,h in expand(g,kind,9))
                if special:
                    doubled = tuple(g) + tuple(v << 8 for v in g)
                    physical = Counter((reps.identify(extract(h)),origin) for origin,h in expand(doubled,'Q',17))
                    assert physical == partial + partial
                for (i,origin),number in partial.items():
                    marked[kind,n+8,origin,i] += number * (2 if special else 1)
    assert len(reps.graphs) == sum(inventory(9,17).values())
    return reps,marked,counts


def origin(kind,n,g):
    if kind=='Q' and n==17:
        return 0
    vertices = [v for v,row in enumerate(g) if row.bit_count()==2]
    if vertices:
        pair = [i for i in range(len(g)) if g[vertices[0]] >> i & 1]
        return 4 if g[pair[0]] >> pair[1] & 1 else 1
    return 3 if kind=='D' else 2


def run(folder, only_predict, geng):
    reps,marked,seeds_by_kind = predicted(geng)
    if not only_predict:
        ordinary = Counter()
        for path in sorted(folder.glob('[QD]-*.json')):
            row = json.loads(path.read_bytes())
            for record in row['exceptions']:
                h = extract(decode(record['graph6']))
                k,n = row['kind'],row['n']
                ordinary[k,n,origin(k,n,h),reps.identify(h)] += 1
        assert ordinary==marked, (ordinary-marked,marked-ordinary)
    per_case = Counter()
    by_origin = Counter()
    for (kind,n,o,i),mult in marked.items():
        by_origin[o]+=mult
        per_case[i]+=mult
    return dict(prediction_only=only_predict,seeds=seeds_by_kind,
                companion_classes=len(reps.graphs),exceptional_presentations=sum(marked.values()),
                by_origin=dict(sorted(by_origin.items())),
                multiplicity_histogram=dict(sorted(Counter(per_case.values()).items())))


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('--residues',type=Path,default=DATA/'deficit-two/residues')
    p.add_argument('--predict-only',action='store_true')
    p.add_argument('--geng',type=Path)
    p.add_argument('--report',type=Path)
    a=p.parse_args()
    if not __debug__:
        p.error('Run with assertions enabled.')
    result=run(a.residues,a.predict_only,a.geng)
    print(json.dumps(result),flush=True)
    if a.report:
        a.report.write_text(json.dumps(result,indent=2)+'\n')
