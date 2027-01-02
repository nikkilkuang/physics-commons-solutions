"""Check each continued ten-dimensional input box against its own creator and child range."""
from collections import Counter,defaultdict
from functools import lru_cache
from hashlib import file_digest
from pathlib import Path
import json

import numpy as np

P=Path(__file__).resolve().parent/'data/pivot_charts'


def read(p):
    return json.loads(Path(p).read_text())


def sha(p):
    with p.open('rb') as f:return file_digest(f,'sha256').hexdigest()


@lru_cache(None)
def shape(path):
    with Path(path).open() as f:
        header=f.readline().split()
        assert header[0]=='6' and len(header)==7
        return np.array([[float(t) for t in f.readline().split()] for k in range(2)])


def chart(c):
    origin=P/f"10_0_{c['chart']}_all_cert/tube_300/input.txt"
    initial=shape(str(origin));assert initial.shape==(2,11)
    by=defaultdict(list);nodes=resumed=terminal=0;fol=set();marks=[]
    for file in c['files']:
        f=Path(file);z=read(f);cmd=z['command']
        assert len(cmd)==11 and Path(cmd[9]).with_suffix('.json').resolve()==f,(f,cmd)
        assert np.array_equal(initial,shape(cmd[1])),(f,cmd[1])
        name=Path(cmd[1]).parent.parent
        assert read(name/'domain.json')['chart']==c['chart']
        fol.add(name.name)
        by['ROOT' if cmd[4]=='ROOT' else str(Path(cmd[4]).resolve())].append((int(cmd[5]),int(cmd[6]),f,z))
        marks.append([str(f.relative_to(P)),sha(f),sha(f.with_suffix('.txt')),sha(f.with_suffix('.bin'))])
    stack=[('ROOT',initial[None],0)];used=set();depth=0
    counts=Counter();endsection=0
    while stack:
        src,boxes,generation=stack.pop();first=0;depth=max(depth,generation)
        for a,b,f,z in sorted(by[src]):
            assert a==first and b<=len(boxes) and b>a and f not in used;first=b;used.add(f)
            v=np.loadtxt(f.with_suffix('.txt'),dtype=np.int64,ndmin=2)
            assert v.shape==(b-a,12) and np.array_equal(v[:,0],np.arange(a,b)) and np.all(v>=0)
            assert v[0,2]==0 and np.array_equal(v[:-1,3],v[1:,2])
            lengths=v[:,3]-v[:,2]
            assert np.array_equal(lengths,v[:,10:].sum(1))
            assert np.array_equal(v[:,1]+1,2*v[:,4:].sum(1))
            dst=f.with_suffix('.bin');m=int(v[-1,3]);assert dst.stat().st_size==m*176 and m==z['open']
            parent=boxes[a:b]
            if m:
                child=np.memmap(dst,dtype='=f8',mode='r',shape=(m,2,11))
                # For each child index find the associated parent by a search
                # of the cumulative ends. Runs of length zero are allowed.
                for k in range(0,m,4096):
                    r=child[k:k+4096];idx=np.searchsorted(v[:,3],np.arange(k,k+len(r)),side='right')
                    assert np.isfinite(r).all() and np.all(r[:,0]<=r[:,1])
                    assert np.all(parent[idx,0]<=r[:,0]) and np.all(r[:,1]<=parent[idx,1]),f
                stack.append((str(dst),child,generation+1))
            else:assert str(dst) not in by
            endsection+=b-a
            assert int(v[:,1].sum())==z['nodes'] and v[:,4:].sum(axis=0).tolist()==z['leaves']
            for i,w in enumerate(v[:,4:].sum(axis=0)):counts[i]+=int(w)
            nodes+=int(v[:,1].sum());resumed+=m;terminal+=int(v[:,4:10].sum())
        assert first==len(boxes),(src,first,len(boxes))
    assert used==set(map(Path,c['files'])) and nodes==c['nodes'] and endsection==resumed+1==c['roots']
    assert nodes-resumed==2*terminal-1 and [counts[k] for k in range(8)]==c['leaves']
    return dict(chart=c['chart'],records=len(used),visits=nodes,resumed=resumed,terminals=terminal,
                generation=depth,folders=sorted(fol),digests=sorted(marks))


def main():
    c=read(P/'census_10_300.json')
    assert c['incomplete']==[] and sorted(r['chart'] for r in c['closed'])==list(range(15))
    rows=[chart(z) for z in c['closed']]
    nodes=sum(z['visits'] for z in rows);resumed=sum(z['resumed'] for z in rows)
    leaves=sum(z['terminals'] for z in rows)
    assert nodes==c['nodes'] and nodes-resumed==2*leaves-15
    ledger=read(P/'radius300_input_checks/complete.json')
    assert set().union(*(z['folders'] for z in rows))==set(ledger['folders'])
    doc=dict(census_sha256=sha(P/'census_10_300.json'),records=sum(z['records'] for z in rows),
             visits=nodes,resumed=resumed,effective=nodes-resumed,terminals=leaves,rows=rows)
    dest=P/'reflection_graph.json';temp=dest.with_suffix('.pending')
    temp.write_text(json.dumps(doc,separators=(',',':'))+'\n');temp.replace(dest)
    print({k:v for k,v in doc.items() if k!='rows'},flush=True)


if __name__=='__main__':main()
