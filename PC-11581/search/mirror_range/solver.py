"""Independently test each residual action triple with explicit proper-subgroup generation clauses."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor,as_completed
from itertools import combinations
from pathlib import Path
import sys
import z3
from proper import HERE,residual,get_maximals,closures,expand
from feasible_generators import wedge,group_generated

def check(row):
    n,i,o,actions=row
    inv,vec,d,z=expand(actions,o)
    assert len(z)<=1
    m=len(inv);sub=closures(n,get_maximals(n,i,o,actions),o)
    forbidden=[tuple(k for k,x in enumerate(inv) if x[0] not in h) for h in sub]
    clauses=sorted(set(forbidden),key=len)
    # Subsumed proper-subgroup clauses give the same generation condition.
    unique=[]
    for cl in clauses:
        sc=frozenset(cl)
        if not any(v<=sc for v in unique):unique.append(sc)
    eligible=len(actions)
    line=[];p0=[x[0] for x in inv];cat=set(p0)
    # Simultaneous conjugation may normalize one selected involution from
    # the first clause to one representative in its full G-conjugacy class.
    tabs=[g+bytes(range(n,256)) for g in actions[0]]
    itabs=[]
    for g in actions[0]:
        ig=bytes(sorted(range(n),key=g.__getitem__));itabs.append(ig+bytes(range(n,256)))
    seen=set();seeds=[];index={v:j for j,v in enumerate(p0)}
    for root in unique[0]:
        if root in seen:continue
        seeds.append(root)
        walk=[root];seen.add(root)
        for x in walk:
            p=p0[x]
            for g,t in zip(actions[0],itabs):
                dest=index[g.translate(p+bytes(range(n,256))).translate(t)]
                if dest not in seen:seen.add(dest);walk.append(dest)
    results=Counter()
    for cols in combinations(range(eligible),3):
        s=z3.Solver();s.set(timeout=90000)
        sel=[z3.Bool(f's{k}') for k in range(m)]
        for cl in unique:s.add(z3.Or(*[sel[k] for k in cl]))
        weights=[(n-sum(x==j for j,x in enumerate(v[0])))//2 for v in inv]
        s.add(z3.PbLe(list(zip(sel,weights)),2*n-4))
        ff=[(sel[k],1) for k,w in enumerate(weights) if 2*w==n]
        if ff:s.add(z3.PbLe(ff,2))
        for col in cols:
            orient=[z3.Bool(f'o{col}_{j}') for j in range(n)]
            half=[z3.Bool(f'h{col}_{j}') for j in range(n)]
            s.add(z3.Not(orient[0]))
            if z:
                cen=inv[z[0]][col];s.add(z3.Not(half[0]))
                for x,y in enumerate(cen):
                    if x<y:s.add(half[x]!=half[y],orient[x]!=orient[y])
            edges={}
            for k,p in enumerate(inv):
                for x,y in enumerate(p[col]):
                    if x<y:edges.setdefault((x,y),[]).append(sel[k])
            for (x,y),cs in edges.items():
                if len(cs)>1:s.add(z3.AtMost(*cs,1))
                chosen=z3.Or(cs);s.add(z3.Implies(chosen,orient[x]!=orient[y]))
                if z and y!=cen[x]:s.add(z3.Implies(chosen,half[x]==half[y]))
        # Independent local table, used lazily after all parity and proper-subgroup constraints.
        angular={};rounds=0;seeds_done=0;unknown=0;found=None
        def angle(a,b):
            key=(a,b)
            if key not in angular:
                v=[wedge(inv[a][col],inv[b][col]) for col in cols]
                rigid={dd for dd,open_bound in v if not open_bound}
                if 0 in rigid or len(rigid)>1:out=(0,False)
                elif rigid:
                    dd=next(iter(rigid))
                    out=(dd,False) if all(not op or dd>val for val,op in v) else (0,False)
                else:out=max(v)
                angular[key]=out
            return angular[key]
        for seed in seeds:
            while True:
                status=s.check(sel[seed])
                if status==z3.unsat:seeds_done+=1;break
                if status==z3.unknown:unknown+=1;break
                mod=s.model();ids=[j for j,v in enumerate(sel) if z3.is_true(mod.eval(v,model_completion=True))]
                rounds+=1;bad=[]
                for a,b in combinations(ids,2):
                    if angle(a,b)[0]==0:bad.append((a,b))
                for a,b,c in combinations(ids,3):
                    r,t,u=angle(a,b),angle(a,c),angle(b,c);x,y,z0=r[0],t[0],u[0]
                    if x*y*z0>x*y+x*z0+y*z0 or (x*y*z0==x*y+x*z0+y*z0 and (r[1] or t[1] or u[1])):bad.append((a,b,c))
                if bad:
                    for group in bad:s.add(z3.Or(*[z3.Not(sel[k]) for k in group]))
                    continue
                closure=group_generated(ids,inv,n)
                if len(closure)!=o:
                    s.add(z3.Or(*[sel[k] for k,v in enumerate(p0) if v not in closure]));continue
                found=ids;break
            if found is not None:break
        state='candidate' if found is not None else 'undecided' if unknown else 'unsat'
        results[state]+=1
        line.append(f'{n} {i} {o} {cols} {state} clauses {len(unique)} seeds {seeds_done}/{len(seeds)} models {rounds} candidate {found}\n')
    (HERE/'maximals'/f'solver-{n}-{i}.txt').write_text(''.join(line))
    return n,i,o,dict(results)
def main():
    cases=list(residual())
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        jobs=[pool.submit(check,a) for a in cases]
        for job in as_completed(jobs):print(*job.result(),flush=True)
if __name__=='__main__':main()
