"""Collect the complete independent chart records for one symmetric dimension."""
import argparse
from collections import Counter
from itertools import chain
import json

from flat_support import DATA
from four_charts import missing
from real_block_charts import factor_file


def collect(dim):
    m=json.loads(factor_file(dim).read_text())
    fam=missing(dim)
    catalogue=json.loads((DATA/'strata_catalogue.json').read_text())
    split=json.loads((DATA/'split_classes.json').read_text())
    all_ids={x['id'] for x in catalogue if x['dim']==dim}
    assert all_ids==({x['id'] for x in fam} | (all_ids&set(split)))
    assert [r['id'] for r in m]==[r['id'] for r in fam]
    inputs=DATA/f'real_check_{dim}'
    expected={f'{i}_{j}' for i,x in enumerate(m) for j in x['representatives']}
    assert {f.stem for f in inputs.glob('*.json')}==expected
    rows=[json.loads((inputs/(key+'.json')).read_text()) for key in sorted(expected)]
    counts=Counter()
    for z in rows:
        counts.update(z['counts'])
        assert set(z['counts'])<={'stable','pivot','D','value'}
        assert z['nodes']==0 or z['nodes']==sum(z['counts'].values())*2-1
    vals=[z['minimum_recorded'] for z in rows if z['minimum_recorded']]
    checks=list(chain.from_iterable(z['alternate'] for z in rows))
    return dict(dimension=dim,catalogue=sum(r['dim']==dim for r in catalogue),nonsplit=len(fam),
                original_charts=sum(len(k['orbit']) for k in m),representatives=len(rows),
                nodes=sum(z['nodes'] for z in rows),leaves=dict(counts),empty_charts=sum(z['nodes']==0 for z in rows),
                marks=sum(z['centers'] for z in rows),minimum_recorded=list(map(min,zip(*vals))),
                maximum_D_squared=max(z['maximum_D_squared'] for z in rows),
                alternate_chosen=len(checks),alternate_pieces=sum(z['parts'] for z in checks),
                alternate_minimum=list(map(min,zip(*(z['lower'] for z in checks)))))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,required=True);a=p.parse_args()
    out=collect(a.dim)
    (DATA/f'real_census_{a.dim}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))
