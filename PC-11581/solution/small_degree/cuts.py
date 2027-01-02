"""Independent exclusion by complete bipartitions of a 16-sheet action."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

def bits(x):
    while x:
        q=x&-x;yield q.bit_length()-1;x^=q

def cut_masks(n,colors):
    masks=[0]*(1<<n)
    for j,p in enumerate(colors):
        base=0;toggle=[]
        for i in range(n):
            if i>p[i]:continue
            t=1<<i
            if i!=p[i]:
                base|=t;t|=1<<p[i]
            if not t&1:toggle.append(t)
        if base&1:
            base^=1|(1<<p[0])
        allcuts=[base]
        for t in toggle:allcuts.extend([b^t for b in allcuts])
        assert all(not c&1 for c in allcuts)
        for c in allcuts:masks[c]|=1<<j
    return set(masks)

def check(file):
    with file.open() as f:
        order,i,n,t,k=map(int,next(f).split())
        graphs=[[bytes(map(int,next(f).split())) for c in range(k)] for j in range(t)]
        assert not f.read().strip()
    trans=[p+bytes(range(n,256)) for p in graphs[0]]
    @lru_cache(None)
    def generates(m):
        colors=list(bits(m))
        visited={0};todo=[0]
        for u in todo:
            for c in colors:
                v=trans[c][u]
                if v not in visited:visited.add(v);todo.append(v)
        if len(todo)!=n:return False
        ident=bytes(range(n));seen={ident};stack=[ident]
        for a in stack:
            for c in colors:
                b=a.translate(trans[c])
                if b not in seen:seen.add(b);stack.append(b)
        assert order%len(seen)==0
        return len(seen)==order
    lists=[]
    for p in graphs:
        choices=sorted((s for s in cut_masks(n,p) if generates(s)),
                       key=lambda x:(-x.bit_count(),x))
        maxima=[]
        for c in choices:
            if not any(c&m==c for m in maxima):maxima.append(c)
        lists.append(maxima)
    print('action',n,i,order,'maximal cuts generating the group',list(map(len,lists)),flush=True)
    for ind in combinations(range(t),3):
        one,two,three=(lists[j] for j in ind)
        pairs={a&b for a in one for b in two if generates(a&b)}
        triple={p&c for p in pairs for c in three if generates(p&c)}
        print('sides',*ind,'distinct generating intersections of two cuts',len(pairs),
              'of three cuts',len(triple),flush=True)
        for mask in sorted(triple):
            print('CANDIDATE',i,ind,tuple(bits(mask)),flush=True)
if __name__=='__main__':
    for p in sys.argv[1:]:check(Path(p))
