"""Check the selected root, exceptional leaves, source identities, and signs independently."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import gzip
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent/'data/hermitian_local'
DEST=BASE/'selected_7'


def get(path):
    data=path.read_bytes()
    return json.loads(gzip.decompress(data) if path.suffix=='.gz' else data)


def audit():
    choose=get(DEST/'selection.json')
    expected=set()
    for manifest in sorted(BASE.glob('chart_07_*.json.gz')):
        chart=manifest.name.split('.')[0]
        for head,tag,*_ in get(manifest)['rows']:
            if tag=='patch':
                expected.update(f"{mode}/{chart}/{head or 'root'}.json.gz" for mode in ('models','bernstein'))
    assert expected==set(choose) and len(expected)==5324
    population=Counter();checks=Counter();worst={'saddle':[],'mirror':[],'ambient':[]}
    third=Counter();source_types=Counter();inside=Counter()
    ambient={(q['source'],q['key']):q for q in get(DEST/'ambient_replay_7.json')}
    seen=set()
    for rel,(source,checksum) in choose.items():
        target=DEST/rel
        assert sha256(target.read_bytes()).hexdigest()==checksum
        assert sha256((BASE/source).read_bytes()).hexdigest()==checksum
        mode=rel.split('/')[0]
        source_types['fine_roots' if source.startswith('fine_roots/') else 'ordinary']+=1
        doc=get(target);events={k:(t,args) for k,t,*args in doc['records']}
        assert len(events)==len(doc['records'])
        population[mode]+=doc['nodes']
        third[mode]+=any(m['outer']==[15.,6.5] for m in doc['models'])
        need={k:t for k,(t,args) in events.items() if t in ('saddle','mirror')}
        if need:
            cache=DEST/'exceptional'/Path(rel).with_suffix('').with_suffix('.json')
            copy=get(cache);assert copy['source']==rel and copy['sha256']==checksum
            assert {r['key']:r['kind'] for r in copy['checks']}==need
            for r in copy['checks']:
                cells=r['cells'];paths=sorted(c[0] for c in cells)
                assert all(set(k)<=set('01') for k in paths)
                assert all(not b.startswith(a) for a,b in zip(paths,paths[1:]))
                assert sum(Fraction(1,2**len(k)) for k in paths)==1
                lo=min(c[1] for c in cells);hi=max(c[2] for c in cells)
                assert hi<0 or (r['kind']=='mirror' and lo>0)
                worst[r['kind']].append(max(lo,-hi));checks[r['kind']]+=len(cells)
        for k,(tag,args) in events.items():
            if tag!='ambient':
                continue
            a=ambient[rel,k];seen.add((rel,k));c=doc['directions'][args[0]]
            assert a['index']==args[0] and a['source_sha256']==checksum and a['stored']==[c['lo'],c['hi']]
            trial=a['recomputed'];s=trial['direction']
            assert s==c['direction'] and sum(s[i][i] for i in range(5))==0
            assert all(s[i][j]==s[j][i] for i in range(5) for j in range(5))
            assert trial['den']==c['den'] and trial['interval'][1]<0
            low,high=a['contracted'];l,h=a['stored']
            if any(x>y for x,y in zip(low,high)):
                inside['empty']+=1
            elif all(x<=u<=v<=y for x,u,v,y in zip(l,low,high,h)):
                inside['contained']+=1
            else:
                assert a['residual']['direction']==s and a['residual']['interval'][1]<0
                inside['rechecked']+=1
                worst['ambient'].append(-a['residual']['interval'][1])
            worst['ambient'].append(-trial['interval'][1])
    assert seen==set(ambient)
    doc=get(DEST/'joined_7.json')[0]
    assert doc['nodes']==[population['models'],population['bernstein']]
    assert len(seen)==doc['chebyshev'].get('ambient',0)+doc['bernstein'].get('ambient',0)
    summary=dict(roots=len(expected)//2,nodes=dict(population),selected_sources=dict(source_types),
                 third_interpolant=dict(third),cells=dict(checks),ambient_leaves=len(seen),
                 physical_contractions=dict(inside),minimum_margins={k:min(a) for k,a in worst.items() if a})
    (DEST/'final_audit.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(summary,flush=True)


if __name__=='__main__':
    audit()
