"""Recheck the outer parameter rectangles directly against every infinite end."""
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations
from flint import arb
from plane_cover import rows, OUT
from planespace import DATA, models, all_ends, r_vertices


def check(i):
    row=rows()[i];m=models(row);ends=all_ends(m)
    saved=json.loads((DATA/'plane_domains.json').read_text())[row['id']]
    box=saved['box'];record=saved['details']
    assert json.loads((OUT/f'coarse_{i:02d}.json').read_text())['box']==box
    margins=[]
    if not m[1]:
        assert {(tuple(v['order']),v['split']) for v in record}=={(p,k) for p in permutations(range(3)) for k in (1,2)}
        for v in record:
            perm=v['order'];k=v['split'];g=arb(v['edge']);pts=[]
            for w in [arb(0),g]:
                y=[arb(0)]*3
                for j,a in zip(perm,(arb(0),g if k==1 else w,g+w)):y[j]=a
                pts.append(y)
            margins+=ends[tuple(sorted(perm[:k]))].test(pts,True)
        z=2*max(v['edge'] for v in record)
        assert box==[-z,z,-z,z]
    else:
        a,b,z=m[-1]
        assert record['unit']==[a,b] and box[2]==-box[3]
        assert arb(box[3])>=((arb(a)+b*arb(m[1]).sqrt())/2).log()
        for x,inds in [(box[0],(1,2)),(box[1],(0,))]:
            margins+=ends[inds].test(r_vertices(m[3],(x,x,*box[2:])),True)
    assert min(margins)>0
    return dict(index=i,id=row['id'],margins=margins)


if __name__=='__main__':
    with ProcessPoolExecutor(4) as p:
        results=list(p.map(check,range(39)))
    (DATA/'plane_ends_recheck.json').write_text(json.dumps(results,separators=(',',':'))+'\n')
    print(len(results),sum(len(r['margins']) for r in results),min(v for r in results for v in r['margins']))
