"""Select complete parent ranges from the two radius-0.300 reflection runs."""
import argparse
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path

from pivot_chart import OUT


def join(chart, save):
    folder = OUT / f'10_0_{chart}_all_cert'
    entries = {}
    by_parent = defaultdict(list)
    for sub in ('fronts_300','rational_300','vertices_300','center_300','heatonly_300'):
        for f in (folder/sub).glob('*.json'):
            r = json.loads(f.read_text())
            if not isinstance(r,dict) or 'command' not in r:continue
            cmd=r['command']
            if len(cmd)!=11:continue
            if Path(cmd[1]).parent.name!='tube_300':continue
            source=str(Path(cmd[4]).resolve()) if cmd[4]!='ROOT' else 'ROOT'
            assert Path(cmd[9]).with_suffix('.json').resolve()==f.resolve()
            ab=tuple(map(int,cmd[5:7]));assert ab==(r['first'],r['stop'])
            by_parent[source].append((*ab,f.resolve()))
            entries[f.resolve()]=r

    @lru_cache(None)
    def closed(source, size):
        if size==0:return (0.,0,())
        at = defaultdict(list)
        for a,b,f in by_parent[source]:
            assert 0<=a<b<=size
            at[a].append((b,f))
        # Only record endpoints are admissible join vertices.
        best={size:(0.,0,())}
        for a in sorted(at,reverse=True):
            for b,f in at[a]:
                if b not in best:continue
                r=entries[f];children=closed(str(f.with_suffix('.bin')),r['open'])
                if children is None:continue
                cost=0. if (OUT/'ten_replay_parts_pinned'/f.relative_to(OUT)).exists() else r['seconds']
                tail=best[b]
                value=(cost+children[0]+tail[0],r['nodes']+children[1]+tail[1],
                       (f,)+children[2]+tail[2])
                if a not in best or value[:2]<best[a][:2]:best[a]=value
        return best.get(0)

    result=closed('ROOT',1)
    if result is None:
        base=folder/'fronts_300/coarse.bin';ranges=[]
        for a,b,f in by_parent[str(base)]:
            r=entries[f];v=closed(str(f.with_suffix('.bin')),r['open'])
            if v is not None:ranges.append((a,b))
        hit={j for a,b in ranges for j in range(a,b)}
        n=base.stat().st_size//176
        return dict(closed=False,records=len(entries),coarse=n,individually_covered=len(hit),
                    missing=sorted(set(range(n))-hit))
    cost,nodes,files=result
    assert len(set(files))==len(files)
    if save:
        p=folder/'route_union_300.json'
        if not p.exists():
            row=dict(dim=10,fam=0,chart=chart,radius=300,open=0,records=list(map(str,files)))
            tmp=p.with_suffix('.new')
            tmp.write_text(json.dumps(row)+'\n');tmp.replace(p)
    return dict(closed=True,records=len(files),nodes=nodes,pending_original_seconds=cost)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart',type=int);p.add_argument('--save',action='store_true')
    a=p.parse_args();print(json.dumps(join(a.chart,a.save)))
