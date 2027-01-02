"""Certify a smaller all-stationary KZ region and Minkowski diagonal cutoff."""
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
import argparse
import json

from flint import arb

from ambient import bounds
from uniform_faces import A, D, Face, average, extreme, lin
from lines import DATA


@lru_cache(None)
def models():
    return tuple(Face(k) for k in range(1, 5))


MEAN = average(tuple(range(5)))
LOG_D2 = [lin((2, v), (-2, MEAN)) for v in D]
LOW = -.15625
HIGH = 3.75


def edges(box):
    lower_q = extreme(LOG_D2[0], box, False).exp()
    upper_d2 = [extreme(v, box).exp() for v in LOG_D2]
    lower_dual = 1 / max(d.upper() for d in upper_d2)
    columns = [d + sum(upper_d2[:j], arb(0))/4 for j, d in enumerate(upper_d2)]
    mink = []
    for c in sorted(d.upper() for d in columns):
        mink.append(c+sum(mink,arb(0))/4)
    return [bounds(lower_q)[0], bounds(lower_dual)[0], bounds(mink[-1])[1]]


def subdivide(box):
    j = max(range(4), key=lambda i: box[i][1] - box[i][0])
    a, b = box[j]
    mid = (a + b)/2
    for u, v in [(a, mid), (mid, b)]:
        sub = list(box)
        sub[j] = (u, v)
        yield sub


def split_valid(box):
    lower = [[-1e100, -1e100] for _ in range(4)]
    for j in sorted(range(4), key=lambda i: -box[i][0]):
        lower[j] = models()[j].test(box, infinite=False)
        # A single tangent with positive E1 and E3 derivatives excludes all three.
        if min(lower[j]) > 0:
            return [j+1,*lower[j]]
    return None


def build(target, maxdepth=28):
    first = [(LOW,HIGH)]*4
    stack=[('',first)]
    leaves=[]
    while stack:
        code,box=stack.pop()
        e=edges(box)
        if e[0]>target[0] and e[1]>target[1] and e[2]<target[2]:
            leaves.append([code,'inside',e])
            continue
        direct=split_valid(box)
        if direct is not None:
            leaves.append([code,'out',direct])
            continue
        if len(code)>=maxdepth:
            raise ArithmeticError((code,box,e))
        for i,sub in enumerate(subdivide(box)):
            stack.append((code+str(i),sub))
    return dict(target=target,initial=first,leaves=leaves)


def replay(data):
    assert data['target']==[3/128,3/128,64] and data['initial']==[[LOW,HIGH]]*4
    ks={v[0]:v[1:] for v in data['leaves']}
    assert len(ks)==len(data['leaves'])
    def check(code,box):
        proof=ks.pop(code,None)
        if proof is None:
            assert len(code)<32
            for k,sub in enumerate(subdivide(box)):
                check(code+str(k),sub)
        elif proof[0]=='inside':
            e=edges(box);t=data['target']
            assert e[0]>t[0] and e[1]>t[1] and e[2]<t[2]
        else:
            j=proof[1][0]
            assert proof[0]=='out' and min(models()[j-1].test(box,infinite=False))>0
    check('',[(LOW,HIGH)]*4)
    assert not ks
    return len(data['leaves'])


def check_faces():
    saved=json.loads((DATA/'uniform_faces.json').read_text())
    assert len(saved)==4
    out=[]
    for k,item in enumerate(saved,1):
        assert item['k']==k and item['lower']==LOW and item['g']<=HIGH
        f=models()[k-1];assert F(item['max_slope'])==f.slope
        records={s for s,_ in item['leaves']}
        assert len(records)==len(item['leaves'])
        def visit(code,box):
            if code in records:
                records.remove(code)
                assert min(f.test(box))>0
            else:
                assert len(code)<31
                for idx,sub in enumerate(subdivide(box)):
                    visit(code+str(idx), sub)
        g=item['g']
        visit('',[(LOW,g) if i!=k-1 else (g,g) for i in range(4)])
        assert not records
        out.append(len(item['leaves']))
    return out


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--primal',type=float,default=3/128)
    ap.add_argument('--dual',type=float,default=3/128)
    ap.add_argument('--diagonal',type=int,default=64)
    ap.add_argument('--replay',action='store_true')
    a=ap.parse_args()
    path=DATA/'compact_stationary.json'
    print('faces',check_faces(),flush=True)
    if a.replay:
        print('cube',replay(json.loads(path.read_text())),flush=True)
    else:
        result=build([a.primal,a.dual,a.diagonal])
        print('cube',len(result['leaves']),flush=True)
        path.write_text(json.dumps(result,separators=(',',':'))+'\n')
