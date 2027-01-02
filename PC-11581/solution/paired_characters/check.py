"""Verify the signed-axis comparison directly in dimensions one to three."""
from collections import Counter, deque
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def all_subgroups(table, identity):
    order = len(table)
    single = frozenset([identity])
    known = {single: ()}
    queue = deque([single])
    while queue:
        h = queue.popleft()
        for a in range(order):
            if a in h:
                continue
            gens = (*known[h], a)
            closure = set(h)
            todo = list(h)
            for v in todo:
                for g in gens:
                    w = table[v][g]
                    if w not in closure:
                        closure.add(w)
                        todo.append(w)
            group = frozenset(closure)
            if group not in known:
                known[group] = gens
                queue.append(group)
    return list(known)


def census(k):
    degree = 2*k
    actions = []
    for p in permutations(range(k)):
        for signs in product(range(2), repeat=k):
            actions.append(tuple(2*p[i]+(s^signs[i]) for i in range(k) for s in (0,1)))
    indices = {p:i for i,p in enumerate(actions)}
    table = [[indices[tuple(a[x] for x in b)] for b in actions] for a in actions]
    identity = indices[tuple(range(degree))]
    minus = indices[tuple(x^1 for x in range(degree))]
    inverse = [row.index(identity) for row in table]
    subs = all_subgroups(table, identity)
    best = 0
    examples = Counter()
    for group in subs:
        if minus not in group or len({actions[g][0] for g in group}) != degree:
            continue
        # Count stabilizers only once per conjugacy class in this group.
        todo = {h for h in subs if h <= group and len(h)*degree == len(group) and minus not in h}
        buckets = Counter()
        group_order = sorted(group)
        while todo:
            h = next(iter(todo))
            conjs = [frozenset(table[table[g][u]][inverse[g]] for u in h) for g in group]
            todo.difference_update(conjs)
            core = set(h).intersection(*conjs)
            if core != {identity}:
                continue
            # This is the full character, including the stabilizer factor.
            full = {g:sum(g in b for b in conjs)//len(h) for g in group}
            odd = tuple((full[g]-full[table[g][minus]])//2 for g in group_order)
            buckets[odd] += 1
        most = max(buckets.values())
        best = max(best, most)
        examples[most] += 1
    return best, dict(sorted(examples.items()))


def sharpness():
    # On each of the sixteen sectors, the two possible local wheel swaps
    # are A and B. The quotient identifies the wheel indices v and v xor 2.
    a = (1,0,3,2)
    b = (2,1,0,3)
    def compose(p,q):
        return tuple(p[i] for i in q)
    commutator = compose(compose(a,b),compose(a,b))
    assert commutator == (2,3,0,1)
    def left(g,h):
        i,s = divmod(g,2)
        j,t = divmod(h,2)
        return 2*((i+(-1)**s*j) % 8)+(s^t)
    for turn in (3,5):
        move = 2*turn
        checks = []
        for x in range(16):
            y = left(move,x)
            z = left(move,y)
            assert len({x,y,z}) == 3
            p = {x:a, y:b}
            q = {y:a, z:b}
            kernel_support = []
            for h in range(16):
                perm = compose(p.get(h,tuple(range(4))),q.get(h,tuple(range(4))))
                comm = compose(perm,perm)
                if comm != tuple(range(4)):
                    assert comm == commutator
                    kernel_support.append(h)
            assert kernel_support == [y]
            checks.extend(kernel_support)
        assert set(checks) == set(range(16))
        print('turn',turn,'independent pair flips',len(checks),'pairs affording each sign',2)


if __name__ == '__main__':
    for k,expected in enumerate((1,2,1),1):
        best,counts = census(k)
        assert best == expected
        print('dimension',k,'maximum',best,'transitive matrix subgroups by maximum',counts)
    sharpness()
