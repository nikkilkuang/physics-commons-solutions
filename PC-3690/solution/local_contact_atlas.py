"""Test necessary shortest-line incidence at an additional third-weight local minimum."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations,product
import json
from math import gcd

import numpy as np
from flint import fmpz_mat

from cone_marks import chart,canonical
from minimal_faces import FOLDER


def test(name,limit):
    _,_,_,lines=chart(name);loc={canonical(v):k for k,v in enumerate(lines)};n=len(lines);a4={};four={}
    for ix in combinations(range(n),4):
        base=lines[list(ix)];mask=sum(1<<x for x in ix)
        if np.all(base.sum(axis=0)%2==0) and fmpz_mat(base.tolist()).rank()==4:four[mask]=list(ix)
        for ss in product((-1,1),repeat=3):
            vs=base*np.array((1,*ss))[:,None];extra=[loc.get(canonical(v-u)) for v,u in combinations(vs,2)]
            if any(k is None for k in extra):continue
            out=mask
            for k in extra:out|=1<<k
            if out.bit_count()==10 and fmpz_mat(vs.tolist()).rank()==4:a4[out]=vs.tolist()
    faces=json.loads((FOLDER/f'{name}_5.json').read_text())['rows'];decisions=[]
    for z in faces:
        if z['lines']<limit:continue
        m=z['mask'];kind='open';proof=None
        if z['fixed_dimension']<=3:kind='symmetry';proof=z['fixed_dimension']
        else:
            for t,d in a4.items():
                if t&m==t:kind='A4';proof=d;break
            if kind=='open':
                for t,d in four.items():
                    if t&m==t:kind='four_glue';proof=d;break
        decisions.append(dict(mask=m,lines=z['lines'],pointwise_fixed=z['fixed_dimension'],kind=kind,witness=proof))
    return dict(vertex=name,A4_sets=len(a4),four_glue_sets=len(four),decisions=decisions)


if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('--limit',type=int,default=10);a=ap.parse_args()
    rows=[test(name,a.limit) for name in ('D5','A5','A5plus2')]
    for t in rows:
        r=t['decisions'];print(t['vertex'],t['A4_sets'],t['four_glue_sets'],{k:dict(Counter(z['kind'] for z in r if z['lines']==k)) for k in sorted({z['lines'] for z in r},reverse=True)},flush=True)
    (FOLDER/f'local_masks_{a.limit}.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
