"""Find transplantations that preserve a common nontrivial partition of the tile types."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from action_screen import HERE,records
import sys

def partition_by(pairs, original):
    n=len(original)
    parent=list(range(n))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    lookup={}
    for i,v in enumerate(original):
        if v not in lookup:lookup[v]=i
        else:parent[i]=lookup[v]
    for a,b in pairs:
        x,y=find(a),find(b)
        if x!=y:parent[y]=x
    index={}
    return bytes(index.setdefault(find(i),len(index)) for i in range(n))

def pair_orbit(action,start):
    todo=[start];seen={start}
    for x,y in todo:
        for p in action:
            v=p[x],p[y]
            if v not in seen:todo.append(v);seen.add(v)
    return todo

def quotient_maps(action):
    n=len(action[0]);base=bytes(range(n))
    pairs=[pair_orbit(action,(0,i)) for i in range(1,n)]
    elementary={partition_by(orbit,base) for orbit in pairs}
    extra=[]
    for part in elementary:
        first={}
        extra.append([(first.setdefault(v,i),i) for i,v in enumerate(part)])
    states=[base];seen={base};results=[]
    for a in states:
        for eq in extra:
            b=partition_by(eq,a)
            if b in seen:continue
            seen.add(b)
            size=max(b)+1
            if size==1:continue
            states.append(b)
            first=[b.index(j) for j in range(size)]
            gens=[bytes(b[q[x]] for x in first) for q in action]
            assert all(g[b[j]]==b[p[j]] for p,g in zip(action,gens) for j in range(n))
            results.append((b,gens))
    return results

def maps_to(action,target):
    n=len(action[0])
    for b in range(len(target[0])):
        seen=[-1]*n;seen[0]=b;queue=[0];ok=True
        for x in queue:
            for p,g in zip(action,target):
                y,v=p[x],g[seen[x]]
                if seen[y]<0:seen[y]=v;queue.append(y)
                elif seen[y]!=v:ok=False;break
            if not ok:break
        if ok:
            assert len(queue)==n
            yield bytes(seen)
def pair_orbits(a,b):
    n=len(a[0]);m=len(b[0])
    todo={(i,j) for i in range(n) for j in range(m)}
    reps=[]
    while todo:
        seed=min(todo);todo.remove(seed);q=[seed];reps.append(seed)
        for x,y in q:
            for p,r in zip(a,b):
                v=p[x],r[y]
                if v in todo:todo.remove(v);q.append(v)
    return reps

def one(i,order,acts,emit=False):
    t=len(acts)
    unresolved=set(combinations(range(t),3))
    cache={}
    def orbits(j,k,f,g):
        if (j,k) not in cache:cache[j,k]=pair_orbits(acts[j],acts[k])
        return sum(f[x]==g[y] for x,y in cache[j,k])
    witnesses=[]
    for j in range(t-2):
        if not any(c[0]==j for c in unresolved):continue
        for f,target in quotient_maps(acts[j]):
            m=len(target[0]);n=len(f)
            if n//m>=32:continue
            maps={k:list(maps_to(acts[k],target)) for k in range(j+1,t)}
            rank=orbits(j,j,f,f)
            eq={k:[h for h in maps[k] if orbits(k,k,h,h)+rank==2*orbits(j,k,f,h)] for k in maps}
            for a,b in combinations(range(j+1,t),2):
                key=j,a,b
                if key not in unresolved or not eq[a] or not eq[b]:continue
                unresolved.remove(key)
                witnesses.append((key,m,[list(f),list(eq[a][0]),list(eq[b][0])]))
            if not any(c[0]==j for c in unresolved):break
    if emit:
        import json
        folder=HERE/'block-witnesses';folder.mkdir(exist_ok=True)
        (folder/f'{i}.json').write_text(json.dumps(witnesses)+'\n')
    return i,order,t,len(witnesses),sorted(unresolved)

def main(folder):
    for path in sorted((HERE/folder).glob('mates-*.log')):
        for n,i,order,a in records(path.with_suffix('.txt')):
            if len(a)>=3:print(*one(i,order,a,True),flush=True)
if __name__=='__main__':main(sys.argv[1])
