"""Replay local-minimum inequalities and find uncovered rectangles with exact endpoints."""
import argparse
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx

from check_section_functional import Section
from flat_support import DATA

LOW = Fraction(3, 128)
HIGH = Fraction(2)
CACHE = DATA / 'axial_replays'


def rat(x):
    return Fraction(str(x))


def merge(intervals):
    result = []
    for a, b in sorted(intervals):
        if b < a:
            continue
        if result and a <= result[-1][1]:
            result[-1][1] = max(result[-1][1], b)
        else:
            result.append([a, b])
    return result


def test_piece(task, fresh=False):
    path, pos = task
    r = json.loads(path.read_text())
    spec = r['spec']
    obj, orient = r['objective'], r['orientation']
    assert obj in ('E3', 'Wilson') and orient in (0, 1)
    assert spec['objective'] == obj and spec['orientation'] == orient
    assert spec['exclude'] is True and spec['hessian'] is True
    assert spec.get('fiber_degree', -1) == -1
    assert isinstance(spec['known_multiples'], int) and spec['known_multiples'] >= 1
    p = r['pieces'][pos]
    lo, hi = p['lo'], p['hi']
    other = r.get('other', lo)
    assert 0 < rat(lo) < rat(hi) <= HIGH and 0 < rat(other) < HIGH
    packed = json.dumps([spec, lo, hi, other],sort_keys=True).encode()
    key = hashlib.sha256(packed).hexdigest()
    out_path = CACHE / (key + '.json')
    if fresh or not out_path.exists():
        ctx.prec = 192
        z = Section(spec, lo, hi, other).cert(arb(0))
        assert len(z['signs']) == 6 and all(t['minimum'] > 0 for t in z['signs'])
        assert z['minimum'] > 0
        out_path.write_text(json.dumps(dict(source=str(path.relative_to(DATA)),piece=pos,
                                           lo=lo,hi=hi,other=other,key=key,result=z),
                                       separators=(',',':'))+'\n')
    z = json.loads(out_path.read_text())['result']
    return dict(source=str(path.relative_to(DATA)),piece=pos,key=key,objective=obj,
                orientation=orient,lo=lo,hi=hi,other=other,minimum=z['minimum'],
                leaves=sum(v['leaves'] for v in z['signs']))


def missing(rows, orientation, target, low=LOW):
    # For a given shorter squared systole x and longer one y, the available
    # proofs either bound x with a lower condition on y, or the reverse.
    rows = [(r['orientation'],*(rat(r[k]) for k in ('lo','hi','other'))) for r in rows]
    edges = sorted({low,target,*[v for r in rows for v in r[1:] if low < v < target]})
    unresolved = []
    for a,b in zip(edges,edges[1:]):
        # When both marks share a bin, y>=x may authorize an evolving lower floor.
        # Using y>=a over the whole x-bin is a conservative enclosing rectangle.
        y_ranges = [(other,HIGH) for o,l,h,other in rows if o == orientation and l<=a and b<=h]
        y_ranges += [(l,h) for o,l,h,other in rows if o != orientation and other<=a]
        pos = a
        gaps = []
        for left,right in merge(y_ranges):
            if right < pos:
                continue
            if left > pos:
                gaps.append([pos,left])
            pos = max(pos,right)
        if pos < HIGH:
            gaps.append([pos,HIGH])
        if gaps:
            unresolved.append(dict(short=[str(a),str(b)],long=[[str(l),str(h)] for l,h in gaps]))
    return unresolved


def paths():
    yield from (DATA/'local_systole').glob('*/cert_*.json')
    yield from (DATA/'axial_rectangles').glob('*.json')


def summary(rows,target):
    result={}
    for obj in ('E3','Wilson'):
        records=[r for r in rows if r['objective']==obj]
        result[obj]=[]
        for orient in (0,1):
            gaps=missing(records,orient,target)
            strong=merge([(rat(x['short'][0]),rat(x['short'][1])) for x in gaps])
            result[obj].append(dict(orientation=orient,open_short=[[str(a),str(b)] for a,b in strong],rectangles=gaps))
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=6)
    p.add_argument('--target',default='1');p.add_argument('--only-cover',action='store_true')
    a=p.parse_args();target=rat(a.target)
    CACHE.mkdir(exist_ok=True)
    if a.only_cover:
        rows=json.loads((DATA/'axial_replay.json').read_text())['records']
    else:
        tasks=[(f,i) for f in sorted(paths()) for i in range(len(json.loads(f.read_text())['pieces']))]
        rows=[];failures=[]
        with ProcessPoolExecutor(a.jobs) as pool:
            futures={pool.submit(test_piece,t):t for t in tasks}
            for f in as_completed(futures):
                try:
                    rows.append(f.result())
                except Exception as exc:
                    path,i=futures[f];failures.append([str(path.relative_to(DATA)),i,repr(exc)])
                if (len(rows)+len(failures))%25==0:
                    print('completed',len(rows),'failed',len(failures),flush=True)
        rows.sort(key=lambda x:(x['source'],x['piece']))
        (DATA/'axial_replay.json').write_text(json.dumps(dict(records=rows,failures=failures),
                                                          separators=(',',':'))+'\n')
    out=summary(rows,target)
    (DATA/'axial_coverage.json').write_text(json.dumps(dict(target=str(target),coverage=out),indent=2)+'\n')
    print({obj:[entry['open_short'] for entry in group] for obj,group in out.items()})
