"""Construct the shared involutions and representatives of their unordered pairs."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent

def records(path):
    with path.open() as f:
        for line in f:
            i,o,t,k,n=map(int,line.split())
            a=[[bytes(map(int,next(f).split())) for _ in range(k)] for _ in range(t)]
            yield n,i,o,a

def maps(a,b):
    n=len(a[0])
    result=[]
    for root in range(n):
        seen=[-1]*n;seen[0]=root;walk=[0];ok=True
        for x in walk:
            for p,q in zip(a,b):
                y=p[x];v=q[seen[x]]
                if seen[y]<0:seen[y]=v;walk.append(y)
                elif seen[y]!=v:ok=False;break
            if not ok:break
        if ok:result.append(bytes(seen))
    return result

def inverse(p):
    out=list(p)
    for i,x in enumerate(p):out[x]=i
    return bytes(out)

def element_order(p):
    from math import lcm
    n=len(p);done=set();ord=1
    for i in range(n):
        if i not in done:
            x=i;k=0
            while x not in done:done.add(x);x=p[x];k+=1
            ord=lcm(ord,k)
    return ord

def table(p):return p+bytes(range(len(p),256))

def planar_centralizer(a):
    items=maps(a,a);k=len(items)
    if any(element_order(p)==k for p in items):return True
    for p in items:
        if 2*element_order(p)!=k:continue
        cyclic=set();u=bytes(range(len(p)));pt=table(p)
        while u not in cyclic:cyclic.add(u);u=u.translate(pt)
        for q in items:
            if q not in cyclic and element_order(q)==2 and bytes(q[p[q[i]]] for i in range(len(q)))==inverse(p):
                return True
    return False

def involutions(order,actions):
    n=len(actions[0][0]);k=len(actions[0]);t=len(actions)
    identity=bytes(range(n));start=identity*t;walk=[start];seen={identity}
    tabs=[[table(a[h]) for a in actions] for h in range(k)]
    for word in walk:
        for h in range(k):
            a=word[:n].translate(tabs[h][0])
            if a not in seen:
                seen.add(a)
                walk.append(a+b''.join(word[j*n:(j+1)*n].translate(tabs[h][j]) for j in range(1,t)))
    assert len(walk)==order
    inv=sorted(x for x in walk[1:] if x[:n].translate(table(x[:n]))==identity)
    return inv

def generated(items,n):
    ident=bytes(range(n));seen={ident};generators=[]
    for p in items:
        if p not in seen:
            generators.append(table(p));seen={ident};walk=[ident]
            for a in walk:
                for t in generators:
                    b=a.translate(t)
                    if b not in seen:seen.add(b);walk.append(b)
    return len(seen)

def pair_seeds(colors,gens):
    n=len(gens[0]);index={x:j for j,x in enumerate(colors)};M=len(colors)
    conjugations=[]
    for g in gens:
        inv=inverse(g);conjugations.append([index[bytes(g[c[inv[i]]] for i in range(n))] for c in colors])
    seen=set();representatives=[]
    for i,j in combinations(range(M),2):
        if (i,j) in seen:continue
        seen.add((i,j));orbit=[(i,j)];representatives.append((i,j))
        for a,b in orbit:
            for s in conjugations:
                x,y=sorted((s[a],s[b]))
                if (x,y) not in seen:seen.add((x,y));orbit.append((x,y))
    return representatives

def main(args):
    dest=HERE/'geometry';dest.mkdir(exist_ok=True)
    for p in args:
        for n,i,order,a in records(p):
            if len(a)<3:continue
            eligible=[x for x in a if planar_centralizer(x)]
            if len(eligible)<3:
                print(n,i,order,len(a),'centralizer',len(eligible),flush=True);continue
            full=involutions(order,eligible)
            rows=[u[:n] for u in full];q=generated(rows,n)
            if q!=order:
                print(n,i,order,len(a),'involutions generate',q,flush=True);continue
            seeds=pair_seeds(rows,eligible[0]);t=len(eligible)
            name=dest/f'family-{n}-{i}.txt'
            with name.open('w') as out:
                print(n,t,len(rows),order,file=out)
                for j in range(t):
                    for u in full:print(*u[j*n:(j+1)*n],file=out)
                print(len(seeds),file=out)
                for u,v in seeds: print(u,v,(1<<t)-1,file=out)
            print(n,i,order,len(a),'eligible',t,'involutions',len(rows),'seeds',len(seeds),flush=True)

if __name__=='__main__':main([Path(a) for a in sys.argv[1:]])
