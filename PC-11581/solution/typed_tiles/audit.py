"""Independent maximal-subgroup and Boolean-sign check on right coset actions."""
from itertools import combinations
from pathlib import Path
import sys
import z3


def test(path):
    with path.open() as inp:
        def numbers():
            return list(map(int,next(inp).split()))
        n,model,t,h,free,relevant = numbers()
        tested = 0
        if relevant:
            mirrors = [[numbers() for _ in range(h)] for _ in range(t)]
            for q in mirrors:
                for p in q:
                    assert sorted(p)==list(range(n)) and all(p[p[x]]==x for x in range(n))
            for _ in range(relevant):
                order,k = numbers()
                rotations = [numbers() for _ in range(t)]
                choose = [z3.Bool(f'm{i}') for i in range(h)]
                solve = z3.Solver()
                for _ in range(k):
                    length,*members = numbers()
                    assert len(members)==length>0 and len(set(members))==length
                    solve.add(z3.Or([choose[i] for i in members]))
                enable = [z3.Bool(f'apply{j}') for j in range(t)]
                for j,rot in enumerate(rotations):
                    signs = [z3.Bool(f'c{j}_{x}') for x in range(n)]
                    assert sorted(rot)==list(range(n))
                    for x in range(n):
                        y = rot[x]
                        steps = 1
                        while y!=x:
                            y = rot[y]
                            steps += 1
                        assert steps==order
                        solve.add(signs[x]==signs[rot[x]])
                    for i,p in enumerate(mirrors[j]):
                        swaps = [signs[x]!=signs[y] for x,y in enumerate(p) if x<y]
                        solve.add(z3.Implies(z3.And(enable[j],choose[i]),z3.And(swaps)))
                for triple in combinations(range(t),3):
                    answer = solve.check(*(enable[j] for j in triple))
                    if answer!=z3.unsat:
                        raise RuntimeError((model,order,triple,answer))
                    tested+=1
        assert not inp.read().strip()
    return n,model,free,relevant,tested


if __name__=='__main__':
    totals = [0,0,0]
    for filename in sorted(map(Path,sys.argv[1:])):
        row = test(filename)
        for i,x in enumerate(row[2:]):
            totals[i] += x
        print(*row,flush=True)
    print('rotation classes, eligible classes, unsatisfiable triple tests',*totals)
