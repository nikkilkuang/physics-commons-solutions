"""Schreier kernels, fiber orbitals, and signed Fano examples without a group catalogue."""
from collections import Counter,deque
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
from sympy import Matrix, eye, kronecker_product
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from benchmark import POINT,LINE,involutions,matrices,intertwiner_basis

def quotient(b,edges,colors=3):
    rows=[list(range(b)) for _ in range(colors)]
    for i,j,c in edges:
        assert rows[c][i]==i and rows[c][j]==j
        rows[c][i],rows[c][j]=j,i
    return rows

def lift(base,d,ports):
    # Address is b's sector coordinate first and d's donor coordinate second.
    rows=[]
    for c,q in enumerate(base):
        row=[]
        for j,k in enumerate(q):
            r=ports.get((j,c),range(d))
            assert j==k or (j,c) not in ports
            row.extend(k*d+a for a in r)
        rows.append(row)
    return rows

def inverse(p):
    r=[0]*len(p)
    for i,j in enumerate(p):r[j]=i
    return tuple(r)

def compose(p,q):return tuple(p[i] for i in q)

def kernel(base,rows):
    b,n=len(base[0]),len(rows[0]);e=tuple(range(b));f=tuple(range(n))
    rep={e:f};back={e:f};todo=[e];generators=set()
    for p in todo:
        for s,g in zip(base,rows):
            q=compose(s,p);h=compose(g,rep[p])
            if q not in rep:
                rep[q]=h;back[q]=inverse(h);todo.append(q)
            else:
                w=compose(back[q],h)
                if w!=f:generators.add(w)
    return sorted(generators),len(rep)

def group_size(rows,n):
    e=tuple(range(n));seen={e};work=[e]
    for p in work:
        for s in rows:
            q=compose(s,p)
            if q not in seen:seen.add(q);work.append(q)
    return len(seen)

def small_orbits(rows,n):
    left=set(range(n));res=[]
    while left:
        x=min(left);left.remove(x);todo=[x]
        for i in todo:
            for s in rows:
                if s[i] in left:left.remove(s[i]);todo.append(s[i])
        res.append(todo)
    return res

def orbital_sets(a,b,d):
    rows=[tuple(p[i]*d+q[j] for i in range(d) for j in range(d)) for p,q in zip(a,b)]
    return small_orbits(rows,d*d)

def data(base,rows,d):
    generators,order=kernel(base,rows);b=len(base[0])
    fibers=[tuple(tuple(g[i*d+j]-i*d for j in range(d)) for g in generators) for i in range(b)]
    assert all(all(0<=x<d for p in acts for x in p) for acts in fibers)
    size=group_size(set(fibers[0]),d)
    types=[];lab=[]
    for i in range(b):
        for j,root in enumerate(types):
            # Compare via the equal self norms on conjugate fibers.
            if len(orbital_sets(fibers[root],fibers[i],d))==len(orbital_sets(fibers[0],fibers[0],d)):
                lab.append(j);break
        else:lab.append(len(types));types.append(i)
    t=len(types);k=b//t
    assert all(lab.count(j)==k for j in range(t))
    if size!=d:assert k<=2
    if size==d and d>2:
        # Schreier words on the rooted tree of N-character types.
        rquot=[[lab[p[v]] for v in types] for p in base]
        tree={0:tuple(range(d*b))};visit=[0]
        for v in visit:
            for p,g in zip(rquot,rows):
                u=p[v]
                if u not in tree:tree[u]=compose(g,tree[v]);visit.append(u)
        core=list(range(d))
        for s in fibers[0]:
            if len(small_orbits([s],d))==1:core=s;break
        assert len(small_orbits([core],d))==1
        # Grab this specific N element, keeping its correlated action away from the root.
        generator=generators[fibers[0].index(tuple(core))]
        ret=[]
        for c,p in enumerate(rquot):
            for v,u in enumerate(p):
                if v==u:
                    s=compose(inverse(tree[v]),compose(rows[c],tree[v]))
                    ret.append((s,compose(s,compose(generator,s))))
        selected=[v*d+j for v in range(b) if lab[v]==0 for j in range(d)]
        opposite=inverse(generator);flips=acts=0
        for s,kappa in ret:
            sign=all(kappa[v]==opposite[v] for v in selected)
            if not sign:assert all(kappa[v]==generator[v] for v in selected)
            active=any(s[v]!=v for v in selected)
            assert active==sign
            flips+=sign;acts+=active
        assert flips==acts==2
    return order,size,t,k

def donor(b):
    base=quotient(b,[(i,i+1,(i+1)%2) for i in range(b-1)])
    donors=[involutions(7,p) for p in (POINT,LINE)]
    places=[(0,0),(b-1,1),(b//2,2)]
    return base,[lift(base,7,dict(zip(places,p))) for p in donors]

def check_pair(b):
    base,graphs=donor(b);n=7*b
    p,q=[matrices(involutions(7,v),True) for v in (POINT,LINE)]
    t=next(a for a in intertwiner_basis(p,q) if a.det()!=0)
    whole=np.kron(np.eye(b,dtype=int),np.array(t,dtype=int))
    signed=[[np.array(v,dtype=int) for v in matrices(g,True)] for g in graphs]
    assert all(np.array_equal(whole@a,v@whole) for a,v in zip(*signed))
    counts=[len(orbital_sets(graphs[i],graphs[j],n)) for i,j in ((0,0),(0,1),(1,1))]
    assert counts[0]==counts[1]==counts[2]
    assert all(len(O)!=n for O in orbital_sets(graphs[0],graphs[1],n))
    assert sum(sum(i<j for i,j in enumerate(p)) for p in graphs[0])==n-1
    records=[data(base,r,7) for r in graphs];assert records[0]==records[1]
    print('Fano sectors',b,'quotient order, core image order, types, multiplicity',records[0],
          'orbitals',counts,'absolute determinant',abs(int(t.det())),'to power',b,flush=True)

def run():
    dist=Counter()
    for b,edges in [(3,[(0,1,1),(1,2,0)]),(4,[(0,1,0),(1,2,1),(2,3,0)]),
                    (4,[(0,1,0),(0,2,1),(0,3,2)]),(5,[(i,i+1,i%2) for i in range(4)]),
                    (5,[(0,1,0),(0,2,1),(0,3,2),(1,4,1)])]:
        base=quotient(b,edges)
        ports=[(j,c) for c,r in enumerate(base) for j,v in enumerate(r) if j==v]
        for d in (3,5):
            for left,right in combinations(ports,2):
                rows=lift(base,d,{left:[(-x)%d for x in range(d)],right:[(1-x)%d for x in range(d)]})
                _,core,t,k=data(base,rows,d)
                dist[d,core,t,k]+=1
    print('small affine lifts',sum(dist.values()),'core type distribution')
    for row in sorted(dist):print(*row,dist[row])
    for b in (3,5,7,11):check_pair(b)
if __name__=='__main__':run()
