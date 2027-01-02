"""Independent rectangular coverage in the two squared systoles, with exact endpoints."""
import json
from fractions import Fraction as F
from pathlib import Path

DATA=Path(__file__).resolve().parent/'data'


def exact(x):
    return F(str(x))


def verify(name,threshold,records):
    L=F(3,32);H=F(2)
    pieces={0:[],1:[]}
    for v in records:
        if v['objective']!=name:continue
        p=json.loads((DATA/v['source']).read_text())
        witness=p['pieces'][v['piece']]
        bounds=[exact(witness['lo']),exact(witness['hi']),exact(p.get('other',witness['lo']))]
        assert bounds==[exact(v[k]) for k in ('lo','hi','other')]
        pieces[v['orientation']].append(bounds)
    edges={L,H,threshold}
    for group in pieces.values():
        for l,h,b in group:edges.update(t for t in (l,h,b) if L<t<H)
    grid=list(zip(sorted(edges),sorted(edges)[1:]))
    n=0;switched=0
    for a,b in grid:
        for c,d in grid:
            if min(b,d)>threshold:continue
            primal=any(l<=a and b<=h and other<=c for l,h,other in pieces[0])
            dual=any(l<=c and d<=h and other<=a for l,h,other in pieces[1])
            assert primal or dual,(name,a,b,c,d)
            if b<=c and not primal or d<=a and not dual:switched+=1
            n+=1
    return dict(objective=name,target=str(threshold),rectangles=n,requiring_longer_mark=switched)


if __name__=='__main__':
    r=json.loads((DATA/'local_minimum_domain.json').read_text())
    v=[verify(k,F(x),r['records']) for k,x in r['targets'].items()]
    (DATA/'local_minimum_domain_check.json').write_text(json.dumps(v,indent=2)+'\n')
    print(v)
