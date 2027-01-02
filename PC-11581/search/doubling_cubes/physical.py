"""Generate real-angle support choices directly from fine normals, allowing equalities."""
from collections import Counter
from pathlib import Path
from itertools import count
import sys
import z3

def generate(max_depth,max_colors,destination):
    out=Path(destination).open('w')
    solver=z3.SolverFor('QF_LRA')
    fine=[z3.Real(f'f_{j}') for j in range(max_colors)]
    solver.add(fine[0]==0,z3.Distinct(fine))
    for a in fine:solver.add(0<=a,a<2)
    totals=Counter();calls=Counter();unique=count()
    def feasible():
        calls['check']+=1
        value=solver.check()
        assert value in (z3.sat,z3.unsat)
        return value==z3.sat
    def walk(walls,steps,active):
        n=len(walls)
        totals[n]+=1
        if n==max_depth:
            angles=[str(solver.model().eval(a,model_completion=True).as_fraction()) for a in fine[:active]]
            print(' '.join(f'{c}/{m}' for c,m in steps),'angles',' '.join(angles),file=out);return
        def propagate(c,i,direction,mask):
            if i==n:
                walk(walls+[direction],steps+[(c,mask)],max(active,c+1));return
            # If this normal is seen on both old halves, the two support faces
            # coincide and are both retained. A strictly backward-facing normal
            # instead yields two different supporting lines.
            wall=walls[i];delta=2*(direction-wall)
            solver.push()
            solver.add(z3.Or(*[delta==v for v in (-3,-1,1,3)]))
            if feasible():propagate(c,i+1,direction,mask|(mask<<(1<<i)))
            solver.pop()
            solver.push()
            solver.add(z3.Or(z3.And(-3<delta,delta< -1),z3.And(1<delta,delta<3)))
            if feasible():
                propagate(c,i+1,direction,mask)
                if i+1<n:
                    solver.push()
                    reflected=z3.Real(f'r_{next(unique)}')
                    raw=2*wall+1-direction
                    solver.add(0<=reflected,reflected<2,z3.Or(*[reflected==raw+k for k in (-4,-2,0,2)]))
                    assert feasible()
                    propagate(c,i+1,reflected,mask<<(1<<i))
                    solver.pop()
            solver.pop()
        if n==0:
            assert feasible()
            walk([fine[0]],[(0,1)],1)
        else:
            for c in range(min(active+1,max_colors)):
                propagate(c,0,fine[c],1)
    walk([],[],0)
    out.close()
    print('depth',max_depth,'max colors',max_colors,'prefix counts',sorted(totals.items()),'feasibilities',calls)
if __name__=='__main__':generate(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
