"""Individually replay the exceptional leaves of the two unfinished four-dimensional families."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
from time import sleep

from flint import ctx
import numpy as np

from ambient import bounds
from check_hermitian_curvature import rectangle
from check_hermitian_mirrors import check_box
from critical_three_cover import read
from hermitian_local_cover import OUT, name
from hermitian_local_space import model

CACHE = OUT / 'exceptional'


def source_tag(src):
    return CACHE / src.parent.parent.name / src.parent.name / src.name.replace('.json.gz','.json')


def check(src):
    ctx.prec=176
    doc=read(src)
    rows={k:(method,data) for k,method,*data in doc['records']}
    c=model(doc['i'],doc['j'])
    output=[]
    for key,(kind,data) in rows.items():
        if kind not in ('saddle','mirror'):
            continue
        if kind=='mirror':
            original=rectangle(rows,key,c)
            l,h,V=c.mirror_hull(*original,data[0])
            assert len(V)==1
            direction=np.array(V[0],dtype=np.int64)
        else:
            l,h=rectangle(rows,key,c)
            direction=np.rint(128*np.asarray(data[0])).astype(np.int64)
        assert np.any(direction)
        vc,rc=13.,5.75
        lower,_=c.lower_metrics(l,h)
        packet=c.packet((l+h)/2,False,rc,vc,lower_pair=lower)
        cells=[]
        stack=[('',l,h)]
        while stack:
            path,low,high=stack.pop()
            curvature=check_box(c,low,high,direction,packet,vc,rc)
            if curvature is not None and (curvature<0 or (kind=='mirror' and curvature>0)):
                cells.append([path,*map(float,bounds(curvature))])
                continue
            assert len(path)<17,(src,key,path,curvature)
            for bit,(a,b) in enumerate(c.split(low,high)):
                stack.append((path+str(bit),a,b))
        low=min(row[1] for row in cells);high=max(row[2] for row in cells)
        assert high<0 or (kind=='mirror' and low>0)
        output.append(dict(key=key,kind=kind,mirror=int(data[0]) if kind=='mirror' else None,
                           direction=direction.tolist(),cells=cells,lower=low,upper=high))
    file=source_tag(src);file.parent.mkdir(exist_ok=True,parents=True)
    result=dict(source=str(src.relative_to(OUT)),sha256=sha256(src.read_bytes()).hexdigest(),checks=output)
    tmp=file.with_suffix('.tmp');tmp.write_text(json.dumps(result,separators=(',',':'))+'\n');tmp.replace(file)
    return str(src.relative_to(OUT)),len(output),sum(len(row['cells']) for row in output)


def sources(family):
    for mode in ('models','bernstein'):
        yield from (OUT/mode).glob(f'chart_{family:02d}_*/*.json.gz')


def batch(families,jobs,follow):
    seen=set()
    with ProcessPoolExecutor(jobs) as pool:
        while True:
            todo=[]
            for i in families:
                for src in sources(i):
                    if src in seen:
                        continue
                    if source_tag(src).exists():
                        seen.add(src)
                        continue
                    try:
                        doc=read(src)
                    except (EOFError,OSError,ValueError):
                        continue
                    if any(doc['tally'].get(k,0) for k in ('saddle','mirror')):
                        todo.append(src)
                    seen.add(src)
            for res in as_completed([pool.submit(check,f) for f in todo]):
                print(*res.result(),flush=True)
            if not follow or all((OUT/f'exceptional_join_{i}.json').exists() for i in families):
                return
            sleep(12)


def join(i):
    from fractions import Fraction
    joined=json.loads((OUT/f'joined_{i}.json').read_text())[0]
    tally=Counter();total=Counter();bounds_list={'saddle':[],'mirror':[]};mirrors=[]
    for mode in ('models','bernstein'):
        for j in joined['reps']:
            chart=name(i,j)
            manifest=read(OUT/(chart+'.json.gz'))
            keys={k for k,kind,*_ in manifest['rows'] if kind=='patch'}
            for head in keys:
                src=OUT/mode/chart/((head or 'root')+'.json.gz')
                doc=read(src)
                expected={k:(kind,fields) for k,kind,*fields in doc['records'] if kind in ('saddle','mirror')}
                if not expected:
                    continue
                rec=json.loads(source_tag(src).read_text())
                assert rec['sha256']==sha256(src.read_bytes()).hexdigest() and rec['source']==str(src.relative_to(OUT))
                assert set(expected)=={v['key'] for v in rec['checks']} and len(rec['checks'])==len(expected)
                for row in rec['checks']:
                    kind,fields=expected[row['key']]
                    assert row['kind']==kind and any(row['direction'])
                    if kind=='mirror':
                        assert row['mirror']==fields[0]
                    pieces=row['cells']
                    prefixes=sorted(v[0] for v in pieces)
                    assert not any(b.startswith(a) for a,b in zip(prefixes,prefixes[1:]))
                    assert sum(Fraction(1,2**len(s)) for s in prefixes)==1
                    low=min(v[1] for v in pieces);high=max(v[2] for v in pieces)
                    assert (low,high)==(row['lower'],row['upper'])
                    assert high<0 or (kind=='mirror' and low>0)
                    if kind=='mirror':
                        mirrors.append(dict(mode=mode,family=i,chart=j,patch=head,key=row['key'],
                                            direction=row['direction'],mirror=row['mirror'],
                                            cells=pieces,interval=[low,high]))
                    tally[(mode,kind)]+=1;total[kind]+=len(pieces)
                    bounds_list[kind].append(max(low,-high))
        target=joined['chebyshev' if mode=='models' else 'bernstein']
        for kind in ('saddle','mirror'):
            assert tally[mode,kind]==target.get(kind,0)
    result=dict(family=i,leaves={str(k):v for k,v in tally.items()},cells=dict(total),
                smallest_margin={k:min(v) for k,v in bounds_list.items() if v})
    (OUT/f'exceptional_mirrors_{i}.json').write_text(json.dumps(mirrors,separators=(',',':'))+'\n')
    (OUT/f'exceptional_join_{i}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('family',nargs='+',type=int)
    p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--follow',action='store_true')
    p.add_argument('--join',action='store_true')
    a=p.parse_args()
    if a.join:
        for i in a.family:join(i)
    else:
        batch(a.family,a.jobs,a.follow)
