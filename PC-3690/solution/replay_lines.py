"""Replay the logical line cover, interval root containment and dyadic inertia proofs."""
import json
from collections import Counter
from ambient import DATA, inertia
from isolate_lines import union_pieces
from flint import fmpz_mat

def read(file):
    return json.loads((DATA/file).read_text())

def replay():
    totals = Counter()
    for i in range(22):
        cover=read(f'lines/line_{i:02d}.json')
        roots=read(f'lines/roots_{i:02d}.json')
        certs=read(f'lines/hess_{i:02d}.json')
        nroots=0
        for ob,v in cover['objectives'].items():
            cells=v['cells']
            assert cells[0][0]==cover['ends'][0] and cells[-1][1]==cover['ends'][1]
            assert all(a[1]==b[0] for a,b in zip(cells,cells[1:]))
            for a,b,sg,(l,h),(ll,hh) in cells:
                assert a<b and l<=h and ll<=hh
                assert sg==(1 if l>0 else -1 if h<0 else 0)
            hits=[]
            for lo,hi in union_pieces([c[:2] for c in cells if not c[2]]):
                sub=[c for c in cells if lo<=c[0] and c[1]<=hi]
                hs=[min(c[4][0] for c in sub),max(c[4][1] for c in sub)]
                assert hs[0]*hs[1]>0
                left=next((c[2] for c in cells if c[1]==lo),-1)
                right=next((c[2] for c in cells if c[0]==hi),1)
                if left!=right:
                    assert (right>left)==(hs[0]>0)
                    hits.append(dict(interval=[lo,hi],second=hs))
            assert hits==v['roots'] and not v['unresolved']
            nroots+=len(hits)
            for j,r in enumerate(hits):
                rt=[a for a in roots if a['objective']==ob and a['index']==j][0]
                ht=[a for a in certs if a['objective']==ob and a['index']==j][0]
                l,h=rt['interval']
                assert r['interval'][0]<=l<=h<=r['interval'][1] and ht['interval']==rt['interval']
                m,e=ht['midpoint'],ht['operator_error']
                assert e>0 and all(m[a][b]==m[b][a] for a in range(14) for b in range(14))
                signs=[inertia(m,s*e) for s in [1,-1]]
                assert signs==ht['negative_interval'] and signs[0]==signs[1]
                totals[ob,signs[0]]+=1
        assert nroots==len(roots)==len(certs)
    for m in read('line_isometries.json'):
        assert abs(fmpz_mat(m['basis']).det())==1
    print(dict(sorted(totals.items())))
    return totals

if __name__=='__main__':
    replay()
