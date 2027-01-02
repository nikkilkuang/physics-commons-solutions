"""Reconstruct the five-axis covers and retest each recorded leaf inequality."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path

from flint import arb
import numpy as np

from four_flat_cover import DEN, OUT, chart, read, split
from four_flat_fast import jet
from four_flat_jets import PAIRS, feasible_point, mean_value, subset, toward_mirror
from four_flat_local import master


REPLAY = OUT/'replay'


def tree(source):
    leaves = {r[0]: r[1:] for r in source}
    assert len(leaves) == len(source)
    prefixes = {key[:i] for key in leaves for i in range(len(key))}
    assert not prefixes.intersection(leaves)
    for p in prefixes:
        assert all(p+c in prefixes or p+c in leaves for c in '01')
    assert all(set(p) <= set('01') for p in leaves)
    assert len(prefixes)+1 == len(leaves)
    return leaves


def margin(k, row, packet, l, h, c, ml, mh):
    if k == 'mean' or k == 'indefinite':
        point = feasible_point(l, h)
        z = mean_value(jet(packet, point, point), jet(packet, l, h), l, h, point)
        assert z is not None
        return (min(abs(t) for t in z[2]) if z[0]=='mean' else -z[2])
    j = row[0]
    if k == 'mirror':
        i, b = PAIRS[j]
        assert (i, b) in c.mirrors
        low, high = toward_mirror(l, h, i, b)
        # For each point the midpoint of the two logs belongs to both new intervals.
        assert 2*low[i] <= l[i]+l[b] and 2*low[b] <= l[i]+l[b]
        assert 2*high[i] >= h[i]+h[b] and 2*high[b] >= h[i]+h[b]
        assert np.all(low >= ml) and np.all(high <= mh)
        a, b = jet(packet, low, high, j)[1, j]
        return max(a, -b)
    slot = {'gradient':0, 'scale_curvature':1, 'shear_curvature':2}[k]
    a, b = jet(packet, l, h, j)[slot, j]
    return max(a, -b) if k=='gradient' else -b


def replay_patch(task):
    i, head, ll, hh = task
    src = OUT/f'flat_{i}'/((head or 'root')+'.json.gz')
    path = REPLAY/f'flat_{i}'/((head or 'root')+'.json')
    fingerprint = sha256(src.read_bytes()).hexdigest()
    if path.exists():
        old = json.loads(path.read_text())
        if old['source_sha256'] == fingerprint:
            return old
    z = read(src)
    assert z['i']==i and z['head']==head and z['box']==[ll,hh]
    c = chart(i)
    l, h = np.array(ll), np.array(hh)
    vc, rc = z['cut']
    ml, mh, data = master(c, l, h, vc, rc)
    assert z['master']==[ml.tolist(), mh.tolist()]
    pack = subset(data, ml, mh, vc, rc)
    assert z['rows']==[len(a[1]) for a in pack[0]]
    leaves = tree(z['records'])
    tally, weakest = Counter(), {}
    nodes = 0
    stack = [('', l, h)]
    while stack:
        key, lo, hi = stack.pop()
        nodes += 1
        lo, hi, why = c.geometry(lo, hi)
        row = leaves.get(key)
        if row is None:
            assert why is None and lo.sum()<=0<=hi.sum()
            (a,b),(x,y)=split(lo,hi)
            stack.extend(((key+'0',a,b),(key+'1',x,y)))
            continue
        kind = row[0]
        tally[kind] += 1
        if why is not None:
            assert why[0]==kind and why[1]==row[1]
        elif kind=='sum':
            assert lo.sum()>0 or hi.sum()<0
        else:
            assert kind!='open' and np.all(lo<=hi)
            delta = float(margin(kind, row[1:], pack, lo, hi, c, ml, mh))
            assert np.isfinite(delta) and delta>0, (i,head,key,row,delta)
            if kind not in weakest or delta<weakest[kind][0]:
                weakest[kind] = [delta,key,row[1],lo.tolist(),hi.tolist()]
    assert tally==z['tally'] and nodes==z['nodes']==2*len(leaves)-1
    result = dict(i=i, head=head, source_sha256=fingerprint, nodes=nodes,
                  tally=dict(tally), weakest=weakest)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp=path.with_suffix('.new');tmp.write_text(json.dumps(result)+'\n');tmp.replace(path)
    return result


def manifest(i):
    c = chart(i)
    z = read(OUT/f'manifest_{i}.json.gz')
    assert z['i']==i and z['id']==c.f.id and z['mesh']==DEN and z['root']==c.box.tolist()
    leaves=tree(z['rows']); todo=[]; counts=Counter()
    stack=[('',*c.box.copy())]
    while stack:
        key,l,h=stack.pop();l,h,why=c.geometry(l,h);row=leaves.get(key)
        if why is not None:
            assert row is not None and row[:2]==why[:2];counts[why[0]]+=1
        elif row is not None:
            assert row==['patch',l.tolist(),h.tolist()]
            todo.append((i,key,*row[1:]));counts['patch']+=1
        else:
            (a,b),(x,y)=split(l,h)
            stack.extend(((key+'0',a,b),(key+'1',x,y)))
    assert sum(counts.values())==len(leaves)
    return todo,counts


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('indices',nargs='*',type=int)
    p.add_argument('--jobs',type=int,default=1);p.add_argument('--limit',type=int)
    args=p.parse_args();work=[];meta={}
    for i in args.indices or range(8):
        tasks,counts=manifest(i);work.extend(tasks);meta[i]=dict(counts)
    if args.limit:work=[work[j] for j in np.linspace(0,len(work)-1,args.limit,dtype=int)]
    n=0;nodes=0;total=Counter();stored=[]
    with ProcessPoolExecutor(max_workers=args.jobs) as ex:
        for f in as_completed([ex.submit(replay_patch,t) for t in work]):
            row=f.result();n+=1;nodes+=row['nodes'];total.update(row['tally']);stored.append((row['i'],row['head']))
            if n%100==0:print(n,len(work),nodes,flush=True)
    if not args.limit:
        assert len(set(stored))==n and total.get('open',0)==0
        record=dict(manifests=meta,patches=n,nodes=nodes,patch_leaves=dict(total))
        REPLAY.mkdir(exist_ok=True)
        tag=''.join(map(str,args.indices)) if args.indices else 'all'
        (REPLAY/f'census_{tag}.json').write_text(json.dumps(record,indent=2)+'\n')
    print(n,nodes,dict(total),flush=True)
