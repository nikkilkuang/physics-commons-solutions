"""Select and freshly replay the axial rectangles that cover each proposed local-minimum cutoff."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from fractions import Fraction as F

from flat_support import DATA
from replay_axial import missing, paths, test_piece

LOW=F(3,32)
FILE=DATA/'local_minimum_domain.json'


def covers(rows,target):
    return all(not missing(rows,o,target,LOW) for o in (0,1))


def proposals():
    rows=[]
    for path in sorted(paths()):
        d=json.loads(path.read_text())
        for i,p in enumerate(d['pieces']):
            rows.append(dict(source=str(path.relative_to(DATA)),piece=i,objective=d['objective'],
                             orientation=d['orientation'],lo=p['lo'],hi=p['hi'],
                             other=d.get('other',p['lo']),leaves=sum(v['leaves'] for v in p['signs'])))
    return rows


def select(rows,target):
    # Remove redundant rectangles in decreasing estimated verification cost.
    left=sorted(rows,key=lambda r:-r['leaves'])
    assert covers(left,target)
    for row in left.copy():
        trial=[z for z in left if z is not row]
        if covers(trial,target):left=trial
    return left


def check_cutoff():
    data=DATA/'frequency_cover'/'0.09375'
    replay=json.loads((data/'replay.json').read_text())
    assert sorted(v[0] for v in replay)==[format(i,'06b') for i in range(64)]
    assert all(row[2]>0 for row in replay)
    return [sum(v[1][i] for v in replay) for i in range(5)]


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--select',action='store_true');p.add_argument('--jobs',type=int,default=4)
    p.add_argument('--e3',default='69/64');p.add_argument('--wilson',default='71/64');a=p.parse_args()
    if a.select:
        allrows=proposals()
        targets={'E3':a.e3,'Wilson':a.wilson}
        rows=[r for obj,target in targets.items()
              for r in select([w for w in allrows if w['objective']==obj],F(target))]
    else:
        d=json.loads(FILE.read_text());targets=d['targets'];rows=d['records']
    records=[];counts=check_cutoff()
    with ProcessPoolExecutor(a.jobs) as pool:
        futures={pool.submit(test_piece,(DATA/row['source'],row['piece']),True):row for row in rows}
        for job in as_completed(futures):
            z=job.result();old=futures[job]
            for key in ['lo','hi','other','objective','orientation']:assert z[key]==old[key]
            records.append(z)
    records.sort(key=lambda r:(r['source'],r['piece']))
    for obj,t in targets.items():
        assert covers([r for r in records if r['objective']==obj],F(t))
    output=dict(frequency_leaves=counts,lower=str(LOW),targets=targets,records=records)
    if a.select:FILE.write_text(json.dumps(output,indent=2)+'\n')
    else:
        assert [r['key'] for r in records]==[r['key'] for r in d['records']]
    for obj,t in targets.items():
        v=[r for r in records if r['objective']==obj];print(obj,t,len(v),sum(w['leaves'] for w in v),min(w['minimum'] for w in v))
