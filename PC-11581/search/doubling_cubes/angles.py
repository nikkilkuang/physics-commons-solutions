"""Exact linear feasibility of supporting-line doubles in outward-normal coordinates."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys
import z3

def read_families(path):
    with path.open() as file:
        for row in file:
            w=row.split();assert w[0]=='family'
            count,k,rank=map(int,w[1::2]);family=[]
            for j in range(count):
                hist=list(map(int,next(file).split()[1:]))
                split=len(hist)-k-1
                assert split>=2 and split%2==0 and hist[split]==-1
                perm=hist[split+1:]
                assert sorted(perm)==list(range(k))
                # The first search retained the old name at each step. Use the
                # single ordered set of color names in the saved diagrams.
                h=[(perm.index(hist[t]),hist[t+1]&0xffffffff) for t in range(0,split,2)]
                rows=[tuple(map(int,next(file).split())) for c in range(k)]
                assert all(len(p)==1<<len(h) for p in rows)
                family.append((h,rows))
            yield k,family

def bits(mask,k):
    assert mask
    positions=[x for x in range(1<<k) if (mask>>x)&1]
    signs=[{(x>>i)&1 for x in positions} for i in range(k)]
    assert len(positions)==1<<sum(len(s)==2 for s in signs)
    return [2 if len(s)==2 else next(iter(s)) for s in signs]

def angle_variables(solver,k,prefix):
    a=[z3.Real(f'{prefix}_{j}') for j in range(k)]
    for v in a:solver.add(0<=v,v<2)
    return a

def attach(solver,fine,history,prefix):
    wall=angle_variables(solver,len(history),prefix)
    for j,(c,mask) in enumerate(history):
        states=bits(mask,j)
        v=wall[j]
        for i in reversed(range(j)):
            diff=v-wall[i]
            d2=2*diff
            if states[i]==2:solver.add(z3.Or(*[d2==q for q in (-3,-1,1,3)]))
            elif states[i]==0:solver.add(z3.Or(z3.And(-3<d2,d2< -1),z3.And(1<d2,d2<3)))
            else:
                solver.add(z3.Or(d2< -3,z3.And(-1<d2,d2<1),3<d2))
                p=z3.Real(f'{prefix}_{j}_{i}_reflected')
                solver.add(0<=p,p<2)
                raw=2*wall[i]+1-v
                solver.add(z3.Or(*[p==raw+u for u in (-4,-2,0,2)]))
                v=p
        solver.add(v==fine[c])

def solve(histories,k):
    s=z3.SolverFor('QF_LRA')
    f=angle_variables(s,k,'normal')
    s.add(f[0]==0,z3.Distinct(f))
    for j,h in enumerate(histories):attach(s,f,h,f'wall_{j}')
    v=s.check();assert v in (z3.sat,z3.unsat)
    if v==z3.unsat:return None
    model=s.model()
    return [Fraction(model.eval(x).as_fraction()) for x in f]

def main(path,only=2):
    for j,(k,family) in enumerate(read_families(path)):
        m=len(family)
        if m<only:continue
        for group in combinations(range(m),only):
            result=solve([family[i][0] for i in group],k)
            print('family',j,'size',m,'indices',group,'normals/pi',str(result),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 2)
