"""Exact necessary plane conditions on simultaneous involutions, including a central mirror."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor,as_completed
import sys
import z3
from action_screen import HERE,screened_actions
from geometry_export import planar_centralizer

OUT=HERE/'generator-tests'

def expand(actions,order):
    n=len(actions[0][0]);t=len(actions);d=len(actions[0])
    ident=bytes(range(n));trans=[[(p+bytes(range(n,256))) for p in a] for a in actions]
    # Keep one simultaneous permutation and one generator-parity vector at
    # each node of the Cayley graph. Its return walks describe the elementary
    # abelian quotient over the field of two elements.
    all_words=[tuple([ident]*t)];labels={ident:0};parities=[0];relations={}
    def reduce_vector(v):
        for j,row in sorted(relations.items(),reverse=True):
            if (v>>j)&1:v^=row
        return v
    for i,w in enumerate(all_words):
        for k in range(d):
            image=w[0].translate(trans[0][k]);v=parities[i]^(1<<k)
            if image in labels:
                difference=reduce_vector(v^parities[labels[image]])
                if difference:relations[difference.bit_length()-1]=difference
            else:
                labels[image]=len(all_words)
                all_words.append((image,)+tuple(w[j].translate(trans[j][k]) for j in range(1,t)))
                parities.append(v)
    assert len(labels)==order and len(all_words)==order
    free=[x for x in range(d) if x not in relations]
    invol=[];images=[];central=[]
    for i,w in enumerate(all_words):
        p=w[0]
        if i==0 or any(p[y]!=x for x,y in enumerate(p)):continue
        v=reduce_vector(parities[i])
        images.append(sum(((v>>k)&1)<<j for j,k in enumerate(free)))
        invol.append(w)
        if all(p.translate(trans[0][k])==actions[0][k].translate(p+bytes(range(n,256))) for k in range(d)):
            central.append(len(invol)-1)
    return invol,images,len(free),central

def group_generated(indices,invol,n):
    ident=bytes(range(n));maps=[invol[i][0]+bytes(range(n,256)) for i in indices]
    reached={ident};todo=[ident]
    for x in todo:
        for g in maps:
            p=x.translate(g)
            if p not in reached:reached.add(p);todo.append(p)
    return reached

def wedge(p,q):
    # Return denominator d of upper bound pi/d, and whether strict.
    visited=set();cycle=0;longest=1
    for i in range(len(p)):
        if i in visited:continue
        visited.add(i);todo=[i];closed=True
        for j in todo:
            if p[j]==q[j]!=j:return 0,False
            if p[j]==j or q[j]==j:closed=False
            for y in (p[j],q[j]):
                if y not in visited:visited.add(y);todo.append(y)
        m=len(todo)
        if not closed:longest=max(longest,m)
        elif cycle and cycle!=m:return 0,False
        else:cycle=m
    if cycle:return (cycle//2 if cycle>longest else 0),False
    return max(1,longest//2),True

def bad_angles(selected,invol,cols,memo):
    bounds={}
    for i,j in combinations(selected,2):
        if (i,j) not in memo:
            tests=[wedge(invol[i][h],invol[j][h]) for h in cols]
            fixed={d for d,strict in tests if not strict}
            if 0 in fixed or len(fixed)>1:value=(0,False)
            elif fixed:
                d=fixed.pop()
                value=(d,False) if all(not strict or d>b for b,strict in tests) else (0,False)
            else:value=max(tests)
            memo[i,j]=value
        if memo[i,j][0]==0:return (i,j)
        bounds[i,j]=memo[i,j]
    for i,j,k in combinations(selected,3):
        v=[bounds[i,j],bounds[i,k],bounds[j,k]]
        a,b,c=[d for d,_ in v];vsum=a*b+a*c+b*c-a*b*c
        if vsum<0 or (vsum==0 and any(s for _,s in v)):return (i,j,k)
    return ()

def test_action_set(invol,images,dim,central,cols,order,limit):
    n=len(invol[0][0]);m=len(invol);pgroup=(order&(order-1))==0
    def var(prefix,*ids):return z3.Bool(prefix+'_'.join(map(str,ids)))
    select=[var('s',j) for j in range(m)]
    solver=z3.Solver()
    if limit>0:solver.set(timeout=limit)
    for dual in range(1,1<<dim):
        outside=[select[j] for j,v in enumerate(images) if (v&dual).bit_count()%2]
        if not outside:return 'mod2',0,[]
        solver.add(z3.Or(outside))
    # For a 2-group choose a basis from any eligible generating set. The
    # removed generators' restrictions were necessary for the full family.
    if pgroup:
        solver.add(z3.PbEq([(v,1) for v in select],dim))
    edges=[sum(x!=i for i,x in enumerate(g[cols[0]]))//2 for g in invol]
    solver.add(z3.PbLe(list(zip(select,edges)),2*n-4))
    free=[(v,1) for v,e in zip(select,edges) if 2*e==n]
    if free:solver.add(z3.PbLe(free,2))
    for h in cols:
        orientation=[var('o',h,i) for i in range(n)]
        solver.add(z3.Not(orientation[0]))
        if central:
            z=invol[central[0]][h];half=[var('h',h,i) for i in range(n)]
            solver.add(z3.Not(half[0]))
            for i,j in enumerate(z):
                if i<j:solver.add(half[i]!=half[j],orientation[i]!=orientation[j])
        byedge={}
        for k,w in enumerate(invol):
            for i,j in enumerate(w[h]):
                if i>=j:continue
                byedge.setdefault((i,j),[]).append(select[k])
        # At most one chosen named reflection can join the same tile pair.
        for (i,j),switches in byedge.items():
            present=z3.Or(switches)
            if len(switches)>1:solver.add(z3.AtMost(*switches,1))
            solver.add(z3.Implies(present,orientation[i]!=orientation[j]))
            if central and j!=z[i]:
                solver.add(z3.Implies(present,half[i]==half[j]))
    memo={};rounds=0
    while True:
        status=solver.check()
        if status==z3.unsat:return 'unsat',rounds,[]
        if status==z3.unknown:return 'undecided',rounds,[]
        x=solver.model();indices=[i for i,v in enumerate(select) if z3.is_true(x.eval(v,model_completion=True))]
        rounds+=1
        bad=bad_angles(indices,invol,cols,memo)
        if bad:
            solver.add(z3.Or([z3.Not(select[k]) for k in bad]));continue
        if not pgroup:
            H=group_generated(indices,invol,n)
            if len(H)!=order:
                away=[v for j,v in enumerate(select) if invol[j][0] not in H]
                if not away:return 'non-generating',rounds,[]
                solver.add(z3.Or(away));continue
        return 'candidate',rounds,indices

def test(row,timeout=30000):
    i,order,acts=row
    actions=[a for a in acts if planar_centralizer(a)]
    assert len(actions)>=3
    invol,vec,d,z=expand(actions,order)
    assert len(z)<=1
    # Restrict each test to a fresh concrete triple.
    output=OUT/f'{i}.txt';results=[];lines=[]
    for cols in combinations(range(len(actions)),3):
        result,k,ids=test_action_set(invol,vec,d,z,cols,order,timeout)
        results.append(result)
        lines.append(f'{i} {order} actions {cols} {result} rounds {k} involution indices {ids}\n')
        if result=='candidate':
            for h in cols:
                lines.append('generators '+str(h)+' '+str([list(invol[s][h]) for s in ids])+'\n')
    if 'undecided' not in results:
        output.write_text(''.join(lines))
    else:
        (OUT/f'{i}.incomplete').write_text(''.join(lines))
    return i,order,len(invol),Counter(results)

def main(jobs,cap,timeout,quantity,p_only):
    OUT.mkdir(exist_ok=True)
    data=(HERE/'action-screen.txt').read_text().splitlines()
    elig={int(s.split()[0]) for s in data if ' eligible ' in s}
    cases=[]
    for row in screened_actions():
        i,order,_=row
        if i not in elig or order>cap or (OUT/f'{i}.txt').exists():continue
        if p_only and order&(order-1):continue
        if not (OUT/f'{i}.incomplete').exists():cases.append(row)
        if len(cases)>=quantity:break
    with ProcessPoolExecutor(jobs) as pool:
        futures=[pool.submit(test,row,timeout) for row in cases]
        for j in as_completed(futures):print(*j.result(),flush=True)

if __name__=='__main__':
    main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),'--two' in sys.argv)
