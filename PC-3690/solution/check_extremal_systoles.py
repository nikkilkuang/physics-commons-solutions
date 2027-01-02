"""Replay every closed bin used for a lower bound on the two minimizing systoles."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from flint import arb,ctx
from check_section_functional import Section
from flat_support import DATA

ENDS={'E3':(69,74,'68.831070127'),'Wilson':(71,75,'26.231529092')}


def verify_arg(task):
    name,side,i=task
    l,h=Fraction(i,64),Fraction(i+1,64)
    source=DATA/'extremal_systoles'/f'{name}_{side}_{i}_64_{float(l)}.json'
    record=json.loads(source.read_text());w=record['spec']
    assert w['objective']==name and w['orientation']==side and w['hessian'] and not w['exclude']
    assert w['fiber_degree']==-1 and Fraction(w['opposite'])==l
    ctx.prec=195
    # Repartition at the midpoints of the recorded intervals to exercise the sign cover
    # and the q-dependent constant with different endpoints.
    at=l;results=[]
    for row in record['pieces']:
        left,right=map(Fraction,(row['lo'],row['hi']))
        assert left==at and left<right<=h;at=right
        mid=(left+right)/2
        for a,b in ((left,mid),(mid,right)):
            proof=Section(w,float(a),float(b),float(l)).cert(arb(ENDS[name][2]))
            results.append((proof['minimum'],sum(v['leaves'] for v in proof['signs'])))
    assert at==h
    return dict(objective=name,side=side,index=i,intervals=len(results),
                minimum=min(a for a,b in results),radial_leaves=sum(b for a,b in results))


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--jobs',type=int,default=3);args=ap.parse_args()
    tasks=[(name,side,i) for name,(lo,hi,target) in ENDS.items() for i in range(lo,hi) for side in (0,1)]
    with ProcessPoolExecutor(args.jobs) as pool:
        records=list(pool.map(verify_arg,tasks))
    (DATA/'extremal_systoles_review.json').write_text(json.dumps(records,indent=2)+'\n')
    for name in ENDS:
        rows=[r for r in records if r['objective']==name]
        print(name,len(rows),min(r['minimum'] for r in rows),sum(r['radial_leaves'] for r in rows),flush=True)
