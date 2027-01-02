"""Count exact pulling simplices before a possible well-rounded comparison traversal."""
from functools import lru_cache
from pathlib import Path
from time import perf_counter
import argparse,gzip,json
import numpy as np

from basis_sign_chambers import OUT


def chamber(i):
    with gzip.open(OUT/f'chamber_{i:02d}.json.gz','rt') as f:data=json.load(f)
    pts=np.array(data['vertices'],dtype=np.int64);fac=np.array(data['facets'],dtype=np.int64)
    D=fac@pts.T;assert D.min()>=0
    masks=[int.from_bytes(x.tobytes(),'little') for x in np.packbits(D==0,bitorder='little',axis=1)]
    return data,pts,masks


def coning(i):
    start=perf_counter();data,pts,W=chamber(i);n=len(pts);levels=[0]*11
    chi=[sum((1<<j) for j,f in enumerate(W) if f>>k&1) for k in range(n)]
    @lru_cache(None)
    def calculate(mask,dimension):
        levels[dimension]+=1
        size=mask.bit_count()
        if size==dimension+1:return 1
        walls=sorted({mask&f for f in W}-{mask,0},key=int.bit_count,reverse=True)
        proper=[]
        for f in walls:
            if not any(f&g==f for g in proper):proper.append(f)
        pairs=[(f,f.bit_count()) for f in proper]
        best=-1;piv=-1
        v=mask
        while v:
            bit=v&-v;v-=bit;j=bit.bit_length()-1
            count=sum(w for f,w in pairs if f&bit)
            if count>best:best=count;piv=j
        return sum(calculate(f,dimension-1) for f in proper if not ((f>>piv)&1))
    count=calculate((1<<n)-1,10)
    out=dict(chamber=i,vertices=n,facets=len(W),face_counters=levels,simplices=count,seconds=perf_counter()-start)
    (OUT/f'coning_{i:02d}.json').write_text(json.dumps(out)+'\n');print(out,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ids',nargs='+',type=int,required=True);a=p.parse_args()
    for i in a.ids:coning(i)
