"""Compare the exact intertwiner dimensions on small concentric polar grids."""
from collections import defaultdict
from itertools import combinations
import sys


def index_maps(sectors,bands):
    maps = []
    for s in range(0,sectors,2):
        for reflect in [False,True]:
            maps.append([v//sectors*sectors+
                         ((s-1-v%sectors if reflect else s+v%sectors)%sectors)
                         for v in range(sectors*bands)])
    return maps


def diagram(mask,sectors,bands):
    sites = [i for i in range(sectors*bands) if mask>>i&1]
    ids = {x:i for i,x in enumerate(sites)}
    colors = [[] for _ in range(bands+1)]
    types = [x//sectors for x in sites]
    for i,x in enumerate(sites):
        row,pos = divmod(x,sectors)
        step = 1 if pos%2 else -1
        for c,delta in enumerate((step,-step)):
            neighbor = sectors*row+(pos+delta)%sectors
            colors[c].append(ids.get(neighbor,i))
        for level in range(bands-1):
            dy = (row==level)-(row==level+1)
            colors[2+level].append(ids.get(x+dy*sectors,i))
    walk = [0];seen = {0}
    for x in walk:
        for c in colors:
            if c[x] not in seen:
                seen.add(c[x]);walk.append(c[x])
    return (types,colors) if len(seen)==len(sites) else None


def signature(record,bands):
    types,colors = record
    key = []
    words = [(i,) for i in range(len(colors))]
    words.extend(combinations(range(len(colors)),2))
    for word in words:
        count = [0]*(bands*(bands+1))
        for i,first in enumerate(types):
            j = i
            for a in word:
                j = colors[a][j]
            count[first*(bands+1)+types[j]]+=1
            if i==j:
                count[first*(bands+1)+bands]+=1
        key.extend(count)
    return tuple(key)


def hom(left,right):
    a,colors = left;b,other = right
    n = len(b)
    unseen = set(range(len(a)*n))
    possible = 0
    while unseen:
        first = unseen.pop()
        walk = [first];good=True
        for pair in walk:
            x,y = divmod(pair,n)
            good &= a[x]==b[y]
            for p,q in zip(colors,other):
                z = p[x]*n+q[y]
                if z in unseen:
                    unseen.remove(z);walk.append(z)
        possible+=good
    return possible


def run(sectors,bands):
    assert sectors%2==0 and sectors>=4
    maps=index_maps(sectors,bands)
    all_cells=1<<(sectors*bands)
    used=bytearray(all_cells)
    groups=defaultdict(list)
    drawings=0
    for mask in range(1,all_cells):
        if used[mask]:
            continue
        sites=[i for i in range(sectors*bands) if mask>>i&1]
        for mapping in maps:
            used[sum(1<<mapping[x] for x in sites)]=1
        if any(not (mask>>(r*sectors))&((1<<sectors)-1) for r in range(bands)):
            continue
        record=diagram(mask,sectors,bands)
        if record is None:
            continue
        drawings+=1
        groups[signature(record,bands)].append((mask,record))
    comparisons=0
    for group in groups.values():
        if len(group)<2:
            continue
        ranks=[hom(x,x) for _,x in group]
        for i,j in combinations(range(len(group)),2):
            left,right=group[i],group[j]
            comparisons+=1
            if 2*hom(left[1],right[1])==ranks[i]+ranks[j]:
                raise RuntimeError(('equivalent different drawings',left[0],right[0]))
    return sectors,bands,drawings,comparisons


if __name__=='__main__':
    for arg in sys.argv[1:]:
        sectors,bands=map(int,arg.split(','))
        print(*run(sectors,bands),flush=True)
