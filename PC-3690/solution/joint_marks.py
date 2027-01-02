"""Common integral shortest directions for both members of a reciprocal chart pair."""
import argparse
from functools import lru_cache
import json

import numpy as np
import sympy as sp

from check_simultaneous_charts import FOLDER,std_gram
from cone_marks import canonical,chart
from flat_support import DATA


def pair(x,y):
    return canonical(x),canonical(y)


@lru_cache(None)
def bank(name):
    records=json.loads((DATA/'cone_flags.json').read_text())
    p,act,inv,_=chart(name)
    flags=set()
    for z in records:
        if z['chart']!=name or z['kind']!='open':continue
        xs=inv.transpose(0,2,1)@np.array(z['v'])
        ys=act@np.array(z['w'])
        flags.update(pair(x,y) for x,y in zip(xs,ys))
    return flags


def simultaneous(names,row):
    source,target=names
    W=np.array(row['basis'],np.int64)
    I=np.array(sp.Matrix(W).inv(),np.int64)
    left=bank(source)
    right={pair(I@w,W.T@v) for v,w in bank(target)}
    both=left&right
    _,act,inv,_=chart(source)
    Q=std_gram(target)
    R=W.T@np.array(4*Q,np.int64)@W
    # If H -> U H U^t preserves both charts, then U R U^t=R.
    keep=np.all((act@R)@act.transpose(0,2,1)==R,axis=(1,2))
    actions,inverses=act[keep],inv[keep].transpose(0,2,1)
    open_set=both.copy();reps=[]
    while open_set:
        x,y=min(open_set)
        cl={pair(z,w) for z,w in zip(inverses@x,actions@y)}
        assert cl<=open_set
        reps.append(dict(x=x,y=y,size=len(cl)))
        open_set-=cl
    return dict(group=len(actions),ordered=len(both),reps=reps)


def run(names):
    tag='_'.join(names)
    rows=json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())['survivors']
    ids=json.loads((FOLDER/(tag+'_interior.json')).read_text())['remaining']
    return {str(i):simultaneous(names,rows[i]) for i in ids}


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('pair',nargs=2)
    a=p.parse_args()
    z=run(a.pair)
    (FOLDER/('_'.join(a.pair)+'_marks.json')).write_text(json.dumps(z,separators=(',',':'))+'\n')
    print(a.pair,[(i,r['group'],r['ordered'],len(r['reps'])) for i,r in z.items()])
