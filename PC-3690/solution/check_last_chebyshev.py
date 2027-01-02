"""Independent exhaustive root and exceptional-sign join for the final Chebyshev cover."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from check_hermitian_local import structure,read
from check_final_family import BASE,DEST,get

def run():
    tally=Counter();cells=Counter();n=visits=0
    for manifest in sorted(BASE.glob('chart_07_*.json.gz')):
        chart=manifest.name.split('.')[0];d=read(manifest)
        domain=get(BASE/'domain_audit'/(chart+'.json'))
        assert sha256(manifest.read_bytes()).hexdigest()==domain['source_sha256']
        roots={k:box for k,v,*box in d['rows'] if v=='patch'}
        assert set(roots)==set(domain['patches'])
        for key,box in roots.items():
            path=DEST/'models'/chart/((key or 'root')+'.json.gz')
            doc=read(path);assert doc['box']==box and doc['head']==key
            visits+=doc['nodes'];n+=1
            cnt=structure(doc,'chebyshev');tally+=cnt
            if cnt['mirror']+cnt['saddle']:
                c=get(DEST/'exceptional'/path.relative_to(DEST).with_suffix('').with_suffix('.json'))
                assert c['sha256']==sha256(path.read_bytes()).hexdigest()
                assert {r['key']:r['kind'] for r in c['checks']}=={k:v for k,v,*_ in doc['records'] if v in ('saddle','mirror')}
                for r in c['checks']:
                    pieces=r['cells'];codes=sorted(s[0] for s in pieces)
                    assert sum(Fraction(1,2**len(k)) for k in codes)==1 and not any(b.startswith(a) for a,b in zip(codes,codes[1:]))
                    assert max(s[2] for s in pieces)<0 or (r['kind']=='mirror' and min(s[1] for s in pieces)>0)
                    cells[r['kind']]+=len(pieces)
            if cnt['ambient']:
                c=get(DEST/'ambient'/path.relative_to(DEST).with_suffix('').with_suffix('.json'))
                assert {x['key']:x['index'] for x in c}=={k:v[0] for k,t,*v in doc['records'] if t=='ambient'}
                for x in c:
                    assert x['source_sha256']==sha256(path.read_bytes()).hexdigest() and x['recomputed']['interval'][1]<0
                    l,h=x['contracted'];a,b=x['stored']
                    assert any(u>v for u,v in zip(l,h)) or all(i<=u<=v<=j for i,u,v,j in zip(a,l,h,b)) or x['residual']['interval'][1]<0
    assert n==2662
    summary=dict(roots=n,visits=visits,tally=dict(tally),cells=dict(cells))
    (DEST/'chebyshev_final.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(n,visits,{key:tally[key] for key in ('ambient','mirror','saddle')},cells)
if __name__=='__main__': run()
