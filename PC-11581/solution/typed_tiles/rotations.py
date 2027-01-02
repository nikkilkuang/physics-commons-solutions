"""Test orientation cuts for every semiregular rotation in a labeled family."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys


def read_families(path):
    with path.open() as stream:
        for header in stream:
            model, order, size, colors, n = map(int,header.split())
            actions = [[bytes(map(int,next(stream).split())) for _ in range(colors)]
                       for _ in range(size)]
            if size >= 3:
                yield n,model,order,actions


def table(p):
    return p + bytes(range(len(p),256))


def inverse(p):
    q = bytearray(len(p))
    for i,j in enumerate(p):
        q[j] = i
    return bytes(q)


def elements(actions, order):
    n = len(actions[0][0])
    identity = bytes(range(n))
    walk = [(identity,)*len(actions)]
    seen = {identity}
    gens = [list(map(table,row)) for row in zip(*actions)]
    for u in walk:
        for g in gens:
            first = u[0].translate(g[0])
            if first not in seen:
                seen.add(first)
                walk.append(tuple(p.translate(h) for p,h in zip(u,g)))
    assert len(walk) == order
    return {u[0]:u for u in walk}


def rotation_blocks(p):
    unseen = set(range(len(p)))
    parts = []
    while unseen:
        x = min(unseen)
        orbit = []
        while x in unseen:
            orbit.append(x)
            unseen.remove(x)
            x = p[x]
        parts.append(orbit)
    return parts


def conjugacy_reps(group, generators):
    unseen = set(group)
    conj = [(inverse(p),table(p)) for p in generators]
    while unseen:
        first = min(unseen)
        orbit = [first]
        unseen.remove(first)
        for a in orbit:
            for inverse_g,g in conj:
                b = inverse_g.translate(table(a)).translate(g)
                if b in unseen:
                    unseen.remove(b)
                    orbit.append(b)
        yield first


def subgroup(generators, n):
    identity = bytes(range(n))
    reached = {identity}
    useful = []
    for p in generators:
        if p in reached:
            continue
        useful.append(table(p))
        reached = {identity}
        walk = [identity]
        for x in walk:
            for g in useful:
                y = x.translate(g)
                if y not in reached:
                    reached.add(y)
                    walk.append(y)
    return len(reached)


def all_masks(rotation, mirrors, simple):
    cycles = rotation_blocks(rotation)
    k = len(cycles)
    at = {x:i for i,cyc in enumerate(cycles) for x in cyc}
    masks = [0]*(1<<(k-1))
    for j,p in enumerate(mirrors):
        neighbors = [set() for _ in cycles]
        valid = True
        for x,y in enumerate(p):
            if x >= y:
                continue
            a,b = at[x],at[y]
            if a == b or (simple and b in neighbors[a]):
                valid = False
                break
            neighbors[a].add(b)
            neighbors[b].add(a)
        if not valid:
            continue
        sign = {}
        components = []
        for root in range(k):
            if root in sign:
                continue
            sign[root] = 0
            walk = [root]
            for a in walk:
                for b in neighbors[a]:
                    if b not in sign:
                        sign[b] = 1-sign[a]
                        walk.append(b)
                    elif sign[a] == sign[b]:
                        valid = False
            components.append(sum(1<<x for x in walk))
        if not valid:
            continue
        base = sum(v<<x for x,v in sign.items())
        cuts = [base]
        for piece in components[1:]:
            cuts += [c^piece for c in cuts]
        for c in cuts:
            assert not c&1
            masks[c>>1] |= 1<<j
    return set(masks)


def search(n, model, order, actions, simple):
    group = elements(actions,order)
    identity = bytes(range(n))
    inv = sorted(p for p in group if p != identity and p.translate(table(p)) == identity)
    all_inv = (1<<len(inv))-1
    counts = Counter()
    for r in conjugacy_reps(group,actions[0]):
        cycles = rotation_blocks(r)
        if r == identity or len(cycles)<2 or len({len(c) for c in cycles})!=1:
            continue
        counts['free'] += 1
        @lru_cache(None)
        def generates(bits):
            rows = [r]+[p for j,p in enumerate(inv) if bits>>j&1]
            return subgroup(rows,n) == order
        if not generates(all_inv):
            continue
        counts['with_involutions'] += 1
        options = []
        for j in range(len(actions)):
            cuts = all_masks(group[r][j],[group[p][j] for p in inv],simple)
            maximal = []
            for mask in sorted(cuts,key=int.bit_count,reverse=True):
                if not any(mask&~m==0 for m in maximal) and generates(mask):
                    maximal.append(mask)
            options.append(maximal)
        if sum(bool(opt) for opt in options)<3:
            continue
        counts['three_separately'] += 1
        for a,b,c in combinations(range(len(actions)),3):
            pairs = {x&y for x in options[a] for y in options[b] if generates(x&y)}
            hits = {p&z for p in pairs for z in options[c] if generates(p&z)}
            if hits:
                counts['hits'] += len(hits)
                print('CANDIDATE',n,model,'rotation',list(r),'triple',(a,b,c),
                      'mirror masks',sorted(hits),flush=True)
    print(n,model,order,len(actions),*(counts[k] for k in
          ('free','with_involutions','three_separately','hits')),flush=True)
    return counts


if __name__=='__main__':
    simple = '--simple' in sys.argv
    paths = [Path(a) for a in sys.argv[1:] if a!='--simple']
    total = Counter()
    cases = 0
    for path in paths:
        for record in read_families(path):
            total.update(search(*record,simple))
            cases += 1
    print('models',cases,'simple per mirror',simple,'totals',dict(total))
